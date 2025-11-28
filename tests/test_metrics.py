import numpy as np

from sudresh.metrics import (
    compute_coverage,
    compute_redundancy,
    compute_structural_consistency,
    pearsonr_with_ci,
    spearmanr_with_ci,
)


def test_reference_free_signals_range():
    src = "A B C D"
    gen = "A B A B"
    cov = compute_coverage(src, gen)
    red = compute_redundancy(gen)
    struct = compute_structural_consistency(gen, "claims")
    assert 0.0 <= cov <= 1.0
    assert 0.0 <= red <= 1.0
    assert 0.0 <= struct <= 1.0


def test_stats_correlations_ci_shape():
    x = np.arange(10)
    y = np.arange(10)
    r_p, lo_p, hi_p = pearsonr_with_ci(x, y)
    r_s, lo_s, hi_s = spearmanr_with_ci(x, y, n_boot=100)
    assert lo_p <= r_p <= hi_p
    assert lo_s <= r_s <= hi_s
