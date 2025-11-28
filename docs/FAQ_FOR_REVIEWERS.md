# FAQ FOR REVIEWERS

This document anticipates common questions from reviewers of the benchmark.

## Q1. How do I reproduce the main tables and figures?

Use:

```bash
make download-data
make reproduce
```

This calls:

- `experiments/01_run_inference.sh` – inference (placeholder; use your logs).
- `experiments/02_run_judge.sh` – LLM-as-a-Judge evaluation (placeholder).
- `experiments/03_generate_tables.py` – LaTeX tables (Table 1 + skeletons).
- `experiments/04_plot_figures.py` – main quality–length figure.

You can adapt the placeholder scripts to your compute environment.

## Q2. Where are the exact decoding and judge configs?

- Model configs: `configs/generation/*.yaml`
- Judge config: `configs/judge/judge_gpt4o.yaml`
- Rubric text: `prompts/judge/evaluation_rubric.md`

## Q3. How do I check that the judge is not just rewarding length?

You can:

1. Run `experiments/04_plot_figures.py` to visualize the quality–length
   frontier at the model level.
2. Use `sudresh.metrics.stats.pearsonr_with_ci` to compute correlations
   between length and scores at varying granularities (per model, per section,
   per domain).

## Q4. How can I inspect failure modes?

- Inspect `judge_comment` fields in the evaluated generations dataset.
- Use the human evaluation tools in `human_eval/` to identify disagreements.
- Tag examples with role confusion, citation errors, or verbosity issues.

## Q5. Is the benchmark specific to Russian?

The current release targets Russian courts of general jurisdiction. However,
the code and protocol are language-agnostic and can be reused for other
jurisdictions and languages given suitable data and legal expertise.
