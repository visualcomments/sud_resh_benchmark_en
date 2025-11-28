"""Entry point for comparing human and LLM-as-a-Judge scores."""

from __future__ import annotations

from pathlib import Path

from sudresh.human_eval.compare_human_vs_llm import join_human_and_llm, compute_correlations


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    human_agg_path = root / "human_eval" / "processed" / "human_scores_agg.parquet"
    eval_generations_path = root / "data" / "evaluated_generations" / "train.parquet"

    df = join_human_and_llm(human_agg_path, eval_generations_path)
    results = compute_correlations(df)

    print("Human vs LLM correlations:")
    for k, v in results.items():
        print(f"{k}: {v:.3f}")


if __name__ == "__main__":
    main()
