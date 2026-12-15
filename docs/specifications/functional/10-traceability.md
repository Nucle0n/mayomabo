# MAYOMABO - Traceability

## 1. Purpose

Traceability connects user problems, needs, requirements, features, business rules and verification evidence. Relationships are many-to-many; each feature has one primary functional domain. Conceptual coverage is not evidence of implementation or successful testing.

## 2. Reference relationships

| Source | Target | Meaning |
| --- | --- | --- |
| PRB | BSN | Need addresses a problem |
| BSN | REQ-F / REQ-NF | Requirement contributes to a need |
| REQ-F | FCT | Feature contributes to required behavior |
| FCT | DOM | Primary functional responsibility |
| RMB | FCT / REQ | Applicable normative obligation |
| CTR / DEP / RSK | REQ / FCT | Constraint, dependency or risk affecting scope |
| REQ / RMB | TST | Verification of an obligation |

## 3. Established problem and need relationships

The following individual problem mappings reproduce phase 01.03. Business rule family mappings reproduce the conceptual audit in phase 01.06; they are not individual rule mappings.

| Need | Problems | Principal business rule families |
| --- | --- | --- |
| BSN-001 | PRB-001, PRB-004 | RMB-F04, RMB-F10, RMB-F12 |
| BSN-002 | PRB-002, PRB-003 | RMB-F05, RMB-F06, RMB-F12 |
| BSN-003 | PRB-001, PRB-003, PRB-004 | RMB-F01, RMB-F09, RMB-F10 |
| BSN-004 | PRB-002, PRB-014 | RMB-F05, RMB-F06, RMB-F10 |
| BSN-005 | PRB-005, PRB-006, PRB-009 | RMB-F04, RMB-F05, RMB-F13 |
| BSN-006 | PRB-006, PRB-007, PRB-037 | RMB-F04, RMB-F10, RMB-F12 |
| BSN-007 | PRB-008, PRB-018 | RMB-F05, RMB-F06, RMB-F07 |
| BSN-008 | PRB-008, PRB-009, PRB-013 | RMB-F04, RMB-F05 |
| BSN-009 | PRB-010, PRB-023, PRB-027 | RMB-F01, RMB-F04, RMB-F09, RMB-F11, RMB-F14 |
| BSN-010 | PRB-008, PRB-029 | RMB-F05, RMB-F06, RMB-F12 |
| BSN-011 | PRB-006, PRB-007 | RMB-F04, RMB-F10 |
| BSN-012 | PRB-011, PRB-013 | RMB-F04, RMB-F05, RMB-F12 |
| BSN-013 | PRB-012 | RMB-F03, RMB-F05, RMB-F07 |
| BSN-014 | PRB-013 | RMB-F04, RMB-F05 |
| BSN-015 | PRB-002, PRB-014 | RMB-F05, RMB-F06, RMB-F10 |
| BSN-016 | PRB-015, PRB-016 | RMB-F06, RMB-F10, RMB-F12 |
| BSN-017 | PRB-016, PRB-017 | RMB-F06, RMB-F10 |
| BSN-018 | PRB-018 | RMB-F05, RMB-F06, RMB-F07 |
| BSN-019 | PRB-017, PRB-032 | RMB-F06, RMB-F13 |
| BSN-020 | PRB-019 | RMB-F10 |
| BSN-021 | PRB-015, PRB-019, PRB-033 | RMB-F10, RMB-F13 |
| BSN-022 | PRB-020, PRB-022 | RMB-F02, RMB-F03, RMB-F07 |
| BSN-023 | PRB-021 | RMB-F02, RMB-F13 |
| BSN-024 | PRB-020, PRB-021, PRB-024 | RMB-F02, RMB-F03, RMB-F07 |
| BSN-025 | PRB-022 | RMB-F02, RMB-F03, RMB-F07, RMB-F14 |
| BSN-026 | PRB-023 | RMB-F01, RMB-F09, RMB-F11 |
| BSN-027 | PRB-024 | RMB-F02, RMB-F03, RMB-F11, RMB-F12 |
| BSN-028 | PRB-025 | RMB-F08, RMB-F09 |
| BSN-029 | PRB-026 | RMB-F02, RMB-F08, RMB-F09 |
| BSN-030 | PRB-026, PRB-033 | RMB-F01, RMB-F02, RMB-F06, RMB-F10 |
| BSN-031 | PRB-026 | RMB-F02, RMB-F09, RMB-F10 |
| BSN-032 | PRB-023, PRB-027 | RMB-F08, RMB-F09, RMB-F11 |
| BSN-033 | PRB-024, PRB-028 | RMB-F11 |
| BSN-034 | PRB-028, PRB-029 | RMB-F09, RMB-F11, RMB-F12 |
| BSN-035 | PRB-029 | RMB-F05, RMB-F06, RMB-F07, RMB-F12 |
| BSN-036 | PRB-009, PRB-030 | RMB-F04, RMB-F13 |
| BSN-037 | PRB-009, PRB-030, PRB-031 | RMB-F04, RMB-F13, RMB-F14 |
| BSN-038 | PRB-031 | RMB-F12, RMB-F13 |
| BSN-039 | PRB-032 | RMB-F06, RMB-F13 |
| BSN-040 | PRB-033 | RMB-F02, RMB-F06, RMB-F10 |
| BSN-041 | PRB-034 | RMB-F05, RMB-F07, RMB-F12 |
| BSN-042 | PRB-031, PRB-034 | RMB-F12, RMB-F13 |
| BSN-043 | PRB-031 | RMB-F13 |
| BSN-044 | PRB-035 | RMB-F12, RMB-F13 |
| BSN-045 | PRB-035, PRB-036 | RMB-F04, RMB-F12 |
| BSN-046 | PRB-036 | RMB-F10, RMB-F12 |
| BSN-047 | PRB-037 | RMB-F04, RMB-F10, RMB-F12 |
| BSN-048 | PRB-038 | RMB-F08, RMB-F11, RMB-F12 |
| BSN-049 | PRB-038 | RMB-F10, RMB-F12 |
| BSN-050 | PRB-039 | RMB-F10, RMB-F11, RMB-F12 |
| BSN-051 | PRB-040, PRB-042 | RMB-F14 |
| BSN-052 | PRB-041 | RMB-F02, RMB-F13, RMB-F14 |
| BSN-053 | PRB-040, PRB-041 | RMB-F04, RMB-F14 |
| BSN-054 | PRB-042, PRB-043 | RMB-F11, RMB-F13, RMB-F14 |
| BSN-055 | PRB-042, PRB-043 | RMB-F13, RMB-F14 |

## 4. Functional coverage

The functional catalog records grouped BSN relationships and primary domain responsibilities. Consult [Functional Requirements](05-functional-requirements.md), sections 4–7, for those mappings. All 55 needs have conceptual domain and normative family coverage; individual feature and rule coverage remains unverified.

Coverage qualifications: COV-E01 direct, COV-E02 transversal, COV-E03 partial, COV-E04 absent. The original normative audit contains conflicting direct/transversal totals (48/7 and 47/8); retain the overall 55/55 conceptual result and reconcile individual qualifications during audit rather than assigning unsupported states.

## 5. Individual traceability records

Proposed compact record fields: source ID, target ID, relationship, applicability conditions, source evidence, validation status and revision. Record one relationship per entry; retain historical identifiers and distinguish pending, confirmed and superseded links. No database or storage format is prescribed.

## 6. Release and verification coverage

MoSCoW priorities are relative to a release. Applicable protections must accompany implemented capabilities. Record individual release assignments separately from permanent identifiers. A test link is not a passed test; record execution environment, result and evidence when tests exist.

## 7. Outstanding work

| Relationship or check | Status |
| --- | --- |
| PRB to BSN | Individual mapping documented |
| BSN to RMB family | Conceptual mapping documented |
| BSN to FCT | Grouped mappings; individual validation pending |
| FCT to DOM | Catalog structure documented; exhaustive audit pending |
| BSN to REQ-F | Individual functional requirement register pending |
| BSN to REQ-NF | Individual mapping pending |
| FCT to RMB | Individual mapping pending |
| REQ / RMB to TST | Test register and mappings pending |
| Individual release priorities | Pending |

Audit orphan identifiers, missing or unsupported links, duplicates, applicability, scope and release consistency. Do not infer a relationship solely from matching terminology. No implementation or test completion is claimed.

## 8. Individual extraction baseline

The [traceability audit](../../audits/01-10-04/traceability-audit.json) records 94 documented problem-to-need relationships, 145 conceptual need-to-rule-family relationships, 2,264 feature-to-domain memberships and 635 rule-to-family memberships. It also expands 181 feature group rows into 13,140 candidate feature-to-need relationships and 78 rule group rows into 4,216 candidate rule-to-need relationships.

The `pending_group_expansion` status means that the source group association exists but individual applicability is not established. The `documented` status identifies a relationship explicitly recorded or structurally established in the current documents, not historical semantic validation. Evidence paths and line numbers refer to the audited snapshot.

All 55 needs appear among feature candidates; 51 appear among individual rule candidates. Missing rule candidates do not establish missing normative coverage. Family-level coverage remains distinct. No individual feature-to-rule, requirement or test links are inferred by this extraction.

Run `python3 scripts/audit/audit_traceability.py` from the repository root to regenerate the tracked summary. Use `python3 scripts/audit/audit_traceability.py --format full` to regenerate the complete evidence report under `tmp/audits/traceability-audit-full.json` (ignored by Git). Use `--output` to select another destination. The historical full report remains available in commit `604cfa2`; line references reflect the source snapshot used for each run. Review candidates against feature descriptions, need definitions, rule obligations and applicability conditions. Keep reviewed decisions separate from generated evidence so regeneration cannot erase them.

## 9. Feature-centered consolidation

Use the feature as the review unit. Record concise, meaningful primary contributions and add secondary links only when independently justified. A primary need proposal is not an exclusive mapping or a coverage confirmation. Preserve the extraction baseline and previous screening as audit evidence; unselected candidates remain open, not rejected. Flag ambiguous contributions and candidates outside the group baseline. Automated checks verify identifiers, uniqueness and feature completeness, not semantic validity.

The first compact working matrices cover [DOM-05](../../audits/01-10-04/dom-05-traceability-consolidation.md) and [DOM-06](../../audits/01-10-04/dom-06-traceability-consolidation.md). These are provisional primary selections; review flags, secondary contributions, and historical equivalence remain open.

Compact ranges may represent features sharing a justified contribution. Distinguish direct from enabling contributions; mixed ranges must disclose that distinction. Do not force a primary need when evidence is insufficient. See [DOM-07](../../audits/01-10-04/dom-07-traceability-consolidation.md).

The DOM-01 through DOM-04 feature-centered projections preserve the supported and enabling qualifications of the earlier individual reviews without forcing primary needs or changing candidate status: [DOM-01](../../audits/01-10-04/dom-01-traceability-consolidation.md), [DOM-02](../../audits/01-10-04/dom-02-traceability-consolidation.md), [DOM-03](../../audits/01-10-04/dom-03-traceability-consolidation.md), [DOM-04](../../audits/01-10-04/dom-04-traceability-consolidation.md). These projections are not new semantic validations. Collective mappings in later domains remain distinct from individual proposals.

## 10. Normative family applicability

The business-rule register's primary-domain lists are family-level associations, not exhaustive individual applicability mappings or exclusive ownership assignments. Mandatory obligations apply whenever their conditions hold, irrespective of domain membership. Do not infer a feature-to-rule relationship solely from family membership or matching terminology.

The family-level review identified an omitted DOM-14 association in RMB-F13. RMB-536 through RMB-585 cover configuration and customization; the correction retains DOM-01 and DOM-16. In particular, RMB-539, RMB-543, RMB-552, RMB-557 and RMB-582 distinguish configuration from authorization and mandatory protections. RMB-585 conditions configuration transfer on security and compatibility checks.

The following reference domains are proposed review anchors, not exclusive owners. All other existing associations are retained pending individual applicability review.

| Rule family | Family name | Reference domain |
| --- | --- | --- |
| RMB-F01 | Integrity and Preservation | DOM-15 |
| RMB-F02 | Access and Authorization | DOM-10 |
| RMB-F03 | Confidentiality | DOM-15 |
| RMB-F04 | Organization | DOM-04 |
| RMB-F05 | Classification | DOM-06 |
| RMB-F06 | Rules and Automation | DOM-05 |
| RMB-F07 | Artificial Intelligence | DOM-06 |
| RMB-F08 | Simulation and Validation | DOM-07 |
| RMB-F09 | Operation Execution | DOM-08 |
| RMB-F10 | Autonomy and Maintenance | DOM-09 |
| RMB-F11 | Traceability and Restoration | DOM-11 |
| RMB-F12 | Quality and Transparency | DOM-12 |
| RMB-F13 | Configuration and Customization | DOM-14 |
| RMB-F14 | Portability and Interoperability | DOM-16 |

This check establishes the presence of a proposed reference domain for every family. It does not establish completeness of secondary associations or individual feature-to-rule applicability. Historical equivalence remains open.
