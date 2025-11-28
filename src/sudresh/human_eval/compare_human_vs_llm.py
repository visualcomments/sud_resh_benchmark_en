from __future__ import annotations

from pathlib import Path

import pandas as pd

from ..metrics.stats import pearsonr_with_ci, spearmanr_with_ci


def join_human_and_llm(
    human_agg_path: Path,
    eval_generations_path: Path,
    example_id_col: str = "example_id",
) -> pd.DataFrame:
    """Join aggregated human scores with LLM-as-a-Judge scores."""

    human = pd.read_parquet(human_agg_path)
    llm = pd.read_parquet(eval_generations_path)
    # Deduplicate LLM scores at the example level if necessary
    llm = llm.drop_duplicates(subset=[example_id_col])
    merged = human.merge(llm, on=example_id_col, how="inner")
    return merged


def compute_correlations(df: pd.DataFrame) -> dict:
    """Compute Pearson and Spearman correlations between human and LLM scores."""

    results = {}
    pairs = [
        ("accuracy_human_mean", "evaluation.accuracy"),
        ("completeness_human_mean", "evaluation.completeness"),
        ("clarity_human_mean", "evaluation.clarity"),
    ]
    for human_col, llm_col in pairs:
        r_p, lo_p, hi_p = pearsonr_with_ci(df[human_col].values, df[llm_col].values)
        r_s, lo_s, hi_s = spearmanr_with_ci(df[human_col].values, df[llm_col].values)
        prefix = f"{human_col}_vs_{llm_col}"
        results[f"{prefix}_pearson"] = r_p
        results[f"{prefix}_pearson_lo"] = lo_p
        results[f"{prefix}_pearson_hi"] = hi_p
        results[f"{prefix}_spearman"] = r_s
        results[f"{prefix}_spearman_lo"] = lo_s
        results[f"{prefix}_spearman_hi"] = hi_s
    return results
