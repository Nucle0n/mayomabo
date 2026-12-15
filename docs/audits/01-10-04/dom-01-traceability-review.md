# DOM-01 - Individual Feature-to-Need Review

Scope: all extracted DOM-01 feature-to-need candidates. Evidence: [domain definitions](../../specifications/functional/05-functional-domains/dom-01-account-and-connection-management.md), [need definitions](../../specifications/functional/03-problems-and-needs.md), and [extraction baseline](traceability-audit.json).

Review proposals based on current specifications, not historical validation. Supported means an explicit contribution (not full satisfaction); enabling means an indirect or partial contribution; not established means insufficient evidence, not a rejected historical association. No new links are asserted.

| Feature | Need | Proposed qualification | Rationale |
| --- | --- | --- | --- |
| FCT-001 | BSN-001 | enabling | Connection enables subsequent mailbox management. |
| FCT-001 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-002 | BSN-001 | enabling | Account identification establishes the mailbox context. |
| FCT-002 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-003 | BSN-001 | enabling | Account overview helps select the mailbox to manage. |
| FCT-003 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-004 | BSN-039 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-004 | BSN-052 | supported | Explicitly connects multiple distinct accounts. |
| FCT-005 | BSN-039 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-005 | BSN-052 | supported | Selects the account to work on in a multi-account context. |
| FCT-006 | BSN-039 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-006 | BSN-052 | enabling | Account identifiers help distinguish managed accounts. |
| FCT-007 | BSN-023 | supported | Disconnection terminates application access. |
| FCT-007 | BSN-026 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-007 | BSN-030 | enabling | Disconnection prevents new operations requiring account access. |
| FCT-008 | BSN-023 | enabling | Removal ends account registration; revocation is a distinct operation. |
| FCT-008 | BSN-026 | supported | Removal must not modify the remote mailbox under section 4.1.7. |
| FCT-008 | BSN-030 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-009 | BSN-022 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-009 | BSN-023 | enabling | Permission disclosure informs authorization control. |
| FCT-009 | BSN-024 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-009 | BSN-025 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-009 | BSN-027 | enabling | Permission purpose disclosure explains intended access. |
| FCT-009 | BSN-030 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-010 | BSN-022 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-010 | BSN-023 | enabling | Granted permission visibility supports authorization control. |
| FCT-010 | BSN-024 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-010 | BSN-025 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-010 | BSN-027 | enabling | Shows granted access, not actual processing destinations. |
| FCT-010 | BSN-030 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-011 | BSN-022 | enabling | Progressive access limits unnecessary permissions. |
| FCT-011 | BSN-023 | supported | Additional permissions are requested only when needed. |
| FCT-011 | BSN-024 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-011 | BSN-025 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-011 | BSN-027 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-011 | BSN-030 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-012 | BSN-022 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-012 | BSN-023 | supported | Explicitly enables changes to authorizations. |
| FCT-012 | BSN-024 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-012 | BSN-025 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-012 | BSN-027 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-012 | BSN-030 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-013 | BSN-022 | enabling | Revocation can prevent further authorized access. |
| FCT-013 | BSN-023 | supported | Explicitly enables or facilitates revocation. |
| FCT-013 | BSN-024 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-013 | BSN-025 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-013 | BSN-027 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-013 | BSN-030 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-014 | BSN-022 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-014 | BSN-023 | enabling | Checks available permissions against intended operations. |
| FCT-014 | BSN-024 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-014 | BSN-025 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-014 | BSN-027 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-014 | BSN-030 | enabling | Permission checks support enforcement; internal policy remains distinct. |
| FCT-015 | BSN-020 | enabling | Accessibility checks support ongoing maintenance. |
| FCT-015 | BSN-021 | enabling | Account accessibility is a prerequisite for assistance. |
| FCT-015 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-015 | BSN-042 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-016 | BSN-020 | enabling | Connection status helps identify maintenance interruptions. |
| FCT-016 | BSN-021 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-016 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-016 | BSN-042 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-017 | BSN-020 | enabling | Restores access needed for ongoing maintenance. |
| FCT-017 | BSN-021 | enabling | Restores access needed for assistance. |
| FCT-017 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-017 | BSN-042 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-018 | BSN-020 | enabling | Connection issue resolution supports maintenance. |
| FCT-018 | BSN-021 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-018 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-018 | BSN-042 | enabling | Guides issue resolution, but adaptation to experience is not specified. |
| FCT-019 | BSN-027 | enabling | Authorization history provides partial transparency. |
| FCT-019 | BSN-033 | supported | Provides history of connection and authorization events; scope is limited. |
| FCT-020 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-020 | BSN-041 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-020 | BSN-051 | supported | Explicitly selects a supported provider. |
| FCT-020 | BSN-055 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-021 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-021 | BSN-041 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-021 | BSN-051 | enabling | Provider capability discovery supports interoperability. |
| FCT-021 | BSN-055 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-022 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-022 | BSN-041 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-022 | BSN-051 | supported | Adapts features to provider capabilities. |
| FCT-022 | BSN-055 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-023 | BSN-038 | not_established | The feature description and domain principles do not establish this specific need contribution. |
| FCT-023 | BSN-041 | enabling | Explains provider restrictions that can affect application decisions. |
| FCT-023 | BSN-051 | enabling | Discloses provider-specific restrictions. |
| FCT-023 | BSN-055 | not_established | The feature description and domain principles do not establish this specific need contribution. |

## Follow-up

Review omitted candidate relationships separately: the grouped mapping is not an exhaustive individual mapping. In particular, account identification, access controls, and provider limitations may relate to needs outside the original groups. No new requirements or historical equivalence are established.
