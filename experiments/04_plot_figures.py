"""Generate core figures (e.g., quality vs length)."""

from __future__ import annotations

from pathlib import Path

from sudresh.data_loading import load_evaluated_generations, compute_overall_score
from sudresh.visualization.length_vs_quality import plot_length_vs_quality


def main() -> None:
    df = load_evaluated_generations()
    df = compute_overall_score(df)
    fig = plot_length_vs_quality(df, quality_col="overall", length_col="output_len")
    out_dir = Path("experiments") / "paper_results"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "figure_quality_length.png"
    fig.savefig(out_path)
    print(f"Wrote figure to {out_path}")


if __name__ == "__main__":
    main()
