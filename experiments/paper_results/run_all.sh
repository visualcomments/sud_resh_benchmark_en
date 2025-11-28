#!/usr/bin/env bash
set -euo pipefail

# High-level reproduction script used by README (make reproduce).

# 1) Optionally run inference (or skip if generations already exist).
if [ "${SKIP_INFERENCE:-0}" -ne 1 ]; then
  bash experiments/01_run_inference.sh
fi

# 2) Optionally run the LLM-as-a-Judge pipeline.
if [ "${SKIP_JUDGING:-0}" -ne 1 ]; then
  bash experiments/02_run_judge.sh
fi

# 3) Generate tables and figures.
python experiments/03_generate_tables.py
python experiments/04_plot_figures.py
