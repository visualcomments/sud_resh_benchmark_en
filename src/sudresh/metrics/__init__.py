"""Metrics and statistics utilities for sud-resh-benchmark."""

from .reference_free import compute_coverage, compute_redundancy, compute_structural_consistency
from .stats import pearsonr_with_ci, spearmanr_with_ci, bootstrap_mean_ci

__all__ = [
    "compute_coverage",
    "compute_redundancy",
    "compute_structural_consistency",
    "pearsonr_with_ci",
    "spearmanr_with_ci",
    "bootstrap_mean_ci",
]
