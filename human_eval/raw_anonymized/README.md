This directory is intended to hold **anonymized raw annotations** from human
experts. Each file should be a CSV with the following columns:

- example_id
- annotator_id (pseudonymized)
- accuracy_human (1–10)
- completeness_human (1–10)
- clarity_human (1–10)
- comment (optional)

These files are not included in the public repository by default. You can
place a small synthetic example here for smoketesting if desired.
