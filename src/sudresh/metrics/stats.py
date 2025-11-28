from __future__ import annotations

from typing import Tuple

import numpy as np
from scipy import stats


def bootstrap_mean_ci(
    values: np.ndarray,
    n_boot: int = 1000,
    alpha: float = 0.05,
    random_state: int | None = 0,
) -> Tuple[float, float, float]:
    """Compute bootstrap mean and confidence interval.

    Parameters
    ----------
    values:
        1D array of numeric values.
    n_boot:
        Number of bootstrap resamples.
    alpha:
        Significance level (0.05 -> 95% CI).
    random_state:
        Optional seed for reproducibility.

    Returns
    -------
    mean:
        Empirical mean.
    lo:
        Lower bound of the (1 - alpha) CI.
    hi:
        Upper bound of the (1 - alpha) CI.
    """

    values = np.asarray(values, dtype=float)
    rng = np.random.default_rng(random_state)
    boot = []
    for _ in range(n_boot):
        sample = rng.choice(values, size=len(values), replace=True)
        boot.append(sample.mean())
    boot = np.array(boot)
    mean = values.mean()
    lo = np.quantile(boot, alpha / 2.0)
    hi = np.quantile(boot, 1.0 - alpha / 2.0)
    return float(mean), float(lo), float(hi)


def pearsonr_with_ci(
    x: np.ndarray,
    y: np.ndarray,
    alpha: float = 0.05,
) -> Tuple[float, float, float]:
    """Pearson correlation with Fisher-transformed CI."""

    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    r, _ = stats.pearsonr(x, y)
    n = len(x)
    if n <= 3:
        return float(r), float("nan"), float("nan")
    z = 0.5 * np.log((1 + r) / (1 - r))
    se = 1 / np.sqrt(n - 3)
    z_crit = stats.norm.ppf(1 - alpha / 2.0)
    lo_z = z - z_crit * se
    hi_z = z + z_crit * se
    lo = (np.exp(2 * lo_z) - 1) / (np.exp(2 * lo_z) + 1)
    hi = (np.exp(2 * hi_z) - 1) / (np.exp(2 * hi_z) + 1)
    return float(r), float(lo), float(hi)


def spearmanr_with_ci(
    x: np.ndarray,
    y: np.ndarray,
    n_boot: int = 1000,
    alpha: float = 0.05,
    random_state: int | None = 0,
) -> Tuple[float, float, float]:
    """Spearman correlation with bootstrap CI."""

    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    r, _ = stats.spearmanr(x, y)
    rng = np.random.default_rng(random_state)
    boot = []
    n = len(x)
    for _ in range(n_boot):
        idx = rng.choice(np.arange(n), size=n, replace=True)
        rb, _ = stats.spearmanr(x[idx], y[idx])
        boot.append(rb)
    boot = np.array(boot)
    lo = np.quantile(boot, alpha / 2.0)
    hi = np.quantile(boot, 1.0 - alpha / 2.0)
    return float(r), float(lo), float(hi)
