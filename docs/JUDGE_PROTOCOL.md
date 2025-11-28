# JUDGE PROTOCOL – LLM-as-a-Judge

This document describes the design of the LLM-based evaluator used in
sud-resh-benchmark.

## 1. Overview

The evaluator is an instruction-following LLM that, given a **gold section**
and a **candidate model output**, assigns three rubric scores:

- Accuracy (1–10)
- Completeness (1–10)
- Clarity (1–10)

It also produces a short textual justification.

## 2. Prompt structure

The judging prompt consists of:

1. A **system prompt** specifying the role of the evaluator and its duties
   (see `prompts/judge/system_prompt.txt`).
2. A specification of the three rubric dimensions with examples
   (see `prompts/judge/evaluation_rubric.md`).
3. Few-shot examples of good and bad answers with scores
   (see `prompts/judge/few_shot_examples.json`).
4. The actual inputs:

   - Section type
   - Gold section
   - Candidate output

The prompt explicitly instructs the judge to **penalize section-extraneous
verbosity** and unsupported facts.

## 3. Known biases and mitigations

Several studies have documented issues such as position bias, length bias, and
self-preference in LLM-based evaluation. To mitigate them we:

- Use a structured rubric with clearly separated dimensions.
- Emphasize faithfulness and concision rather than length per se.
- Penalize copying of large portions of the source decision.
- Randomize item order (where list-wise comparison is used).
- Release item-level justifications so that users can audit decisions.

Nevertheless, some residual bias may remain, especially at the item level.
We therefore recommend complementing LLM-based judgments with:

- Human evaluation on a stratified subset of examples.
- Reference-free signals (coverage, redundancy, structure) as regression checks.
