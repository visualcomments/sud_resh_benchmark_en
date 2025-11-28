"""Generate LaTeX tables for the main results in the paper."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from sudresh.data_loading import load_evaluated_generations, compute_overall_score


def main() -> None:
    df = load_evaluated_generations()
    df = compute_overall_score(df)

    # Example: overall leaderboard (Table 1)
    leaderboard = (
        df.groupby("model_name")[["evaluation.accuracy", "evaluation.completeness", "evaluation.clarity", "overall", "output_len"]]
        .mean()
        .sort_values("overall", ascending=False)
    )

    latex = leaderboard.to_latex(float_format="%.3f", bold_rows=True)
    out_dir = Path("experiments") / "paper_results"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "table1_leaderboard.tex"
    out_path.write_text(latex, encoding="utf-8")
    print(f"Wrote Table 1 LaTeX to {out_path}")

    # Additional tables (per-instruction, per-domain, Pareto frontier) can be
    # produced in a similar manner.
    # For brevity we only provide the skeleton here.
    print("You can extend this script to generate Tables 2–4 as needed.")


if __name__ == "__main__":
    main()
