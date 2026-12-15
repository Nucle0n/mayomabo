# MAYOMABO - Project State

Last updated: 2026-12-15

## Repository baseline

- Organization: Nucleon System Software Labs.
- Branch: `main`.
- GitHub: https://github.com/Nucle0n/mayomabo
- GitLab: https://gitlab.com/nss-labs/mayomabo
- Last confirmed GitHub commit: `82b9aff` (`docs: establish project state tracking and normalize catalog formatting`).
- GitLab synchronization and pipelines for this commit have not been independently verified.
- The original archive predates commit `4a0c58c`; its working documents are the audit baseline, supplemented by the catalog split.

## Progress and resumption point

- Phase 00: completed and validated.
- Phase 01: in progress; steps 01.01–01.09 validated; 01.10.01–01.10.03 completed.
- Step 01.10.04: documentary verification and consolidation in progress.
- Initial structural audit and domain catalog split completed and pushed to GitHub (`8456d9d`). Project state tracking established and all 16 domain file endings normalized (`82b9aff`); staged whitespace check passed.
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
- Keep project risks RSK-001 through RSK-018 distinct from operational risk levels RSK-01 through RSK-04. The legacy spelling RSK01 was found in two explanatory passages; normalization to the DOM-06 spelling is prepared, pending integration.
- Conceptual coverage totals conflict (48/7 versus 47/8); reconcile individual qualifications against source evidence. Do not equate conceptual coverage with implementation or testing.
- Individual REQ-F definitions, traceability and prioritization remain pending.
- Original phase sources are needed for historical semantic equivalence checks; the consolidated repository alone cannot establish equivalence.

## Working conventions

Preserve existing identifiers and validated decisions. Use American English for repository documentation. Prefer reproducible automated audits, concise but exhaustive documentation, and explicit evidence and uncertainty. Do not select implementation technologies prematurely. Update this file at meaningful milestones, recording the last confirmed baseline, unresolved reservations and exact resumption point.

## Session continuity protocol

The repository is the authoritative source of project context. Conversation history is supplementary, not a prerequisite for resuming work.

- Maintain this file at meaningful milestones and before changing sessions. Record completed, integrated, and validated work separately; include unresolved findings, source limitations, decisions, pending artifacts, and the exact next action.
- Record durable decisions in the appropriate specifications or decision records, and reference them here rather than duplicating their content.
- Preserve reproducible audit scripts and significant evidence in an appropriate repository location. Never commit credentials or private mailbox data.
- Keep repository documentation in American English and working conversations in French. Explain proposed terminal and Git commands. Provide downloadable documentation files and avoid unnecessary intermediate approvals.
- Before handoff, check repository status, commit intended changes, and confirm the remote push. Record the last confirmed baseline; do not attempt to embed a commit's own hash in its contents.
- From the repository root, export the committed snapshot with `git archive --format=zip --prefix=mayomabo/ --output="../mayomabo-$(git rev-parse --short HEAD).zip" HEAD`. Uncommitted and untracked files are excluded; check them before export.
- In the next session, provide the archive and the following instruction: "Resume MAYOMABO from docs/PROJECT-STATE.md. Verify the supplied repository snapshot, follow the documented conventions, and continue at the exact resumption point without reopening validated work."
- If a historical source is unavailable, preserve the reservation and continue independent work. Do not treat reconstructed context as original evidence.

## Identifier audit checkpoint

- Automated audit of the reconstructed snapshot found all expected primary identifiers in catalog rows, no unexpected primary mentions matching the checked syntax, and no broken Markdown file targets. DOM rows repeat across index and mapping tables.
- 378 letter-qualified table identifiers were detected, with no differing second-column labels among repeated identifiers. Inline-only identifiers, range expansion, anchor links and semantic equivalence remain outside this check.
- Extended audit of the reconstructed snapshot checked 507 recognized identifier ranges with no remaining range candidates. Ordered nomenclature definitions and ENF family headings are recognized. REQ-F001 remains a syntax example pending formal requirements. No Markdown anchor links were detected; anchor resolution has not been exercised on repository links.
- The 48/7 versus 47/8 conceptual coverage discrepancy remains unresolved; individual qualifications and historical evidence are required. No distribution was selected.
- Next action: run the extended identifier audit locally, integrate the nomenclature corrections and audit evidence, then consolidate individual traceability. Historical semantic equivalence and broader inline syntax coverage remain open.
