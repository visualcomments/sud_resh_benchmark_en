"""sudresh: utilities for the sud-resh-benchmark.

This package provides a thin, well-documented layer around the benchmark
artifacts so that:

- reviewers can easily inspect data loading and evaluation logic;
- practitioners can plug in their own models and judgment providers;
- future work can extend the benchmark with minimal friction.
"""

__all__ = [
    "data_loading",
    "inference",
    "judge",
]
