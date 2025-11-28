from __future__ import annotations

from pathlib import Path
from typing import List

import pandas as pd


def merge_raw_annotations(raw_dir: Path) -> pd.DataFrame:
    """Merge all CSV files in ``raw_dir`` into a single DataFrame.

    Expected columns in each CSV:

    - example_id
    - annotator_id
    - accuracy_human
    - completeness_human
    - clarity_human
    - comment (optional)
    """

    frames: List[pd.DataFrame] = []
    for csv_path in sorted(raw_dir.glob("*.csv")):
        df = pd.read_csv(csv_path)
        frames.append(df)
    if not frames:
        raise FileNotFoundError(f"No CSV files found in {raw_dir!r}.")
    merged = pd.concat(frames, ignore_index=True)
    return merged


def aggregate_scores(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate human scores per example.

    Returns a DataFrame with columns:

    - example_id
    - n_annotators
    - accuracy_human_mean
    - completeness_human_mean
    - clarity_human_mean
    """

    grouped = df.groupby("example_id").agg(
        n_annotators=("annotator_id", "nunique"),
        accuracy_human_mean=("accuracy_human", "mean"),
        completeness_human_mean=("completeness_human", "mean"),
        clarity_human_mean=("clarity_human", "mean"),
    )
    return grouped.reset_index()
