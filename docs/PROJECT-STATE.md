# MAYOMABO - Project State

Last updated: 2026-12-15

## Repository baseline

- Organization: Nucleon System Software Labs.
- Branch: `main`.
- GitHub: https://github.com/Nucle0n/mayomabo
- GitLab: https://gitlab.com/nss-labs/mayomabo
- Last confirmed GitHub commit: `5ad8e3a` (`docs: consolidate identifier nomenclatures and cross-reference audits`).
- GitLab synchronization and pipelines for this commit have not been independently verified.
- The original archive predates commit `4a0c58c`; its working documents are the audit baseline, supplemented by the catalog split.

## Progress and resumption point

- Phase 00: completed and validated.
- Phase 01: in progress; steps 01.01–01.09 validated; 01.10.01–01.10.03 completed.
- Step 01.10.04: documentary verification and consolidation in progress.
- Initial structural audit and domain catalog split completed and pushed to GitHub (`8456d9d`). Project state tracking established and all 16 domain file endings normalized (`82b9aff`); staged whitespace check passed.
- Identifier and cross-reference consolidation was integrated in `5ad8e3a`. Resume at DOM-14 feature-centered traceability consolidation, followed by remaining domains, secondary-link review, functional requirement formalization and individual prioritization.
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
- Keep project risks RSK-001 through RSK-018 distinct from operational risk levels RSK-01 through RSK-04. The legacy spelling RSK01 was found in two explanatory passages; normalization to the DOM-06 spelling was integrated in `5ad8e3a`.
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
- Extended audit and nomenclature corrections were integrated in `5ad8e3a`; local staged whitespace check passed. Historical semantic equivalence and broader inline syntax coverage remain open.

## Individual traceability checkpoint

- Prepared reproducible extraction of documented relationships and grouped coverage candidates; local extraction confirmed (20,494 records; no extraction issues); commit pending. See [Traceability](specifications/functional/10-traceability.md).
- Earlier action: apply feature-centered consolidation to DOM-08 onward; revisit provisional and secondary links before final validation. Secondary links and historical evidence remain open.
- Deliver replacement files with their exact repository filenames. For multi-file updates, prefer ZIP archives preserving repository-relative paths.
- DOM-01 review: 88 candidates, 10 supported contributions, 25 enabling contributions, 53 not established. See [review](audits/01-10-04/dom-01-traceability-review.md). No source associations changed.

- DOM-02 review: 225 candidates; 104 not established, 104 enabling, 17 supported. See [review](audits/01-10-04/dom-02-traceability-review.md). Proposed qualifications only; no source associations changed.

- DOM-03 review: 508 candidates; 125 enabling, 336 not established, 47 supported. See [review](audits/01-10-04/dom-03-traceability-review.md). Proposed qualifications only.
- DOM-04 review: 587 candidates; 227 enabling, 319 not established, 41 supported. See [review](audits/01-10-04/dom-04-traceability-review.md). Proposed qualifications only.
- Review limitations: rationales cite feature and need definitions with a standardized qualification explanation; ambiguous cases and missing candidate links require further examination. DOM-03/DOM-12 potential overlap remains open. Architecture design and restoration must not be conflated with remote deployment and mailbox restoration.

- DOM-05 and DOM-06 preliminary screening: 1242 deferred, 212 enabling, 195 supported. Deferred pairs remain unqualified. Positive mappings are proposals, not validated traceability. See [DOM-05](audits/01-10-04/dom-05-traceability-review.md) and [DOM-06](audits/01-10-04/dom-06-traceability-review.md).

- Feature-centered method adopted: see Traceability section 9. DOM-05/06 compact matrices contain 236 provisional primary selections; prior screening retained unchanged. Do not count these as validated coverage.

- Local working archive supplied on 2026-12-15 is the current documentary baseline, not a verified remote snapshot. Focused review of 38 flagged DOM-05/06 proposals and new rule-definition candidates recorded in existing matrices. DOM-07 compact mapping covers FCT-456 through FCT-577 in 30 groups. All mappings remain provisional; secondary links and historical equivalence remain open. Next domain: DOM-10.

- DOM-08 and DOM-09 provisional group-level consolidation covers FCT-578 through FCT-842 without gaps or duplicates. See [DOM-08](audits/01-10-04/dom-08-traceability-consolidation.md) and [DOM-09](audits/01-10-04/dom-09-traceability-consolidation.md). Multiple needs in a row apply collectively, not to every feature. Individual applicability, secondary links and historical equivalence remain open. Next action at that checkpoint: consolidate DOM-10.

- DOM-10 provisional group-level consolidation covers FCT-843 through FCT-1003 in 36 rows, with exact identifier coverage checked. See [DOM-10](audits/01-10-04/dom-10-traceability-consolidation.md). Individual secondary links and historical equivalence remain open. Next action: consolidate DOM-11 — Traceability and Restoration.

- DOM-11 provisional group-level consolidation covers FCT-1004 through FCT-1166 in 43 rows; exact feature coverage and need identifiers checked. See [DOM-11](audits/01-10-04/dom-11-traceability-consolidation.md). Logical restoration and independent backup remain distinct. Secondary links and historical equivalence remain open. Next action: consolidate DOM-12 — Statistics and Reporting.

- DOM-12 provisional group-level consolidation covers FCT-1167 through FCT-1338 in 34 rows; exact feature coverage and need identifiers checked. See [DOM-12](audits/01-10-04/dom-12-traceability-consolidation.md). DOM-03/DOM-12 shared analysis responsibilities remain open for final catalog audit. Next action: consolidate DOM-13.

- DOM-13 provisional group-level consolidation covers FCT-1339 through FCT-1539 in 40 rows; exact feature coverage and need identifiers checked. See [DOM-13](audits/01-10-04/dom-13-traceability-consolidation.md). Search and execution remain distinct; secondary links and historical equivalence remain open. Next action: consolidate DOM-14.

- DOM-14 provisional group-level consolidation covers FCT-1540 through FCT-1755 in 38 rows; exact coverage and need identifiers checked. See [DOM-14](audits/01-10-04/dom-14-traceability-consolidation.md). Configuration preferences do not grant authorization; secondary links and historical equivalence remain open. Next action: consolidate DOM-15.

- DOM-15 and DOM-16 family-level review covers FCT-1756 through FCT-2264 in 33 rows, retaining source candidate associations and qualifying collective contributions. Structural checks passed. All 16 domains have now been traversed; individual semantic validation and historical equivalence remain open. Next action: cross-domain consistency review and reconciliation of provisional traceability methods, before final audit.
