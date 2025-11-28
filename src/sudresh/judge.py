from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Any, Iterable, List, Callable


@dataclass
class JudgeConfig:
    """Configuration for the LLM-as-a-Judge component.

    This class reflects the essentials of ``configs/judge/judge_gpt4o.yaml``.
    It intentionally does not hard-code any provider details.
    """

    model_name: str
    system_prompt: str
    evaluation_rubric: str


@dataclass
class JudgedExample:
    example_id: str
    model_name: str
    section: str
    output_text: str
    gold_text: str
    scores: Dict[str, float]
    justification: str


class BaseJudge:
    """Abstract judge interface.

    Concrete implementations should wrap an actual LLM endpoint and implement
    the :meth:`score_one` method. For unit tests and offline development,
    a simple heuristic or random judge can be used.
    """

    def __init__(self, config: JudgeConfig):
        self.config = config

    def score_one(
        self,
        example_id: str,
        section: str,
        output_text: str,
        gold_text: str,
    ) -> JudgedExample:
        """Score a single model output.

        Returns a :class:`JudgedExample` with numeric scores for the three
        rubric dimensions and a free-form textual justification.
        """
        raise NotImplementedError


class DummyJudge(BaseJudge):
    """A simple deterministic judge used for smoketests.

    This implementation does **not** rely on an external LLM. Instead,
    it assigns scores based on trivial heuristics:

    - longer answers tend to get slightly higher completeness;
    - very short or empty answers get low scores across the board.

    This is purely a development helper; it is not meant for real evaluation.
    """

    def score_one(
        self,
        example_id: str,
        section: str,
        output_text: str,
        gold_text: str,
    ) -> JudgedExample:
        length = len(output_text.strip())
        if length == 0:
            acc = compl = clar = 1.0
            justification = "Empty output."
        else:
            # extremely naive scoring to keep dependencies minimal
            acc = 5.0
            compl = min(10.0, 3.0 + length / 400.0)
            clar = 6.0
            justification = "DummyJudge: placeholder heuristic scores."

        return JudgedExample(
            example_id=example_id,
            model_name=self.config.model_name,
            section=section,
            output_text=output_text,
            gold_text=gold_text,
            scores={
                "accuracy": acc,
                "completeness": compl,
                "clarity": clar,
            },
            justification=justification,
        )
