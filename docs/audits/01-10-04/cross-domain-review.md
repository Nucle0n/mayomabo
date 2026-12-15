# Cross-domain overlap and responsibility review

Baseline: 604cfa2. Sources: [functional catalog](../../specifications/functional/05-functional-requirements.md) and [business rules](../../specifications/functional/06-business-rules.md).

## Exact-title screening

All 2,264 feature rows were screened by case-insensitive exact title and description. The following dispositions are provisional; no identifiers or normative requirements are changed.

| Features | Title | Proposed distinction |
| --- | --- | --- |
| FCT-012 (dom-01), FCT-894 (dom-10) | Authorization Modification | Provider versus internal authorization. |
| FCT-014 (dom-01), FCT-394 (dom-06) | Authorization Verification | Connection permissions versus processing prerequisites. |
| FCT-021 (dom-01), FCT-428 (dom-06) | Capability Identification | Provider operations versus analysis types. |
| FCT-047 (dom-02), FCT-437 (dom-06), FCT-560 (dom-07) | Progress Monitoring | Different operation scopes; shared presentation possible. |
| FCT-048 (dom-02), FCT-438 (dom-06), FCT-561 (dom-07) | Remaining Time Estimation | Different operation scopes; shared estimation possible. |
| FCT-052 (dom-02), FCT-443 (dom-06), FCT-565 (dom-07) | Error Management | Collection, analysis and simulation errors. |
| FCT-074 (dom-03), FCT-351 (dom-06), FCT-466 (dom-07) | Prerequisite Verification | Different prerequisite sets. |
| FCT-082 (dom-03), FCT-750 (dom-09) | Overloaded Category Detection | Point-in-time audit versus ongoing maintenance. |
| FCT-094 (dom-03), FCT-369 (dom-06) | Conversation Analysis | Quantitative audit versus classification context. |
| FCT-146 (dom-04), FCT-460 (dom-07), FCT-581 (dom-08) | Target Architecture Selection | Design selection, simulation reference and execution reference. |
| FCT-164 (dom-04), FCT-378 (dom-06) | Multidimensional Classification | Architecture capability versus classification decision. |
| FCT-182 (dom-04), FCT-293 (dom-05) | Conflict Detection | Constraint conflicts versus rule conflicts. |
| FCT-183 (dom-04), FCT-294 (dom-05) | Redundancy Detection | Category overlap versus equivalent rules. |
| FCT-192 (dom-04), FCT-304 (dom-05) | Compatibility Verification | Architecture versus rule compatibility. |
| FCT-205 (dom-04), FCT-330 (dom-05) | Modification History | Architecture versus rule history. |
| FCT-206 (dom-04), FCT-331 (dom-05) | Version Comparison | Architecture versus rule versions. |
| FCT-208 (dom-04), FCT-333 (dom-05) | Version Restoration | Logical architecture versus rule restoration. |
| FCT-218 (dom-04), FCT-338 (dom-05) | Cross-Account Reuse | Architecture versus rule reuse. |
| FCT-224 (dom-05), FCT-403 (dom-06) | Rule Identification | Rule definition versus decision provenance. |
| FCT-263 (dom-05), FCT-611 (dom-08) | Message Relocation | Rule action versus authorized execution; clarify wording of FCT-263. |
| FCT-264 (dom-05), FCT-609 (dom-08) | Message Archiving | Action definition versus execution. |
| FCT-265 (dom-05), FCT-610 (dom-08) | Inbox Restoration | Action definition versus execution. |
| FCT-267 (dom-05), FCT-614 (dom-08) | Move to Trash | Action definition versus specifically authorized execution. |
| FCT-311 (dom-05), FCT-639 (dom-08) | Expected Result Comparison | Rule testing versus observed execution. |
| FCT-344 (dom-06), FCT-461 (dom-07) | Rule Selection | Available rule sets versus simulation version selection. |
| FCT-348 (dom-06), FCT-464 (dom-07) | Exclusion Configuration | Processing versus simulation exclusions. |
| FCT-439 (dom-06), FCT-498 (dom-07) | Cost Estimation | Processing estimate versus scenario estimate. |
| FCT-482 (dom-07), FCT-735 (dom-09) | Affected Element Identification | Planned effects versus maintenance targets. |
| FCT-510 (dom-07), FCT-1073 (dom-11) | Restoration Limitation Presentation | Simulation disclosure versus restoration disclosure. |
| FCT-524 (dom-07), FCT-1052 (dom-11) | Reference State Identification | Planning reference versus preserved-state reference. |
| FCT-657 (dom-08), FCT-951 (dom-10) | In-Flight Operation Reconciliation | Execution reconciliation versus supervisory coordination. |
| FCT-660 (dom-08), FCT-1082 (dom-11) | Unrelated Modification Preservation | Migration versus restoration preservation. |
| FCT-664 (dom-08), FCT-1107 (dom-11) | Message Unavailability Detection | Migration availability versus restoration availability. |
| FCT-697 (dom-08), FCT-904 (dom-10) | Restoration Possibility Presentation | Execution disclosure versus authorization disclosure. |
| FCT-705 (dom-09), FCT-1571 (dom-14) | Account-Specific Configuration | Maintenance policy versus general account preferences. |
| FCT-788 (dom-09), FCT-1670 (dom-14) | Notification Frequency Configuration | Maintenance preference versus general configuration; clarify ownership. |
| FCT-789 (dom-09), FCT-1672 (dom-14) | Notification Channel Configuration | Near-equivalent channel selection; clarify ownership. |
| FCT-826 (dom-09), FCT-948 (dom-10) | Suspension Cause Identification | Maintenance suspension versus supervisory diagnosis. |
| FCT-832 (dom-09), FCT-1678 (dom-14) | Report Frequency Configuration | Maintenance report schedule versus general defaults. |
| FCT-833 (dom-09), FCT-1304 (dom-12), FCT-1679 (dom-14) | Report Content Configuration | Maintenance report scope versus report composition versus defaults. |
| FCT-1152 (dom-11), FCT-1955 (dom-15) | Retention Policy Enforcement | Retention enforcement in traceability versus security; mandatory restrictions must prevail. |

## Identical descriptions

- FCT-207, FCT-332: Associate descriptions and justifications with changes. Preserve distinct object or operation scope; clarify shared responsibility.
- FCT-464, FCT-708: Exclude specified elements or operations. Preserve distinct object or operation scope; clarify shared responsibility.
- FCT-1016, FCT-1703: Record significant configuration modifications. Preserve distinct object or operation scope; clarify shared responsibility.

## Targeted semantic review

- FCT-088 / FCT-1167: evaluate distribution versus count messages.
- FCT-085 / FCT-1201: audit multiple associations versus measure overlap.
- FCT-086 / FCT-1174 / FCT-1205: diagnosis criteria versus measurement and dimensional analysis.
- FCT-092 / FCT-1209 and FCT-093 / FCT-1210: diagnostic interpretation versus sender and domain volumes.
- FCT-094 / FCT-1168 and FCT-095 / FCT-1170: audit interpretation versus measurement.
- FCT-129 / FCT-1294: audit conclusions versus report generation.

## Responsibility and contradiction safeguards

- Rule definition does not grant execution authorization (FCT-264/609, FCT-267/614).
- Configuration cannot neutralize mandatory restrictions (RMB-549, RMB-552, RMB-573).
- Classification contradictions must be resolved under applicable policies or processing must abstain (RMB-170 through RMB-172); conflicting rule actions must be detected (RMB-205).
- Expected versus observed state and proposed inverse changes require separate contradiction checks (RMB-364, RMB-472).
- These operational safeguards are not evidence that the specifications themselves are contradiction-free.

## Remaining work

Exact matching does not detect paraphrases. The targeted semantic review is not exhaustive; no confirmed duplicate removal or contradiction-free certification is proposed. Review additional cross-domain semantics and feature-to-rule applicability before final consolidation. Shared responsibility proposals do not prescribe implementation architecture.

## Documentary closure and residual reservations

Closure review baseline: `3771013`. The project owner accepted continuation despite unavailable historical sources. This is not acceptance of reconstructed historical facts or unconditional semantic validation.

Targeted review of the business-rule register confirms the separation of provider and internal permissions (RMB-034), authorization reassessment on import or restoration (RMB-063), architecture validation and deployment (RMB-108), logical and remote restoration (RMB-131), classification validation and application (RMB-175), simulation and remote changes (RMB-216, RMB-286), prior simulation for automatic rules (RMB-217), rule restoration and undoing effects (RMB-227), AI recommendations and authorization (RMB-251), and mandatory restrictions and configuration (RMB-552). These obligations are compatible within this limited review. FCT-012 and FCT-845 distinguish provider and internal authorization scopes; FCT-208 concerns logical architecture restoration; FCT-564 explicitly prohibits remote modification on simulation cancellation; FCT-2176 requires authorization reassessment in the target installation. These are targeted observations, not exhaustive applicability mappings.

| Reservation | Disposition |
| --- | --- |
| Ten current strategic objectives versus eleven reported historically | Retain unresolved; revisit when original evidence becomes available. |
| Conceptual coverage split of 48/7 versus 47/8 | Retain both reported distributions; do not select either without individual evidence. |
| Historical equivalence of both feature populations and translated business rules | Retain unresolved; compare against original sources if recovered. |
| Semantic overlap and contradiction screening | Partial; carry residual review into detailed functional design. |
| Individual feature-to-rule and secondary need applicability | Refine during detailed design; mandatory protections remain binding. |
| Individual functional requirements, prioritization and test traceability | Establish at the appropriate requirements/design milestone; confirm placement during 01.11. |
| Provisional quantitative thresholds | Refine during design without weakening mandatory protections. |
| Regulatory and provider constraints | Reassess before public distribution. |

Step 01.10.04 documentary consolidation is complete within this qualified scope, pending integration of this closure record. Phase 01 final validation remains the responsibility of step 01.11. No feature identifiers or normative obligations are changed by this closure.
