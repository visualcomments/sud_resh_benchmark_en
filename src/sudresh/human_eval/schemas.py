from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class HumanAnnotation:
    """Single annotation entry from a human expert.

    Attributes
    ----------
    example_id:
        Identifier for the (decision, section, model) triple.
    annotator_id:
        Pseudonymous identifier for the annotator.
    accuracy:
        Accuracy score (1–10).
    completeness:
        Completeness score (1–10).
    clarity:
        Clarity score (1–10).
    comment:
        Optional free-form comment.
    """

    example_id: str
    annotator_id: str
    accuracy: int
    completeness: int
    clarity: int
    comment: Optional[str] = None


@dataclass
class AggregatedScores:
    """Aggregated human scores per example."""

    example_id: str
    n_annotators: int
    accuracy_mean: float
    completeness_mean: float
    clarity_mean: float
