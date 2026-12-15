# MAYOMABO - Project State

Last updated: 2026-12-15

## Repository baseline

- Organization: Nucleon System Software Labs.
- Branch: `main`.
- GitHub: https://github.com/Nucle0n/mayomabo
- GitLab: https://gitlab.com/nss-labs/mayomabo
- Last confirmed GitHub commit: `8456d9d` (`docs: split functional feature catalog by domain`).
- GitLab synchronization and pipelines for this commit have not been independently verified.
- The original archive predates commit `4a0c58c`; its working documents are the audit baseline, supplemented by the catalog split.

## Progress and resumption point

- Phase 00: completed and validated.
- Phase 01: in progress; steps 01.01–01.09 validated; 01.10.01–01.10.03 completed.
- Step 01.10.04: documentary verification and consolidation in progress.
- Initial structural audit and domain catalog split completed; split pushed to GitHub.
- Resume at identifier and cross-reference consolidation, followed by semantic audit, individual traceability, functional requirement formalization and individual prioritization.
- Update README and CHANGELOG at the appropriate milestone; close 01.10, then perform 01.11 final audit and validation.

## Reference baseline

| Register | Count |
| --- | ---: |
| User profiles | 6 |
| Problems | 43 |
| Business needs | 55 |
| Functional domains | 16 |
| Features | 2264 |
| Business rules | 635 |
| Non-functional requirements | 165 |
| Constraints | 51 |
| Dependencies | 12 |
| Project risks | 18 |

## Open audit reservations

- Strategic objectives: the current vision document lists 10; the reported phase 01.03 source lists 11. Retrieve and compare the original source before changing the document.
- FCT-001 through FCT-577 were individually defined in 01.05. FCT-578 through FCT-2264 were individualized in 01.10 from previously validated families. Audit each population against its respective source and validation scope.
- The 635 business rules were translated and condensed. Numerical completeness was checked; full semantic equivalence remains unverified.
- Quantitative non-functional thresholds remain provisional except mandatory protections.
- Regulatory and provider constraints must be reassessed before any public distribution.
- Keep project risks RSK-001 through RSK-018 distinct from operational risk levels RSK-01 through RSK-04. The spelling RSK01 also occurs in explanatory text; do not normalize without checking context.
- Conceptual coverage totals conflict (48/7 versus 47/8); reconcile individual qualifications against source evidence. Do not equate conceptual coverage with implementation or testing.
- Individual REQ-F definitions, traceability and prioritization remain pending.
- The catalog split introduced extra blank lines at EOF in 16 domain documents; remove them in the next documentary commit.
- Original phase sources are needed for historical semantic equivalence checks; the consolidated repository alone cannot establish equivalence.

## Working conventions

Preserve existing identifiers and validated decisions. Use American English for repository documentation. Prefer reproducible automated audits, concise but exhaustive documentation, and explicit evidence and uncertainty. Do not select implementation technologies prematurely. Update this file at meaningful milestones, recording the last confirmed baseline, unresolved reservations and exact resumption point.
