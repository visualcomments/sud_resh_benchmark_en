"""Entry point for computing agreement statistics from raw annotations."""

from __future__ import annotations

from pathlib import Path

from sudresh.human_eval.aggregate_annotations import merge_raw_annotations
from sudresh.human_eval.agreement_metrics import compute_agreement_summary


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    raw_dir = root / "human_eval" / "raw_anonymized"
    df = merge_raw_annotations(raw_dir)
    summary = compute_agreement_summary(df)
    print("Agreement summary:")
    for k, v in summary.items():
        print(f"{k}: {v:.3f}")


if __name__ == "__main__":
    main()
