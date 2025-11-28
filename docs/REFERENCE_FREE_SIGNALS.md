# REFERENCE-FREE SIGNALS

In addition to rubric scores from the LLM judge, sud-resh-benchmark provides
three simple **reference-free signals** implemented in
`sudresh.metrics.reference_free`:

- **Coverage** – how much of the source decision's vocabulary appears in the
  candidate answer.
- **Redundancy** – how much lexical repetition the answer contains.
- **Structural consistency** – how well the answer matches simple structural
  expectations for the target section.

These signals do not replace human or LLM judgments but are useful for:

- CI-style regression checks during system development.
- Detecting obvious anomalies (e.g., degenerate repetition).
- Monitoring distribution shifts between model versions.

## 1. Coverage

We approximate coverage as:

> fraction of unique source tokens that appear in the generated answer.

This is implemented as token set overlap on lowercased whitespace tokens. It
is therefore a coarse proxy and should be interpreted qualitatively.

## 2. Redundancy

Redundancy is defined as:

> fraction of tokens in the answer that belong to types occurring at least
> twice in the answer.

High redundancy suggests over-repetition and can correlate with degenerate
generation patterns.

## 3. Structural consistency

We use simple, section-aware heuristics. For example:

- For `applicable_laws`, we expect a bullet-style list of citations.
- For other sections, we expect a small number of short paragraphs.

The function returns a score in `[0, 1]`, where higher is better.

Researchers are encouraged to refine these signals (e.g., by using proper
segmentation, morphology-aware tokenization, or section-specific templates).
