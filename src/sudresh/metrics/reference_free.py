from __future__ import annotations

from collections import Counter
from typing import Tuple


def _tokenize(text: str) -> list[str]:
    return [t for t in text.lower().split() if t]


def compute_coverage(source_text: str, generated_text: str) -> float:
    """Compute a simple reference-free coverage score.

    We approximate coverage as the proportion of unique tokens from the
    *source_text* that are present in the *generated_text*.

    The score is in the ``[0, 1]`` range, where values near 1 indicate that
    most lexical items in the source appear at least once in the answer.
    """

    src_tokens = set(_tokenize(source_text))
    if not src_tokens:
        return 0.0
    gen_tokens = set(_tokenize(generated_text))
    return len(src_tokens & gen_tokens) / len(src_tokens)


def compute_redundancy(generated_text: str) -> float:
    """Compute a simple redundancy score.

    We define redundancy as the fraction of tokens that are repeated at least
    once within the generated text.

    The score is in the ``[0, 1]`` range; higher values indicate more lexical
    repetition. It is intended as a coarse signal only.
    """

    tokens = _tokenize(generated_text)
    n = len(tokens)
    if n == 0:
        return 0.0
    counts = Counter(tokens)
    repeated = sum(c for c in counts.values() if c > 1)
    return repeated / n


def compute_structural_consistency(generated_text: str, section_type: str) -> float:
    """Heuristic structural consistency score.

    The exact structure depends on the section type. For example:

    - For ``"applicable_laws"`` we expect a bullet-style list of citations.
    - For other sections we expect short paragraphs or numbered items.

    This function returns a score in ``[0, 1]`` reflecting how well the text
    matches simple structural expectations.
    """

    text = generated_text.strip()
    if not text:
        return 0.0

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines:
        return 0.0

    if section_type == "applicable_laws":
        # Expect many lines starting with a bullet or dash.
        bullet_like = [ln for ln in lines if ln[0] in "-•*"]
        return len(bullet_like) / len(lines)

    # For other sections, prefer a small number of reasonably sized paragraphs.
    if len(lines) <= 5:
        return 1.0
    if len(lines) <= 10:
        return 0.7
    return 0.4
