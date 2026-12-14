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
