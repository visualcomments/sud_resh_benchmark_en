# ETHICS AND LEGAL CONSIDERATIONS

This document summarizes key legal and ethical aspects of sud-resh-benchmark.

## 1. Data sources and law 262-FZ

The benchmark is built from **publicly available** Russian court decisions
published on portals such as GAS "Pravosudie". Publication and access are
governed by Federal Law No. 262-FZ (Dec. 22, 2008) on ensuring access to
information about the activities of courts.

We follow these principles:

- We only use decisions already made public by the courts.
- We preserve court-side pseudonymization and, where necessary, strengthen it.
- We do not attempt to deanonymize parties or reconstruct hidden identifiers.

## 2. Pseudonymization and privacy

Court decisions often contain placeholders for personally identifiable
information. In addition:

- Residual personal data in metadata fields are normalized or masked.
- The dataset is intended for research on legal NLP and not for profiling
  individuals.

Users remain responsible for complying with all applicable privacy and data
protection laws in their jurisdiction.

## 3. License (GPLv3)

Both the **code** and **derived datasets** in this repository are released
under GPLv3. This implies, among other things:

- If you redistribute modified versions, you must keep them under GPLv3.
- You must provide access to the source code of such modifications.

For practical use in production systems, consider isolating benchmark usage
from proprietary components in accordance with GPLv3 requirements.

## 4. Responsible use

- Do not use this benchmark to build systems that make unreviewed legal
  decisions or provide legal advice without human oversight.
- Keep the known failure modes in mind (role confusion, citation drift,
  hallucinations) and retain a qualified human in the loop.
