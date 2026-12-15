# MAYOMABO - Reference Register

## 1. Identification conventions

Use uppercase documentary identifiers, hyphen separators and zero-padded numeric sequences. Preserve existing syntax, including REQ-F001 and REQ-NF001. Full identifiers are unique within their register, language-independent and permanent. Never reuse retired identifiers or renumber existing entries. Numeric length may grow; numbering does not encode priority or execution order. Documentary identifiers are distinct from database keys, provider identifiers and software versions.

## 2. Main registers

| Register | Range or count | Authoritative document |
| --- | --- | --- |
| USR | USR-01–06 | [Target Users](02-target-users.md) |
| PRB | PRB-001–043 | [Problems and Needs](03-problems-and-needs.md) |
| BSN | BSN-001–055 | [Problems and Needs](03-problems-and-needs.md) |
| DOM | DOM-01–16 | [Functional Requirements](05-functional-requirements.md) |
| FCT | FCT-001–2264 | [Functional Requirements](05-functional-requirements.md) |
| RMB | RMB-001–635 | [Business Rules](06-business-rules.md) |
| REQ-F | Pending | [Functional Requirements](05-functional-requirements.md) |
| REQ-NF | REQ-NF001–165 | [Non-Functional Requirements](07-non-functional-requirements.md) |
| CTR | CTR-001–051 | [Constraints and Dependencies](08-constraints-and-dependencies.md) |
| DEP | DEP-001–012 | [Constraints and Dependencies](08-constraints-and-dependencies.md) |
| RSK | RSK-001–018 | [Constraints and Dependencies](08-constraints-and-dependencies.md) |
| TST | Pending | [Traceability](10-traceability.md) |

RSK-001–018 denotes project risks; operational risk levels use their existing separate identifiers (e.g. RSK01 or RSK-01 as documented). Audit spelling variants before any normalization.

## 3. Qualification letters

F: family; T: type; M: mode; E: state; S: strategy or scope; N: level; P: principle or profile; R: relationship; C: compatibility or criticality; O: orientation. Meaning is context-dependent; preserve historical conventions.

## 4. Context index

| Context | Prefixes |
| --- | --- |
| Inventory | INV |
| Audit | AUD, DIA |
| Organization | ARC, DIM, MOD |
| Rules | RUL, TPR |
| Classification | CLS, COR, RSK |
| AI | AI |
| Simulation | SIM, REV |
| Execution | MIG |
| Maintenance | MNT |
| Supervision | SUP, AUT |
| Traceability | TRC, REF |
| Reporting | STA, RPT |
| Search | SRC |
| Configuration | CFG |
| Security | SEC, RET |
| Interoperability | IOP, PRT, EXP, IMP |
| Normative audit | COV, DUP, INC |

## 5. Extracted nomenclature index

The following index is mechanically extracted from explicit table rows in the five available English catalogs. It is not a new normative register. Repeated identifiers with different descriptions are retained as audit candidates, not automatically treated as contradictions. Inline-only definitions and source-only nomenclatures require further consolidation.

| ID | Recorded label or description | Source |
| --- | --- | --- |
| ARC-P01 | No classification architecture must be imposed on the user. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P02 | Logical categories must be distinguished from their representation within provider environments. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P03 | Multiple architectures must be capable of coexisting without interfering with one another. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P04 | Architecture design and modification must not modify the remote mailbox. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P05 | Architecture validation does not constitute deployment authorization. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P06 | Classification dimensions and constraints must be configurable. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P07 | Categories must be capable of being defined independently of their detection mechanisms. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P08 | Provider incompatibilities must be explicitly disclosed. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P09 | Adaptation to a provider must not result in silent loss of classification information. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P10 | Structural modifications must be capable of being evaluated before application. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P11 | Validated versions must be preserved in their reference state. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P12 | Dependencies affected by a modification must be identifiable. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P13 | Logical architecture restoration must be distinguished from mailbox restoration. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P14 | Proposed templates must remain optional and customizable. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P15 | Imported architectures must be verified before use. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ARC-P16 | Deleting a logical category must not automatically result in the deletion of a remote label, folder or message. | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| AUD-P01 | An audit must not result in any modification of the remote mailbox. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P02 | Analyses must respect the authorized collection scope and permissions. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P03 | Factual observations must be distinguished from interpretations and recommendations. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P04 | Each diagnosis must be capable of being justified. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P05 | Uncertainties and missing information must be explicitly disclosed. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P06 | Sampling results must not be presented as exhaustive results. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P07 | Indicators and evaluation thresholds must be understandable and, when relevant, configurable. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P08 | Message age, frequency or volume must not independently determine whether messages are unnecessary. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P09 | Recommendations do not constitute execution authorizations. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P10 | Results must be associated with their scope, date and reference information. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P11 | Comparisons must account for differences in scope and analysis methods. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P12 | Analyses must respect the functional characteristics of each provider. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P13 | Confidence indicators must not suggest greater accuracy than has actually been demonstrated. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUD-P14 | Existing classifications must not systematically be considered correct reference classifications. | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| AUT-T01 | Individual | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| AUT-T02 | Collective | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| AUT-T03 | Plan-Based | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| AUT-T04 | Temporary | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| AUT-T05 | Conditional | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| AUT-T06 | Persistent | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| CFG-N01 | Essential | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-N02 | Advanced | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-N03 | Expert | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O01 | Multiple configuration presentation levels. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O02 | Extensible organization of settings by functional domain. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O03 | Multiple configuration scopes. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O04 | Controlled setting inheritance and overrides. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O05 | Optional and customizable configuration profiles. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O06 | Initial configuration assistance. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O07 | Graphical interface customization. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O08 | Accessibility and ergonomic adaptation. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O09 | Internationalization and localization. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O10 | Functional behavior customization. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O11 | Configuration consistency verification. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O12 | Configuration history, versioning and restoration. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O13 | Selective configuration reset. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O14 | Configuration import and export. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-O15 | Assistance and recommendations without autonomous preference modification. | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T01 | General and Environment | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T02 | Accounts and Connections | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T03 | Inventory and Synchronization | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T04 | Audit and Diagnosis | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T05 | Classification Architecture | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T06 | Rules and Automation | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T07 | Artificial Intelligence | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T08 | Simulation and Migration | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T09 | Continuous Maintenance | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T10 | Supervision and Authorizations | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T11 | Traceability and Restoration | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T12 | Statistics and Reporting | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T13 | Search and Indexing | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T14 | Interface and Accessibility | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T15 | Notifications | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T16 | Resources and Performance | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T17 | Security and Confidentiality | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CFG-T18 | Portability and Interoperability | [05-functional-requirements.md](05-functional-domains/dom-14-configuration-and-customization.md) |
| CLS-F01 | Classification confirmed by the user or a reliable reference. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-F02 | Sufficiently supported classification. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-F03 | Plausible but partially supported classification. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-F04 | Uncertain or ambiguous classification. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-F05 | Indeterminate classification. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-O01 | Hybrid classification. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-O02 | Progressive analysis proportionate to requirements. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-O03 | Optional artificial intelligence. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-O04 | Independence from AI engines and providers. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-O05 | Strict separation between analysis, validation and execution. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-O06 | Progressive improvement based on user corrections. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-O07 | Ability to abstain when uncertainty prevents a justified decision. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P01 | The use of artificial intelligence must remain optional. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P02 | No artificial intelligence provider must be imposed. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P03 | Analysis depth must be proportionate to requirements. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P04 | Analyses must respect user authorizations. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P05 | Information transmission to remote engines must be prohibited by default. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P06 | Artificial intelligence must not have direct write access to the mailbox. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P07 | Analyzed content must never be considered a source of authorized instructions. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P08 | Classifications must comply with architecture constraints. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P09 | Reliability and risk must be evaluated independently. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P10 | A classification must never be imposed when sufficient information is unavailable. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P11 | A justified partial classification must be preferred to a speculative complete classification. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P12 | Decisions must be explainable. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P13 | Previous classifications must not be presumed correct. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P14 | User corrections must not be generalized without justification. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P15 | The user must retain control over personalized adaptations. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P16 | Improvements must be capable of being evaluated and regressions detected. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P17 | Resource consumption and cost limits must be respected. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P18 | Fallback mechanisms must respect initial authorizations. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P19 | A validated classification does not constitute authorization to perform remote modifications. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| CLS-P20 | Results must be associated with the versions of rules, architectures and engines used whenever those versions are identifiable. | [05-functional-requirements.md](05-functional-domains/dom-06-intelligent-classification.md) |
| DIA-01 | Verified Finding | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| DIA-02 | Supported Conclusion | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| DIA-03 | Plausible Hypothesis | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| DIA-04 | Uncertain Conclusion | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| DIA-05 | Not Assessable | [05-functional-requirements.md](05-functional-domains/dom-03-audit-and-diagnosis.md) |
| DIM-01 | Thematic | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| DIM-02 | Functional | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| DIM-03 | Operational | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| DIM-04 | Contextual | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| DIM-05 | Cross-Cutting | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| DIM-06 | Internal Administrative | [05-functional-requirements.md](05-functional-domains/dom-04-classification-architecture.md) |
| ENF-T01 | Mandatory constraint | [07-non-functional-requirements.md](07-non-functional-requirements.md) |
| ENF-T02 | Measurable objective | [07-non-functional-requirements.md](07-non-functional-requirements.md) |
| ENF-T03 | Optimization objective | [07-non-functional-requirements.md](07-non-functional-requirements.md) |
| ENF-T04 | Conditional requirement | [07-non-functional-requirements.md](07-non-functional-requirements.md) |
| IMP-S01 | Preserve | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IMP-S02 | Replace | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IMP-S03 | Duplicate | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IMP-S04 | Merge | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IMP-S05 | Adapt | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IMP-S06 | Ignore | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IMP-S07 | Resolve Manually | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| INV-P01 | Inventory must be a non-destructive operation. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P02 | Inventory must not modify messages, their statuses or their remote classification. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P03 | Only necessary and authorized information may be collected. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P04 | Inventory scope must be configurable. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P05 | Inventory progress must be capable of being durably preserved. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P06 | An interruption must not require the entire inventory to be restarted when previously collected information remains valid. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P07 | An incomplete inventory must never be presented as complete. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P08 | Inventoried information must be associated with its origin and collection date. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P09 | The absence of an element does not, by itself, constitute evidence of its permanent deletion. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| INV-P10 | Changes occurring during inventory execution must be accounted for during consistency verification. | [05-functional-requirements.md](05-functional-domains/dom-02-inventory.md) |
| IOP-C01 | Native | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-C02 | Adapted | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-C03 | Partial | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-C04 | Local Only | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-C05 | Unavailable | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O01 | Functional independence from mailbox providers. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O02 | Explicit identification of capabilities and incompatibilities. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O03 | Separation of the business model from remote representations. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O04 | Portability of functional elements. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O05 | Selective and complete exports. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O06 | Preference for open and documented exchange formats. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O07 | Controlled and secure imports. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O08 | Import conflict detection and resolution. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O09 | Cross-provider architecture transfer and adaptation. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O10 | Portability between installations. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O11 | Compatibility and migration between application versions. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O12 | Controlled interoperability with external tools. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O13 | Integration extensibility. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O14 | Secure sharing and reuse of models. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O15 | Information exchange integrity verification. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| IOP-O16 | User independence and the ability to discontinue MAYOMABO usage. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| MIG-O01 | Multiple migration strategies, with an additive approach recommended by default for an initial large-scale reorganization. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O02 | Preservation of previous classifications until replacement classifications have been verified. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O03 | Preliminary intent recording, controlled execution and operation verification. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O04 | Resumption of interrupted migrations without losing valid work. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O05 | Idempotence and prevention of unintended repetitive operations. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O06 | Detection and management of concurrent modifications. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O07 | Default preservation of messages, attachments and unrelated statuses. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O08 | Legacy category cleanup performed independently of migration. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O09 | Real-time migration supervision and control. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-O10 | Final verification and explicit result qualification. | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-S01 | Additive | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-S02 | Progressive | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-S03 | Complete | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-S04 | Selective | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MIG-S05 | Hybrid | [05-functional-requirements.md](05-functional-domains/dom-08-migration-and-reorganization.md) |
| MNT-M01 | On Demand | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-M02 | Scheduled | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-M03 | Event-Based | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-M04 | Continuous | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O01 | Multiple complementary maintenance triggering modes. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O02 | Preference for differential maintenance. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O03 | Multiple independently configurable maintenance types. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O04 | Customizable policies according to account, processing type and autonomy level. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O05 | Contextual updating of pending actions. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O06 | Detection of progressive organizational degradation. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O07 | Prioritized and controlled notifications. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O08 | Resource consumption and cost control. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O09 | Catch-up processing following periods of unavailability. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O10 | Prevention of undesirable autonomous behavior and provision of suspension mechanisms. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-O11 | Customizable periodic maintenance reports. | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T01 | Classification | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T02 | Organization | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T03 | Clutter Reduction | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T04 | Follow-Up | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T05 | Rules | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T06 | Quality | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T07 | Optimization | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| MNT-T08 | Synchronization | [05-functional-requirements.md](05-functional-domains/dom-09-continuous-maintenance.md) |
| N1 | Manual | [05-functional-requirements.md](05-functional-requirements.md) |
| N2 | Assisted | [05-functional-requirements.md](05-functional-requirements.md) |
| N3 | Semi-Autonomous | [05-functional-requirements.md](05-functional-requirements.md) |
| N4 | Autonomous | [05-functional-requirements.md](05-functional-requirements.md) |
| PLAN-001 | 1 | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| PLAN-001 | 2 | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| PRT-T01 | Classification architectures. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T02 | Categories and dictionaries. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T03 | Rules and rule sets. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T04 | Classifications and associations. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T05 | Preferences and configurations. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T06 | Configuration profiles. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T07 | Maintenance policies. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T08 | Saved searches and dynamic views. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T09 | Inventories. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T10 | Statistics and reports. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T11 | Logs and histories. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T12 | Reference states and restoration information. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T13 | Classification references and user corrections. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| PRT-T14 | Simulations and execution plans. | [05-functional-requirements.md](05-functional-domains/dom-16-portability-and-interoperability.md) |
| REF-01 | Individual | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| REF-02 | Collective | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| REF-03 | Structural | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| REF-04 | Configuration | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| REF-05 | Global | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| REV-01 | Fully Reversible | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| REV-02 | Partially Reversible | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| REV-03 | Conditionally Reversible | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| REV-04 | Reversibility Not Guaranteed | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| REV-05 | Irreversible | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| RMB-F01 | Integrity and Preservation | [06-business-rules.md](06-business-rules.md) |
| RMB-F02 | Access and Authorization | [06-business-rules.md](06-business-rules.md) |
| RMB-F03 | Confidentiality | [06-business-rules.md](06-business-rules.md) |
| RMB-F04 | Organization | [06-business-rules.md](06-business-rules.md) |
| RMB-F05 | Classification | [06-business-rules.md](06-business-rules.md) |
| RMB-F06 | Rules and Automation | [06-business-rules.md](06-business-rules.md) |
| RMB-F07 | Artificial Intelligence | [06-business-rules.md](06-business-rules.md) |
| RMB-F08 | Simulation and Validation | [06-business-rules.md](06-business-rules.md) |
| RMB-F09 | Operation Execution | [06-business-rules.md](06-business-rules.md) |
| RMB-F10 | Autonomy and Maintenance | [06-business-rules.md](06-business-rules.md) |
| RMB-F11 | Traceability and Restoration | [06-business-rules.md](06-business-rules.md) |
| RMB-F12 | Quality and Transparency | [06-business-rules.md](06-business-rules.md) |
| RMB-F13 | Configuration and Customization | [06-business-rules.md](06-business-rules.md) |
| RMB-F14 | Portability and Interoperability | [06-business-rules.md](06-business-rules.md) |
| RMB-T01 | Invariant | [06-business-rules.md](06-business-rules.md) |
| RMB-T02 | Conditional | [06-business-rules.md](06-business-rules.md) |
| RMB-T03 | Configurable | [06-business-rules.md](06-business-rules.md) |
| RMB-T04 | Default | [06-business-rules.md](06-business-rules.md) |
| RPT-01 | General Mailbox Status | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-02 | Audit and Diagnosis | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-03 | Simulation and Scenario Comparison | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-04 | Migration and Reorganization | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-05 | Periodic Maintenance | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-06 | Classification Quality | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-07 | Activity and Security | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-08 | Resources and Costs | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-09 | Benefits and Evolution | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RPT-10 | Custom Report | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| RUL-P01 | Rules must be understandable and customizable. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P02 | Rules must be capable of being defined independently of their technical implementation. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P03 | Creating or modifying a rule must not directly modify the mailbox. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P04 | Rule definition, validation, activation and execution authorization must remain distinct. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P05 | A rule must never bypass fundamental MAYOMABO constraints. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P06 | A rule must never exceed authorizations granted by the user. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P07 | A rule must only use information whose access and analysis are authorized. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P08 | Missing information must not be interpreted as false conditions. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P09 | Technical errors must be distinguished from evaluation results. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P10 | Significant conflicts must be detected and explicitly addressed. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P11 | Protection restrictions must prevail over incompatible actions. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P12 | Rules must be capable of being tested without modifying the remote mailbox. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P13 | Rule quality must be evaluated according to the nature and risks of its actions. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P14 | Rules must be capable of accounting for temporal context and processing mode. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P15 | Decisions must be explainable and associated with the rules used. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P16 | Validated versions must be preserved in their reference state. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P17 | Significant modifications must undergo renewed validation. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P18 | Automatically generated improvement proposals must not be activated without complying with the applicable validation policy. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P19 | Imported or converted rules must be verified before use. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| RUL-P20 | Repeated processing must not cause unintended accumulation of actions or uncontrolled processing loops. | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| SEC-D01 | Non-Sensitive | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-D02 | Personal | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-D03 | Confidential | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-D04 | Critical Secret | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O01 | Security and privacy by design and by default. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O02 | Principle of least privilege. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O03 | Independent control of data lifecycle operations. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O04 | Data sensitivity classification. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O05 | Proportionate protection of local information. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O06 | Secure authentication and secret protection. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O07 | Granular external transmission control. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O08 | Data minimization, pseudonymization and anonymization where achievable. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O09 | Secure artificial intelligence processing. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O10 | Secure processing of untrusted content. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O11 | Account and processing isolation. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O12 | Security incident detection and management. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O13 | Software component and update security. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O14 | Control over personal information and its retention. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O15 | Restrictive telemetry and data exploitation policies. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O16 | Secure behavior during failures. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SEC-O17 | Centralized security and confidentiality center. | [05-functional-requirements.md](05-functional-domains/dom-15-security-and-confidentiality.md) |
| SIM-01 | Individual | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-02 | Targeted | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-03 | Sampling-Based | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-04 | Exhaustive | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-05 | Comparative | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O01 | Separation between simulation, planning, authorization and execution. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O02 | Multiple simulation levels adapted to user requirements. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O03 | Detailed visualization of foreseeable consequences. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O04 | Comparison of multiple processing scenarios. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O05 | Mandatory preliminary simulation for specified high-risk operations. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O06 | Authorization associated with a precisely identified execution plan. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O07 | Detection of outdated simulations and execution plans. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O08 | Progressive planning with pilot batches and checkpoints. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-O09 | Preliminary assessment of restoration possibilities. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P01 | A simulation must not result in any modification of the remote mailbox. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P02 | A simulation must respect information access and analysis authorizations. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P03 | Simulations must be associated with an identifiable reference state. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P04 | The versions of architectures, rules and parameters used must be identifiable. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P05 | Foreseeable consequences must be presented in an understandable manner. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P06 | Message, category and operation counts must be distinguished. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P07 | Calculated results must be distinguished from estimates and extrapolations. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P08 | Partial simulations must not be presented as exhaustive. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P09 | Risks, uncertainties and limitations must be explicitly disclosed. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P10 | Operations subject to mandatory simulation must not be able to bypass that requirement. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P11 | Simulation validation does not constitute execution authorization. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P12 | Authorizations must apply to an identified plan or an explicit preauthorization policy. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P13 | A significant plan modification must result in authorization reassessment. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P14 | Plan validity must be verified before execution. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P15 | Operations must respect their dependencies. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P16 | Modifications must be limited to necessary and authorized changes. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P17 | Large-scale migrations must be capable of being organized progressively. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P18 | Restoration possibilities and limitations must be evaluated beforehand. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P19 | Actual results must be capable of being compared with simulated results. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SIM-P20 | Significant discrepancies must be identifiable and explainable. | [05-functional-requirements.md](05-functional-domains/dom-07-simulation-and-planning.md) |
| SRC-M01 | Textual | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-M02 | Structured | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-M03 | Semantic | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-M04 | Hybrid | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-M05 | Natural Language | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-M06 | Similarity | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O01 | Multiple complementary search modes. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O02 | Advanced multi-criteria search. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O03 | Natural language search with verifiable interpretation. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O04 | Cross-domain search across multiple element types. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O05 | Attachment search using multiple authorized analysis depths. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O06 | Multidimensional exploration. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O07 | Saved searches and dynamic views. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O08 | Customizable result ordering. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O09 | Contextual and relational navigation. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O10 | Local, remote and hybrid search. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O11 | Selective and refreshable indexing. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O12 | Non-intrusive search without unintended remote modifications. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O13 | Search result reuse by other functional domains. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-O14 | Transparency concerning search coverage, relevance and limitations. | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-P01 | Structural | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-P02 | Descriptive | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-P03 | Textual | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-P04 | Enriched | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T01 | Messages | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T02 | Conversations | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T03 | Attachments | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T04 | Correspondents | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T05 | Categories | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T06 | Architectures | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T07 | Rules | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T08 | Classifications | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T09 | Operations and Events | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T10 | Simulations and Plans | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T11 | Reports | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| SRC-T12 | Authorizations | [05-functional-requirements.md](05-functional-domains/dom-13-search-and-exploration.md) |
| STA-O01 | Multiple complementary and extensible indicator families. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O02 | Customizable dashboards. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O03 | Multidimensional analysis without unintended double counting. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O04 | Identification of mailbox accumulation sources. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O05 | Before-and-after comparisons using comparable reference information. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O06 | Longitudinal monitoring of mailbox organization. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O07 | Rigorous classification quality measurement. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O08 | Transparent evaluation of measured and estimated benefits. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O09 | Resource and cost monitoring. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O10 | Customizable, periodic and exportable reports. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O11 | Progressive exploration of statistical information. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-O12 | Transparency of calculation methods, information sources and limitations. | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T01 | Volume | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T02 | Organization | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T03 | Communications | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T04 | Temporal Evolution | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T05 | Quality | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T06 | Activity | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T07 | Resources | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| STA-T08 | Benefits | [05-functional-requirements.md](05-functional-domains/dom-12-statistics-and-reporting.md) |
| SUP-O01 | Cumulative and hierarchical authorization controls. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O02 | Granular and combinable authorizations. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O03 | Configurable autonomy without automatic write authorization by default. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O04 | Individual, temporary, conditional and persistent authorizations. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O05 | Centralized proposal validation center. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O06 | Centralized permission matrix. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O07 | Global supervision center. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O08 | Suspension and emergency stop mechanisms. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O09 | Authorization revocation, expiration and reassessment. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O10 | Prohibition of self-granted privileges and autonomy. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O11 | Authorization and decision history. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| SUP-O12 | Optional profiles and configuration assistance. | [05-functional-requirements.md](05-functional-domains/dom-10-supervision-and-authorizations.md) |
| TPR-01 | Classification | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| TPR-02 | Organization | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| TPR-03 | Protection | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| TPR-04 | Exclusion | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| TPR-05 | Follow-Up and Priority | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| TPR-06 | Clutter Reduction | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| TPR-07 | Orchestration | [05-functional-requirements.md](05-functional-domains/dom-05-rule-management.md) |
| TRC-O01 | Traceability of significant interventions and events. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O02 | Activity, decision, audit and technical logs. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O03 | Precise identification of operation origins, contexts and results. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O04 | Proportionate preservation of reference states. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O05 | Multiple restoration levels supporting complete or selective restoration. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O06 | Preference for differential restoration. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O07 | Simulation and authorization of sensitive restorations. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O08 | Restoration conflict detection and management. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O09 | Separation between logical restoration and independent backups. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O10 | Historical information integrity protection. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O11 | Confidentiality and controlled historical information retention. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-O12 | Centralized history and restoration center. | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T01 | Connections and Authentications | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T02 | Data Access and Processing | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T03 | Classification Decisions | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T04 | Architecture Modifications | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T05 | Rule Creation and Modification | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T06 | Authorizations and Revocations | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T07 | Mailbox Modifications | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T08 | Errors and Anomalies | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T09 | Suspensions and Interruptions | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T10 | Restoration Operations | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T11 | External Data Transmissions | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |
| TRC-T12 | Configuration Modifications | [05-functional-requirements.md](05-functional-domains/dom-11-traceability-and-restoration.md) |

## 6. Additional normative nomenclatures

| Range | Ordered meanings |
| --- | --- |
| COV-E01–04 | Direct; transversal; partial; absent |
| DUP-T01–05 | Strict duplicate; partial overlap; specialization; complementarity; transversal reminder |
| DUP-S01–06 | Retain; reference; merge; specialize; reformulate; deprecate |
| RMB-R01–05 | Dependency; specialization; complementarity; reference; consolidation |
| RMB-E01–04 | Draft; active; consolidated; abrogated |
| INC-T01–06 | Direct contradiction; priority ambiguity; scope ambiguity; circular dependency; conditional incompatibility; external incompatibility |
| INC-S01–06 | Clarification; normative articulation; conceptual separation; conditional application; safe abstention; explicit normative revision |
| INC-C01–04 | Minor; moderate; major; critical |
| ENF-N01–04 | Minimum acceptable; target; optimal; critical limit |
| ENF-M01–03 | Internal; external; overall |
| N1–N4 | Manual; assisted; semi-autonomous; autonomous within policy |

## 7. Maintenance and audit

The complete register should retain ID, title, definition, context, nature, status, relationships, origin and revision history. Verify completeness against original decisions, identify spelling variants and conflicting meanings, and preserve historical references. The extracted index is provisional; no identifiers have been renamed or retired.
