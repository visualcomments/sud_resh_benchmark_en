from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Literal

import pandas as pd


DEFAULT_ROOT = Path(__file__).resolve().parents[2]
SUD_RESH_DIR = DEFAULT_ROOT / "data" / "sud_resh_benchmark"
EVAL_GEN_DIR = DEFAULT_ROOT / "data" / "evaluated_generations"


@dataclass
class DatasetPaths:
    """Collection of paths to local benchmark files."""

    sud_resh_parquet: Path
    evaluated_generations_parquet: Path


def _guess_parquet(path: Path) -> Path:
    if path.is_file():
        return path
    candidate = path / "train.parquet"
    if candidate.is_file():
        return candidate
    raise FileNotFoundError(f"Could not find Parquet file under {path!r}. " "Run `make download-data` first.")


def get_default_paths() -> DatasetPaths:
    """Return default dataset locations under ``data/``.

    This is a convenience wrapper that assumes the structure created by
    ``data/scripts/download_hf_datasets.py``.
    """

    sud_resh_parquet = _guess_parquet(SUD_RESH_DIR)
    eval_parquet = _guess_parquet(EVAL_GEN_DIR)
    return DatasetPaths(
        sud_resh_parquet=sud_resh_parquet,
        evaluated_generations_parquet=eval_parquet,
    )


def load_sud_resh_benchmark(path: Optional[Path] = None) -> pd.DataFrame:
    """Load the instruction-level sud-resh-benchmark dataset.

    Parameters
    ----------
    path:
        Optional path to a Parquet file. If omitted, uses the default
        location under ``data/sud_resh_benchmark/train.parquet``.

    Returns
    -------
    pd.DataFrame
        A DataFrame with one row per (decision, section) instruction.
    """

    if path is None:
        path = get_default_paths().sud_resh_parquet
    df = pd.read_parquet(path)
    # light sanity checks
    required_cols = {
        "id",
        "category",
        "instruction",
        "text",
        "correct_answer",
    }
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(f"sud_resh_benchmark is missing required columns: {sorted(missing)}")
    return df


def load_evaluated_generations(path: Optional[Path] = None) -> pd.DataFrame:
    """Load the table of evaluated generations.

    Parameters
    ----------
    path:
        Optional path to a Parquet file. If omitted, uses the default
        location under ``data/evaluated_generations/train.parquet``.

    Returns
    -------
    pd.DataFrame
        A DataFrame with one row per (model, decision, section) triple.
    """

    if path is None:
        path = get_default_paths().evaluated_generations_parquet
    df = pd.read_parquet(path)
    required_cols = {
        "example_id",
        "model_name",
        "section",
        "output_text",
        "output_len",
        "evaluation.accuracy",
        "evaluation.completeness",
        "evaluation.clarity",
    }
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(f"evaluated_generations is missing required columns: {sorted(missing)}")
    return df


def compute_overall_score(
    df: pd.DataFrame,
    acc_col: str = "evaluation.accuracy",
    compl_col: str = "evaluation.completeness",
    clar_col: str = "evaluation.clarity",
    out_col: str = "overall",
) -> pd.DataFrame:
    """Compute the simple mean of the three rubric dimensions.

    The paper uses the unweighted mean of Accuracy, Completeness, and Clarity
    as the overall score. This utility adds such a column in-place and
    returns the modified DataFrame for convenience.
    """

    df = df.copy()
    df[out_col] = df[[acc_col, compl_col, clar_col]].mean(axis=1)
    return df
