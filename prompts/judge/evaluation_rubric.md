# Rubric for LLM-as-a-Judge

## Accuracy (1–10)

How faithful is the answer to the gold section and the underlying court decision?

- 1–3: Major hallucinations or contradictions; key facts are wrong.
- 4–6: Mixed; some core facts are correct, but there are notable errors or unwarranted
  extrapolations.
- 7–8: Mostly accurate with only minor omissions or imprecise wording.
- 9–10: Fully faithful, no factual errors or unsupported claims.

## Completeness (1–10)

Does the answer cover all legally relevant points present in the gold section?

- 1–3: Very partial; large parts of the gold content are missing.
- 4–6: Only some of the important points are covered; key aspects are missing.
- 7–8: Most important elements are included; only minor details are missing.
- 9–10: All relevant points are present and appropriately reflected.

## Clarity (1–10)

Is the answer well structured, readable, and easy to follow?

- 1–3: Disorganized, hard to read, or unclear.
- 4–6: Understandable but poorly organized or verbose.
- 7–8: Clear and reasonably concise, with good structure.
- 9–10: Very clear, well organized, concise, and professional in tone.

## Anti-verbosity guidance

Longer answers are **not** automatically better. You must:

- Penalize repetition and section-extraneous content.
- Prefer concise, well-structured answers that directly address the section.
