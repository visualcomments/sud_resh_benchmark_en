from sudresh.metrics.reference_free import (
    compute_coverage,
    compute_redundancy,
    compute_structural_consistency,
)


def test_empty_inputs():
    assert compute_coverage("", "") == 0.0
    assert compute_redundancy("") == 0.0
    assert compute_structural_consistency("", "claims") == 0.0


def test_applicable_laws_structure():
    text = "- Art. 1 Civil Code\n- Art. 2 Civil Code"
    score = compute_structural_consistency(text, "applicable_laws")
    assert score > 0.5
