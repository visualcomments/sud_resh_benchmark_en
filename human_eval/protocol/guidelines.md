# Human evaluation guidelines (English)

This document describes how human experts should annotate the quality of
model-generated sections for **sud-resh-benchmark**.

## Task

For each example you will see:

1. The full text of a Russian court decision.
2. The target section type (e.g., *plaintiff claims*, *applicable laws*).
3. A gold reference section extracted from the decision.
4. A model-generated candidate section.

Your job is to score the candidate along three dimensions using a **1–10**
integer scale, where higher is better:

- **Accuracy (1–10)** – faithfulness to the gold section and underlying decision.
- **Completeness (1–10)** – coverage of all legally relevant points from the gold.
- **Clarity (1–10)** – organization, readability, and style.

Please score each dimension independently.

## Scales

### Accuracy

- **1–3** – serious factual issues; important facts wrong or invented.
- **4–6** – mixed; some key facts correct but with notable errors or omissions.
- **7–8** – mostly faithful; only minor inaccuracies or unclear phrasing.
- **9–10** – fully faithful; no factual errors or unsupported claims.

### Completeness

- **1–3** – very partial; misses most of the crucial content.
- **4–6** – covers some important points but omits others.
- **7–8** – covers almost everything important; only minor details missing.
- **9–10** – fully covers the content of the gold section.

### Clarity

- **1–3** – disorganized, confusing, or hard to read.
- **4–6** – understandable but poorly structured or verbose.
- **7–8** – clear, reasonably concise, and well structured.
- **9–10** – very clear, concise, and well structured; professional style.

## General instructions

- Focus on the **candidate answer** and how it compares to the **gold section**.
- Do NOT judge the underlying court decision or the gold section.
- Ignore minor typos unless they significantly hinder understanding.
- When unsure, use the middle of the scale (5–6) and add a brief comment.

## Comments and error tags (optional)

You may add short comments or tags such as:

- `role_confusion` – mixes plaintiff and defendant roles.
- `citation_issue` – mis-cites or misattributes laws.
- `verbosity` – overly long or off-topic.
- `copying` – near-verbatim copy of the full decision rather than a section.

These comments are highly valuable for error analysis and future work.
