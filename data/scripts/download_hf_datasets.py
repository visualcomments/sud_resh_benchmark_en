"""Utility script to download sud-resh-benchmark datasets from Hugging Face.

This script uses the `datasets` library and saves local copies under `data/`.

It is intentionally simple: for large-scale experiments you might want to
shard the data, cache it on faster storage, or convert to your preferred
format. For the purposes of this benchmark, a single Parquet or JSONL file
per split is sufficient.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from datasets import load_dataset


SUD_RESH_DATASET_ID = "sud-resh-benchmark/sud_resh_benchmark"
EVAL_GENERATIONS_DATASET_ID = "sud-resh-benchmark/evaluated_generations"


def download_dataset(dataset_id: str, out_dir: Path, split: str = "train") -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"Loading {dataset_id!r} (split={split!r}) from the Hugging Face Hub...")
    ds = load_dataset(dataset_id, split=split)

    # Save as Parquet and JSONL for convenience
    parquet_path = out_dir / f"{split}.parquet"
    jsonl_path = out_dir / f"{split}.jsonl"

    print(f"Saving Parquet to {parquet_path}")
    ds.to_parquet(parquet_path)

    print(f"Saving JSONL to {jsonl_path}")
    ds.to_json(jsonl_path, orient="records", lines=True)

    print("Done.")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--sud-resh-id",
        type=str,
        default=SUD_RESH_DATASET_ID,
        help="Hugging Face dataset id for sud_resh_benchmark.",
    )
    parser.add_argument(
        "--eval-generations-id",
        type=str,
        default=EVAL_GENERATIONS_DATASET_ID,
        help="Hugging Face dataset id for evaluated_generations.",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[2]  # repo root
    sud_resh_dir = root / "data" / "sud_resh_benchmark"
    eval_gen_dir = root / "data" / "evaluated_generations"

    download_dataset(args.sud_resh_id, sud_resh_dir, split="train")
    download_dataset(args.eval_generations_id, eval_gen_dir, split="train")


if __name__ == "__main__":
    main()
