# Data directory

This directory does **not** contain the full benchmark data in git. Instead,
it provides pointers and scripts to download the Hugging Face datasets that
back sud-resh-benchmark.

The benchmark consists of two primary datasets:

1. **Instruction-level benchmark** (`sud_resh_benchmark`)

   - 7,000 rows (1,000 decisions × 7 sections).
   - One record per (decision, section) instruction.
   - Fields (conceptual):
     - `id`
     - `category` – one of 10 area-of-law codes
     - `model_name` – seed LLM used during assisted extraction
     - `instruction` – section-wise prompt
     - `text` – full decision text
     - `correct_answer` – gold section text
     - `source` – court portal / identifier

2. **Evaluated generations** (`evaluated_generations`)

   - 105,000 rows (15 models × 7,000 tasks).
   - One record per (model, decision, section) triple.
   - Fields (conceptual):
     - `example_id` – stable identifier matching the instruction-level dataset
     - `model_name`
     - `section` – target section type
     - `output_text`
     - `output_len`
     - `generation_time`
     - `evaluation.accuracy`
     - `evaluation.completeness`
     - `evaluation.clarity`
     - `judge_comment`

See `docs/DATASET_CARD.md` for full details and schema examples.
