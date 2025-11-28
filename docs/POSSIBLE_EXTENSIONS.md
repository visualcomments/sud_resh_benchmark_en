# POSSIBLE EXTENSIONS AND IMPROVEMENTS

This document collects possible extensions of sud-resh-benchmark, grounded
in the analysis of the paper and the released artifacts.

## 1. Dataset extensions

- **Additional jurisdictions.** Extend coverage to arbitrazh courts and higher
  courts to capture a broader range of drafting styles and legal issues.
- **Richer section taxonomy.** Split or refine sections such as "evaluation of
  evidence" (e.g., credibility vs sufficiency) or "applicable laws" (statutes
  vs case law).
- **Temporal slices.** Introduce time-based splits to study domain drift and
  robustness to changes in legislation and drafting practices.

## 2. Evaluation methodology

- **Multi-judge / jury evaluators.** Instead of a single LLM judge, use a
  diverse ensemble of judges and aggregate their scores (e.g., majority vote,
  trimmed mean) to reduce model-specific bias.
- **Calibrated scoring.** Investigate calibration techniques where judge
  scores are aligned with human rating distributions via post-hoc mapping.
- **Item-level length bias analysis.** The paper reports near-zero correlation
  between length and quality at the model level; a more granular analysis at
  the item level could reveal subtle residual biases and suggest improved
  prompt designs.

## 3. Human–LLM interaction

- **Adjudication workflows.** Use the LLM judge as a first-pass triage, with
  humans only reviewing borderline or high-uncertainty cases.
- **Error-aware prompting.** Incorporate human-identified failure modes
  (role confusion, citation drift) into judge prompts and re-evaluate.
- **Explanations as training data.** Use judge justifications and human
  comments to train better evaluators or critique models.

## 4. Task variations

- **Joint multi-section generation.** Instead of generating one section at a
  time, generate several sections jointly and study consistency across them.
- **Statute-grounded verification.** Add tasks that explicitly verify citations
  to statutes using external legal corpora or retrieval systems.
- **Retrieval-augmented setups.** Combine this benchmark with legal RAG
  evaluation (e.g., retrieval quality, evidence coverage) to measure full
  pipelines.

## 5. Efficiency and deployment

- **Cost/latency-normalized metrics.** Evaluate models not only on quality but
  also on throughput and latency, to inform practical deployment choices.
- **Dynamic routing policies.** Learn routing strategies that choose models per
  section and domain, balancing quality and inference cost.
- **Continuous integration.** Use reference-free signals and a subset of judged
  examples as a CI suite for regression testing in production systems.

These directions can motivate follow-up submissions or practical extensions of
the benchmark in industry settings.
