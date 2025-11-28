# DATASET CARD – sud-resh-benchmark

This dataset card summarizes the two Hugging Face releases used in the
sud-resh-benchmark suite.

## 1. Overview

sud-resh-benchmark is a section-wise extraction benchmark over full Russian
court decisions from courts of general jurisdiction. Each decision gives rise
to seven instruction-following tasks:

1. Plaintiff claims
2. Plaintiff arguments
3. Defendant arguments
4. Evaluation of evidence
5. Intermediate conclusions
6. Applicable laws
7. Judgment summary

The benchmark focuses on **long-context, legally structured extraction** rather
than short QA or classification.

## 2. Data sources and legal basis

- Source portals: national portal GAS "Pravosudie" and related public portals
  for courts of general jurisdiction in the Russian Federation.
- Legal basis: Federal Law 262-FZ on ensuring access to information about the
  activities of courts.
- Pseudonymization: court-provided pseudonymization (e.g. placeholders for
  personal names) is preserved; residual traces are removed or masked.

Details are further discussed in `docs/ETHICS_AND_LEGAL.md`.

## 3. Datasets

### 3.1. sud_resh_benchmark (instructions + gold sections)

**Split:** `train` (7,000 rows = 1,000 decisions × 7 sections)

**Recommended fields:**

- `id` – unique identifier for the (decision, section) task.
- `category` – one of 10 area-of-law codes:

  - `sud_resh_admin_pravo`
  - `sud_resh_const_pravo`
  - `sud_resh_eco_pravo`
  - `sud_resh_fin_pravo`
  - `sud_resh_grazhd_pravo`
  - `sud_resh_sem_pravo`
  - `sud_resh_soc_pravo`
  - `sud_resh_trud_pravo`
  - `sud_resh_ugol_pravo`
  - `sud_resh_zhil_pravo`

- `model_name` – seed LLM used in assisted extraction.
- `instruction` – section-wise instruction in Russian.
- `text` – full body of the court decision.
- `correct_answer` – gold section text.
- `section` – the section type (one of seven entries above).
- `source` – portal / court identifier.

### 3.2. evaluated_generations (model outputs + judged scores)

**Split:** `train` (105,000 rows = 15 models × 7,000 tasks)

**Recommended fields:**

- `example_id` – identifier linking to `sud_resh_benchmark.id`.
- `model_name`
- `section`
- `output_text`
- `output_len` – length of the model output (tokens or characters).
- `generation_time` – wall-clock generation time (seconds).
- `evaluation.accuracy` – 1–10 rubric score.
- `evaluation.completeness` – 1–10 rubric score.
- `evaluation.clarity` – 1–10 rubric score.
- `judge_comment` – short justification from the LLM judge.

## 4. Intended uses

- Benchmarking open LLMs on long-form legal extraction.
- Studying section-wise routing policies (e.g., which models to use per section).
- Evaluating length–quality trade-offs under a fixed rubric.
- Providing a reusable evaluation harness for legal RAG pipelines.

## 5. Limitations

- The corpus is limited to courts of general jurisdiction and does not cover
  all Russian jurisdictions (e.g., arbitrazh courts).
- Gold sections rely on LLM-assisted extraction and expert screening, which
  may introduce stylistic anchoring.
- Legal practice and language evolve; scores should be interpreted in the
  context of the collection period.

## 6. Citation

If you use this dataset, please cite the accompanying paper and this repository.
