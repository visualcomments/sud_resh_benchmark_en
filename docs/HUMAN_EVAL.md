# HUMAN EVALUATION OVERVIEW

This document summarizes the human evaluation component of
sud-resh-benchmark.

## 1. Goals

Human evaluation serves two main purposes:

1. Validate how well the LLM-as-a-Judge aligns with domain experts.
2. Provide an upper bound on evaluation quality and identify judge failure modes.

## 2. Protocol

- Experts are legal practitioners with experience in Russian case law.
- Each example consists of a full decision, a target section type, a gold
  section, and a model-generated candidate.
- Annotators score the candidate on Accuracy, Completeness, and Clarity (1–10).
- A shared guideline document (`human_eval/protocol/guidelines.md`) ensures
  consistent interpretation of the scales.

## 3. Data layout

- Raw anonymized annotations live in `human_eval/raw_anonymized/` (not
  included by default).
- Aggregation and agreement scripts live in `human_eval/analysis/`.
- Processed tables (means and merged human–LLM scores) live in
  `human_eval/processed/`.

## 4. Analysis

Typical analyses include:

- Inter-rater agreement using Fleiss' kappa for the three dimensions.
- Correlations between human means and LLM judge scores.
- Calibration plots showing where the judge tends to over- or under-estimate
  human ratings.

See `notebooks/02_human_vs_llm_analysis.ipynb` for an example notebook.
