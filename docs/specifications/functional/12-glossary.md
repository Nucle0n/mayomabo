# MAYOMABO - Glossary

## 1. Purpose

This glossary establishes common functional terminology. Definitions describe business concepts rather than technical implementation. Provider-specific behavior and applicable business rules take precedence over illustrative descriptions.

## 2. Organization and information

| Term | Definition |
| --- | --- |
| Mailbox account | Account hosted by an email provider, distinct from a MAYOMABO user account. |
| Organizational architecture | Structured set of dimensions, categories, relationships and constraints. |
| Dimension | Axis along which messages can be organized. |
| Category | Logical element used to characterize or group messages. |
| Label | Provider-specific organizational representation, notably in Gmail. |
| Folder | Organizational container provided by certain email providers. |
| Association | Relationship between a message and a category or organizational representation. |
| Classification | Process or result of assigning categories to a message. |
| Category dictionary | Descriptions and semantics of categories, distinct from executable classification rules. |
| User rule | Conditions, exceptions and actions defining a processing behavior. |
| Fundamental business rule | Obligation governing MAYOMABO behavior; user rules cannot override applicable fundamental protections. |
| Metadata | Descriptive information associated with a message, distinct from its body and attachment content. |
| Inventory | Collection of eligible mailbox information within an authorized scope. |
| Differential update | Collection or processing of changes relative to an established reference. |
| Audit | Evaluation of available information to understand mailbox state and organization. |
| Diagnosis | Finding or interpretation derived from an audit, with its supporting evidence and limitations. |

## 3. Decision and operation lifecycle

| Term | Definition |
| --- | --- |
| Analysis | Examination of available information. |
| Proposal | Identification of a possible result or action. |
| Simulation | Evaluation of consequences without remote modification. |
| Planning | Definition of operations and their dependencies. |
| Validation | Recognition of the relevance or conformity of a proposed result. |
| Authorization | Establishment of the right to perform the concerned operations. |
| Execution | Performance of admissible and triggered operations. |
| Verification | Examination of the results actually obtained. |
| Admissibility | Satisfaction of applicable fundamental rules, external constraints, authorizations, protections, validation, dependencies and operational guarantees. |
| Abstention | Decision not to perform an operation or produce an unsupported classification when required conditions are unmet. |
| Reference state | Recorded information required to compare results or support controlled restoration. |
| Checkpoint | Durable processing state supporting safe continuation or reconciliation. |
| Reconciliation | Resolution of uncertain or inconsistent processing state against available evidence. |
| Differential restoration | Reversal of eligible changes while preserving unrelated modifications. |
| Maintenance | Activities intended to sustain and improve mailbox organization over time. |

The lifecycle is conceptual, not a mandatory sequence for every operation. Validation does not imply authorization; a validated proposal may still be prohibited. Provider permissions and internal permissions are distinct and cumulative. Autonomy does not grant authorization.

## 4. Preservation and removal

| Term | Definition |
| --- | --- |
| Archiving | Removal from the inbox without deleting the message. |
| Moving to trash | Placement in the provider's temporary deletion area. |
| Permanent deletion | Permanent removal of a message; prohibited for MAYOMABO. |
| Association removal | Removal of an organizational relationship without deleting the message. |
| Local erasure | Removal of data stored locally by MAYOMABO. |
| Account removal | Removal of an account's association with MAYOMABO. |
| Revocation | Withdrawal of previously granted authorization. |
| Reset | Restoration of settings or a configuration environment. |

Avoid ambiguous use of deletion. Provider-specific archive and trash semantics must be considered. Trash may be automatically purged by the provider; restoration is not universally guaranteed.

## 5. Quality and reliability

| Term | Definition |
| --- | --- |
| Coverage | Proportion of the scope actually processed or evaluated. |
| Accuracy | Conformity of results to an appropriate reference. |
| Reliability | Degree to which a result can reasonably be considered trustworthy. |
| Risk | Significance of potential consequences of a decision or operation. |
| Consistency | Compliance with applicable relationships, constraints and obligations. |
| Freshness | Sufficient recency of information used. |
| Integrity | Preservation of information and its expected state. |
| Reversibility | Ability to reverse operation effects under defined conditions. |
| Indeterminate | Condition whose truth or result cannot be established from available information; distinct from false and technical error. |
| Conceptual coverage | Identification of functional or normative mechanisms addressing a need, without proof of implementation. |
| Measured benefit | Benefit supported by actual measurements, distinct from estimated or declared benefit. |

These dimensions are independent. A consistent classification may be incorrect; a reliable result may be stale; a supported decision may still carry substantial operational risk. Do not combine independent state dimensions into a single ambiguous status.

## 6. Project specification terminology

| Term | Definition |
| --- | --- |
| User problem (PRB) | Difficulty experienced by a user. |
| User need (BSN) | Outcome or capability needed to address one or more problems. |
| Functional domain (DOM) | Group of capabilities with a principal functional responsibility. |
| Feature (FCT) | Identified functional capability. |
| Functional requirement (REQ-F) | Expected functional behavior or obligation. |
| Non-functional requirement (REQ-NF) | Expected quality or operating condition. |
| Constraint (CTR) | Limitation or condition governing design or operation. |
| Dependency (DEP) | Resource, service or component on which a capability relies. |
| Project risk (RSK) | Potential adverse event affecting project or product outcomes; distinct from operational risk levels. |
| Test (TST) | Verification procedure for an applicable obligation or expected behavior. |
| MVP | Minimum viable product delivering a complete, controlled initial mailbox reorganization lifecycle. |
| MoSCoW | Release-relative prioritization: Must, Should, Could and Won't have. |
| Traceability | Explicit relationships between reference elements and verification evidence. |
| Consolidation | Preservation and clarification of obligations while resolving duplication or overlap and retaining historical references. |

## 7. Maintenance

The core distinctions reproduce the terminology harmonization of phase 01.06.24. Additional project terms summarize the existing functional catalogs. This glossary is not an exhaustive inventory of every nomenclature; resolve ambiguities against the original decisions during the final audit. See [Reference Register](11-reference-register.md), [Business Rules](06-business-rules.md) and [Traceability](10-traceability.md).
