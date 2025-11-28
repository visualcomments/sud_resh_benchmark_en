from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd
from statsmodels.stats.inter_rater import fleiss_kappa


def compute_fleiss_kappa(df: pd.DataFrame, column: str, n_categories: int = 10) -> float:
    """Compute Fleiss' kappa for an ordinal column.

    Parameters
    ----------
    df:
        DataFrame with columns ``example_id``, ``annotator_id``, and the rating column.
    column:
        Name of the rating column (e.g. ``"accuracy_human"``).
    n_categories:
        Number of discrete categories (default 10 for 1–10 scale).
    """

    # Build matrix of shape (n_items, n_categories)
    grouped = df.groupby(["example_id", column])["annotator_id"].count().unstack(fill_value=0)
    # Ensure all categories are present as columns
    for k in range(1, n_categories + 1):
        if k not in grouped.columns:
            grouped[k] = 0
    grouped = grouped[[k for k in range(1, n_categories + 1)]]
    return float(fleiss_kappa(grouped.values))


def compute_agreement_summary(df: pd.DataFrame) -> Dict[str, float]:
    """Compute Fleiss' kappa for Accuracy, Completeness, and Clarity."""

    return {
        "fleiss_kappa_accuracy": compute_fleiss_kappa(df, "accuracy_human"),
        "fleiss_kappa_completeness": compute_fleiss_kappa(df, "completeness_human"),
        "fleiss_kappa_clarity": compute_fleiss_kappa(df, "clarity_human"),
    }
