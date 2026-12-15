# MAYOMABO - Project State

Last updated: 2026-12-15

## Repository baseline

- Organization: Nucleon System Software Labs.
- Branch: `main`.
- GitHub: https://github.com/Nucle0n/mayomabo
- GitLab: https://gitlab.com/nss-labs/mayomabo
- Last confirmed baseline commit: `3771013` (`docs: consolidate cross-domain consistency and streamline traceability audits`).
- GitHub confirmed at `3771013`; last observed GitLab main reference was `604cfa2`. Mirror synchronization and pipelines remain unverified.
- Reference archive: `mayomabo-3771013.zip`; ZIP integrity checked.

## Progress and resumption point

- Phase 00: completed and validated.
- Phase 01: in progress; steps 01.01–01.09 validated; 01.10.01–01.10.03 completed.
- Step 01.10.04: documentary consolidation completed with explicit reservations; closure delivery pending integration.
- Initial structural audit and domain catalog split completed and pushed to GitHub (`8456d9d`). Project state tracking established and all 16 domain file endings normalized (`82b9aff`); staged whitespace check passed.
- Identifier and cross-reference consolidation integrated in `5ad8e3a`; all-domain traceability integrated in `604cfa2`; transversal A–G consolidation integrated in `3771013`.
- Next action: integrate the closure delivery, rerun audits, inspect staged changes, commit and confirm remote synchronization. Then perform 01.11 final audit and validation of phase 01. Update README and CHANGELOG at the appropriate milestone.
- Historical source unavailability is accepted as non-blocking by the project owner; unresolved equivalence and coverage discrepancies must remain visible. See [closure reservations](audits/01-10-04/cross-domain-review.md).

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

- Extraction integrated in `604cfa2`: 20,494 records, no extraction issues reported. See [Traceability](specifications/functional/10-traceability.md).
- DOM-01 through DOM-04: 219 features, 1,408 reviewed candidates (115 supported, 481 enabling, 812 not established). Feature-centered projections preserve positive qualifications and link to original rationales; no new semantic validation.
- DOM-05 and DOM-06: preliminary screening retained (195 supported, 212 enabling, 1,242 deferred); 236 provisional primary selections in compact matrices. Focused review of 38 flagged proposals and new rule-definition candidates recorded in those matrices.
- DOM-07 through DOM-16: provisional collective mappings cover FCT-456 through FCT-2264. Group associations do not establish individual applicability. All 2,264 features have been traversed.
- All review and consolidation files remain under `docs/audits/01-10-04/`. Preserve original evidence; secondary links, missing candidates and historical equivalence remain open.
- Cross-domain review must distinguish audit from reporting (DOM-03/DOM-12), architecture design from deployment, architecture restoration from mailbox restoration, logical restoration from independent backup, search from execution, and configuration from authorization.
- Earlier delivery: [cross-domain review](audits/01-10-04/cross-domain-review.md), included in the reconstructed snapshot. Exact-match screening completed; semantic review and contradiction checks remain partial. Targeted semantic review and report rationalization completed within the documented scope. Do not treat structural checks as semantic validation.

## Normative applicability checkpoint

- Corrected the missing DOM-14 association in RMB-F13; all 635 obligation rows preserved. See [Business Rules](specifications/functional/06-business-rules.md) and [Traceability](specifications/functional/10-traceability.md).
- Checked proposed reference-domain presence for all 14 families. Secondary association completeness and individual applicability remain open. No exclusive ownership or new normative obligations established.
- Included in the reconstructed snapshot. Targeted secondary and individual applicability review remains partial; carry unresolved findings into final consolidation.

## Generated report rationalization

- The traceability audit now defaults to a tracked summary; `--format full` generates complete evidence in the ignored `tmp/audits/` directory. The full historical report remains in commit `604cfa2`. Manual review files are unchanged.
- Both formats were checked against the previous generator on the updated snapshot; extraction records and summary are unchanged. Included in the reconstructed snapshot; semantic completeness remains open.

## Final structural checkpoint (G)

- Restored canonical family names as the second column of the normative reference table to eliminate 14 false nomenclature alerts without weakening the audit.
- All 3,255 primary identifiers present; 509 recognized ranges checked; no nomenclature or broken-file-link candidates. REQ-F001 remains a known example.
- All 16 primary consolidation matrices cover 2,264 features; the 38 focused review rows in DOM-05/06 are supplementary, not duplicate definitions. Need identifiers in matrix rows are in range.
- Traceability extraction remains at 20,494 records with no reported issues.
- Structural checks complete; C, D and E remain semantically partial. G integrated in `3771013`. Documentary closure is qualified by the reservations recorded in the cross-domain review; no validation of historical equivalence is claimed.
