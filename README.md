# sud-resh-benchmark

**Distilled Reasoning Models Lead Section-wise Extraction from Full Russian Court Decisions**

This repository contains the code, configuration, and documentation that accompany the
benchmarking study of 15 open instruction-following LLMs on **sud-resh-benchmark** with
an LLM-as-a-Judge protocol. The benchmark focuses on **section-wise extraction** from full
Russian court decisions across 10 areas of law and 7 legally salient sections.

- **Decisions:** 1,000 full judgments
- **Areas of law:** 10
- **Sections per decision:** 7
- **Models:** 15 open LLMs (instruction-tuned and distilled reasoning)
- **Judged generations:** 105,000
- **Rubric:** Accuracy, Completeness, Clarity (1–10)
- **Signals:** reference-free coverage, redundancy, structural consistency

This repository is designed to be a **reproducible, transparent, and modular** artifact
in the spirit of top-tier venues (ACL, EMNLP, NeurIPS). It includes:

- A Python package (`sudresh`) with data loaders, evaluation utilities, and metrics.
- Scripts and configs to reproduce the **leaderboards, tables, and figures** from the paper.
- A dedicated **human evaluation** module and protocol.
- Documentation for legal/ethical aspects, judge design, and dataset details.

---

## 1. Repository layout

At a glance:

```text
sud-resh-benchmark/
├── README.md
├── LICENSE
├── CITATION.cff
├── pyproject.toml
├── .gitignore
├── Makefile
│
├── configs/
│   ├── generation/
│   ├── judge/
│   └── analysis/
│
├── data/
│   ├── README.md
│   ├── hf_links.md
│   └── scripts/
│       └── download_hf_datasets.py
│
├── prompts/
│   ├── tasks/
│   └── judge/
│
├── src/
│   └── sudresh/
│       ├── data_loading.py
│       ├── inference.py
│       ├── judge.py
│       ├── metrics/
│       ├── visualization/
│       └── human_eval/
│
├── human_eval/
│   ├── protocol/
│   ├── analysis/
│   ├── raw_anonymized/
│   └── processed/
│
├── experiments/
│   ├── 01_run_inference.sh
│   ├── 02_run_judge.sh
│   ├── 03_generate_tables.py
│   ├── 04_plot_figures.py
│   └── paper_results/
│       └── run_all.sh
│
├── notebooks/
│   ├── 00_dataset_exploration.ipynb
│   ├── 01_reproduce_leaderboards.ipynb
│   └── 02_human_vs_llm_analysis.ipynb
│
├── docs/
│   ├── DATASET_CARD.md
│   ├── ETHICS_AND_LEGAL.md
│   ├── JUDGE_PROTOCOL.md
│   ├── REFERENCE_FREE_SIGNALS.md
│   ├── HUMAN_EVAL.md
│   ├── FAQ_FOR_REVIEWERS.md
│   └── POSSIBLE_EXTENSIONS.md
│
└── tests/
    ├── test_loading_scripts.py
    ├── test_metrics.py
    ├── test_reference_free.py
    └── test_prompts.py
```

---

## 2. Quick start

### 2.1. Installation

We recommend Python 3.10+.

```bash
git clone <REPO_URL> sud-resh-benchmark
cd sud-resh-benchmark

# install in editable mode
make install
# or
pip install -e .
```

The core dependencies are defined in `pyproject.toml` and include
`pandas`, `numpy`, `datasets`, and `matplotlib`. Extra dependencies for
LLM inference (e.g., `transformers`, `vllm`) are optional and can be
installed separately depending on your environment.

### 2.2. Download the Hugging Face datasets

The full benchmark does **not** ship with large data files. Instead,
we provide scripts to download them from the Hugging Face Hub.

```bash
make download-data
# equivalently
python data/scripts/download_hf_datasets.py
```

By default the script will create:

- `data/sud_resh_benchmark/` – instruction-level benchmark (7k examples).
- `data/evaluated_generations/` – judged outputs (105k rows).

See `data/README.md` and `docs/DATASET_CARD.md` for the exact schema.

---

## 3. Reproducing the main tables and figures

The repository is organized so that **one command** reproduces the
quantitative results from the paper:

```bash
make reproduce
# or, explicitly:
bash experiments/paper_results/run_all.sh
```

This pipeline performs:

1. **Inference** (if generations are not already present)

   ```bash
   bash experiments/01_run_inference.sh
   ```

2. **LLM-as-a-Judge evaluation**

   ```bash
   bash experiments/02_run_judge.sh
   ```

3. **Table generation** (LaTeX-ready)

   ```bash
   python experiments/03_generate_tables.py
   ```

4. **Figure generation** (PNG/PDF)

   ```bash
   python experiments/04_plot_figures.py
   ```

The mapping to the paper is documented in `docs/FAQ_FOR_REVIEWERS.md`:

- **Table 1** – Overall leaderboard (Accuracy, Completeness, Clarity, Overall, Length).
- **Table 2** – Best model per instruction (section).
- **Table 3** – Best model per area of law.
- **Table 4** – Pareto-efficient models on quality vs length.
- **Figure 1** – Overall comparison across models by rubric dimension.

---

## 4. Package overview (`sudresh`)

The Python package organizes the core functionality:

- `sudresh.data_loading` – utilities to load and validate the two HF datasets
  from local files.
- `sudresh.inference` – a generic interface for running models on section-wise
  extraction tasks (Hugging Face / vLLM compatible hooks).
- `sudresh.judge` – abstraction for LLM-as-a-Judge evaluation and parsing
  rubric scores.
- `sudresh.metrics` – reference-free signals (coverage, redundancy, structural
  consistency) and general statistics (correlations, bootstrap CIs).
- `sudresh.visualization` – plots for leaderboards, length–quality trade-off,
  and human vs LLM scores.
- `sudresh.human_eval` – data schemas, aggregation, agreement metrics, and
  comparison between human experts and the LLM judge.

Every module is documented and tested with lightweight unit tests in `tests/`.

---

## 5. Human expert evaluation

Beyond LLM-as-a-Judge, this repository includes a **full human evaluation block**
so that reviewers and practitioners can examine how well the automatic judge
aligns with domain experts:

- `human_eval/protocol/guidelines.md` – instructions for annotators
  (criteria, examples, edge cases).
- `human_eval/raw_anonymized/` – placeholder for per-annotator CSV files.
- `human_eval/processed/` – aggregated tables:
  - `human_scores_agg` – mean scores per example.
  - `human_vs_llm_scores` – joined human and LLM judge scores.
- `human_eval/analysis/compute_agreement.py` – inter-rater agreement metrics.
- `human_eval/analysis/correlate_human_llm.py` – Spearman/Pearson correlations,
  calibration curves, and descriptive plots.

A high-level narrative is given in `docs/HUMAN_EVAL.md`, and a worked example
lives in `notebooks/02_human_vs_llm_analysis.ipynb`.

---

## 6. Judge design and reference-free signals

The **LLM-as-a-Judge** design follows recent best practices:

- An explicit three-part rubric with examples.
- A clear penalty for section-extraneous verbosity and unsupported facts.
- Randomization of items to reduce position bias.
- Release of item-level justifications to support downstream auditing.

Details of the prompt, rubric, and known limitations are in:

- `docs/JUDGE_PROTOCOL.md`
- `prompts/judge/system_prompt.txt`
- `prompts/judge/evaluation_rubric.md`

Complementary **reference-free signals** are implemented in
`sudresh.metrics.reference_free` and documented in `docs/REFERENCE_FREE_SIGNALS.md`.
They provide cheap checks for coverage, redundancy, and structural consistency,
useful for CI-style regression testing during development.

---

## 7. Legal and ethical considerations

All decisions originate from public court portals under Federal Law 262-FZ
on access to information about court activities. The dataset preserves and,
where necessary, strengthens court-side pseudonymization.

See `docs/ETHICS_AND_LEGAL.md` for:

- Data sources and legal basis.
- Pseudonymization and de-identification strategy.
- License statement (GPLv3) and responsibilities of downstream users.

---

## 8. Possible improvements and extensions

Based on the paper and the released artifacts, this repository explicitly
tracks several avenues for improvement, documented in
`docs/POSSIBLE_EXTENSIONS.md`, including:

- Extending the corpus to additional courts and sections.
- Richer citation- and evidence-grounded evaluation.
- Multi-judge/jury-style evaluators and calibration.
- Multi-section generation and joint modeling.
- Cost/latency-normalized efficiency analysis.
- Multilingual extensions beyond Russian.

These ideas can be used as starting points for follow-up work or additional
submissions.

---

## 9. How to cite

If you use this repository, the datasets, or the benchmark results in your
research, please cite the accompanying paper. A machine-readable entry is
provided in `CITATION.cff`; a BibTeX snippet is also included there for
convenience.

