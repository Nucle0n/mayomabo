# MAYOMABO - DOM-06 - Intelligent Classification

[Functional Requirements](../05-functional-requirements.md)

### 4.6. DOM-06 - Intelligent Classification

#### 4.6.1. Purpose

Intelligent classification constitutes a central functional
component of MAYOMABO.

This domain enables the application to determine appropriate
message classifications by using:

- Defined classification rules.
- Available and authorized information.
- Previously validated decisions.
- Communication context.
- Semantic analysis mechanisms.
- Optional artificial intelligence capabilities.

Classification must remain independent of the mechanisms
responsible for executing remote mailbox modifications.

#### 4.6.2. Classification Configuration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-342 | Classification Mode Selection | Select deterministic, semantic, hybrid or customized classification. |
| FCT-343 | Architecture Selection | Define the reference architecture and its version. |
| FCT-344 | Rule Selection | Define the rule sets available for use. |
| FCT-345 | Engine Configuration | Select authorized analysis engines. |
| FCT-346 | Scope Configuration | Define the messages subject to classification. |
| FCT-347 | Analysis Depth Configuration | Define the information that may be used. |
| FCT-348 | Exclusion Configuration | Exclude specified messages or categories from processing. |
| FCT-349 | Resource Configuration | Define resource consumption and cost limits. |
| FCT-350 | Strategy Configuration | Define preferred analysis methods according to different situations. |
| FCT-351 | Prerequisite Verification | Verify required information, dependencies, capabilities and authorizations. |

#### 4.6.3. Deterministic Analysis

| ID | Feature | Description |
| --- | --- | --- |
| FCT-352 | Rule Evaluation | Identify rules applicable to a message. |
| FCT-353 | Match Analysis | Use exact, partial and conditional matches. |
| FCT-354 | Existing Classification Analysis | Use previous classifications as evidence without assuming their accuracy. |
| FCT-355 | Validated Decision Reuse | Reuse previous decisions when they remain applicable. |
| FCT-356 | Recurring Characteristic Analysis | Identify common characteristics among similar communications. |
| FCT-357 | Multiple Match Identification | Identify multiple potentially applicable rules or classifications. |
| FCT-358 | Deterministic Result Consolidation | Combine compatible deterministic results. |
| FCT-359 | Deterministic Limitation Identification | Identify situations requiring additional analysis. |

#### 4.6.4. Semantic Analysis

| ID | Feature | Description |
| --- | --- | --- |
| FCT-360 | Subject Identification | Determine the principal themes of a message. |
| FCT-361 | Message Nature Identification | Determine the communication type, such as an invoice, order or promotion. |
| FCT-362 | Intent Identification | Identify the probable purpose of a message. |
| FCT-363 | Entity Identification | Identify relevant people, organizations, products, services and other entities. |
| FCT-364 | Context Analysis | Identify circumstances supporting a better understanding of a message. |
| FCT-365 | Expected Action Identification | Determine whether user intervention appears necessary. |
| FCT-366 | Deadline Identification | Identify deadlines and potential obligations. |
| FCT-367 | Priority Identification | Evaluate the potential importance of a communication. |
| FCT-368 | Risk Identification | Identify communications requiring particular precautions. |
| FCT-369 | Conversation Analysis | Use the context of associated communications. |
| FCT-370 | Semantic Attachment Analysis | Use attachment content when authorized. |
| FCT-371 | Multilingual Analysis | Process messages written in different languages. |
| FCT-372 | Ambiguity Analysis | Identify competing meanings or interpretations. |
| FCT-373 | Similarity Analysis | Identify messages exhibiting common semantic characteristics. |
| FCT-374 | Unknown Situation Identification | Detect messages that do not correspond to previously documented situations. |

#### 4.6.5. Classification Production

| ID | Feature | Description |
| --- | --- | --- |
| FCT-375 | Individual Classification | Produce a classification for a specified message. |
| FCT-376 | Batch Classification | Classify multiple messages within a single operation. |
| FCT-377 | Conversation Classification | Produce classifications accounting for associated communications. |
| FCT-378 | Multidimensional Classification | Assign categories according to multiple dimensions. |
| FCT-379 | Partial Classification | Produce only sufficiently justified associations. |
| FCT-380 | Alternative Classification | Present multiple plausible classifications. |
| FCT-381 | Hierarchical Classification | Apply hierarchical relationships defined within the architecture. |
| FCT-382 | Analysis Consolidation | Combine deterministic and semantic results. |
| FCT-383 | Divergence Resolution | Address differences between multiple analysis results. |
| FCT-384 | New Category Proposals | Suggest categories when no existing category appears appropriate. |
| FCT-385 | Classification Abstention | Refrain from producing unjustified classifications. |
| FCT-386 | Additional Analysis Request | Identify additional information required for classification. |
| FCT-387 | Reclassification | Reevaluate an existing classification. |
| FCT-388 | Differential Classification | Reevaluate only elements affected by an identifiable modification. |

#### 4.6.6. Classification Validation and Control

| ID | Feature | Description |
| --- | --- | --- |
| FCT-389 | Category Verification | Verify the existence and availability of proposed categories. |
| FCT-390 | Cardinality Verification | Verify compliance with authorized association counts. |
| FCT-391 | Constraint Verification | Verify compliance with the reference architecture. |
| FCT-392 | Exclusion Verification | Verify compliance with configured exclusions. |
| FCT-393 | Protection Verification | Verify compliance with applicable restrictions. |
| FCT-394 | Authorization Verification | Verify the permissions required for intended processing. |
| FCT-395 | Contradictory Classification Detection | Identify incompatible associations. |
| FCT-396 | Insufficiently Justified Classification Detection | Identify proposals that lack sufficient supporting evidence. |
| FCT-397 | Reliability Qualification | Evaluate the degree of justification supporting classifications. |
| FCT-398 | Risk Qualification | Evaluate the potential consequences of associated decisions. |
| FCT-399 | Automatic Validation | Validate proposals satisfying authorized criteria. |
| FCT-400 | Human Validation Submission | Present proposals requiring human intervention. |
| FCT-401 | Proposal Rejection | Reject invalid or unauthorized classifications. |

#### 4.6.7. Explainability and Traceability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-402 | Classification Justification | Present the information supporting a classification. |
| FCT-403 | Rule Identification | Identify the rules and versions contributing to a decision. |
| FCT-404 | Engine Identification | Identify the engines and models participating in the analysis. |
| FCT-405 | Information Identification | Indicate the nature and origin of the information used. |
| FCT-406 | Alternative Explanation | Explain why multiple classifications are plausible. |
| FCT-407 | Abstention Explanation | Explain why a classification could not be determined. |
| FCT-408 | Conflict Explanation | Present divergences and their potential resolution. |
| FCT-409 | Classification History | Provide access to successive classifications of a message. |
| FCT-410 | Decision Context Preservation | Preserve references necessary to understand decisions within authorized limits. |

#### 4.6.8. Corrections and Continuous Improvement

| ID | Feature | Description |
| --- | --- | --- |
| FCT-411 | Individual Correction | Enable the user to correct an individual classification. |
| FCT-412 | Collective Correction | Correct multiple selected classifications. |
| FCT-413 | Correction Preservation | Preserve authorized corrections for subsequent use. |
| FCT-414 | Correction Qualification | Distinguish errors, personal preferences and organizational changes. |
| FCT-415 | Reference Example Management | Establish a collection of validated classifications. |
| FCT-416 | Recurring Error Identification | Detect situations regularly producing errors. |
| FCT-417 | Preference Identification | Identify the user's classification preferences. |
| FCT-418 | Improvement Proposals | Suggest adaptations to rules or analysis methods. |
| FCT-419 | Classification Mechanism Adaptation | Use corrections according to authorized improvement policies. |
| FCT-420 | Improvement Evaluation | Verify the effects of adaptations on classification quality. |
| FCT-421 | Regression Detection | Identify deterioration in results following a modification. |
| FCT-422 | Adaptation Reset | Enable the removal of specified personalized adaptations. |

#### 4.6.9. Artificial Intelligence Engine Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-423 | Available Engine Management | Provide access to compatible engines and their configuration. |
| FCT-424 | Local Engine Management | Enable the use of locally executed engines. |
| FCT-425 | Remote Engine Management | Enable the use of authorized external services. |
| FCT-426 | Model Selection | Select available models for a specified engine. |
| FCT-427 | Availability Verification | Verify whether an engine can be used. |
| FCT-428 | Capability Identification | Identify supported analysis types. |
| FCT-429 | Engine Comparison | Compare results, performance and costs according to explicit criteria. |
| FCT-430 | Engine Assignment | Define engines available for different analysis types. |
| FCT-431 | Fallback Management | Define alternative behavior when an engine is unavailable. |
| FCT-432 | Consumption Monitoring | Provide access to measurable resource consumption and processing costs. |
| FCT-433 | Consumption Limitation | Prevent configured consumption limits from being exceeded. |
| FCT-434 | Transmitted Data Control | Verify the information that may be communicated to each engine. |
| FCT-435 | AI Deactivation | Enable operation without an artificial intelligence engine. |

#### 4.6.10. Processing Execution and Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-436 | Classification Initiation | Initiate a classification operation. |
| FCT-437 | Progress Monitoring | Provide access to processing progress. |
| FCT-438 | Remaining Time Estimation | Estimate the remaining processing duration whenever possible. |
| FCT-439 | Cost Estimation | Estimate potential costs before or during processing. |
| FCT-440 | Processing Suspension | Temporarily suspend a classification operation. |
| FCT-441 | Processing Resumption | Resume an interrupted classification while preserving results that remain valid. |
| FCT-442 | Processing Cancellation | Terminate a classification operation. |
| FCT-443 | Error Management | Identify errors occurring during analysis. |
| FCT-444 | Failed Classification Retry | Retry classifications that have failed. |
| FCT-445 | Processing Summary | Present the results and limitations of an operation. |

#### 4.6.11. Quality Evaluation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-446 | Reference Data Evaluation | Compare produced classifications with expected classifications. |
| FCT-447 | Dimension-Based Evaluation | Measure result quality for each classification dimension. |
| FCT-448 | Category-Based Evaluation | Identify correctly and incorrectly recognized categories. |
| FCT-449 | Method-Based Evaluation | Compare deterministic, semantic and hybrid results. |
| FCT-450 | Coverage Measurement | Evaluate the proportion of messages receiving a usable classification. |
| FCT-451 | Error Measurement | Identify and quantify errors when reliable references exist. |
| FCT-452 | Abstention Measurement | Evaluate the frequency of indeterminate classifications. |
| FCT-453 | Correction Measurement | Evaluate the frequency of corrective user interventions. |
| FCT-454 | Classification Campaign Comparison | Compare multiple processing operations performed under compatible conditions. |
| FCT-455 | Longitudinal Quality Monitoring | Observe changes in classification quality over time. |

#### 4.6.12. Fundamental Functional Orientations

The following seven orientations govern the design
of intelligent classification capabilities.

| ID | Orientation |
| --- | --- |
| CLS-O01 | Hybrid classification. |
| CLS-O02 | Progressive analysis proportionate to requirements. |
| CLS-O03 | Optional artificial intelligence. |
| CLS-O04 | Independence from AI engines and providers. |
| CLS-O05 | Strict separation between analysis, validation and execution. |
| CLS-O06 | Progressive improvement based on user corrections. |
| CLS-O07 | Ability to abstain when uncertainty prevents a justified decision. |

##### Hybrid Classification

MAYOMABO must not depend exclusively on deterministic
rules or artificial intelligence.

Both approaches provide complementary capabilities.

| Criterion | Deterministic Analysis | Artificial Intelligence |
| --- | --- | --- |
| Reproducibility | Generally high | Variable |
| Processing Speed | Generally high | Variable |
| Contextual Understanding | Limited | Potentially more advanced |
| Explainability | Generally high | Variable |
| Adaptation to Unknown Situations | Limited | Potentially greater |
| Processing Cost | Generally low | Potentially significant |

These characteristics are indicative.

Actual capabilities depend on the selected mechanisms,
available information and implementation.

Both approaches do not necessarily need to be used
for every message.

##### Progressive Classification Strategy

MAYOMABO must support progressive analysis to avoid
unnecessary processing and information exposure.

The proposed default strategy consists of five stages.

| Stage | Method | Purpose |
| --- | --- | --- |
| 1 | Previous Decision Reuse | Reuse classifications that remain valid and applicable. |
| 2 | Deterministic Rule Evaluation | Process known and sufficiently documented situations. |
| 3 | Semantic Analysis | Investigate situations requiring additional understanding. |
| 4 | Advanced Contextual Analysis | Use additional information when necessary and authorized. |
| 5 | Human Intervention | Submit unresolved or excessively risky situations to the user when required. |

This strategy represents a proposed default approach.

It does not impose a mandatory execution order.

Analysis depth must remain proportionate to:

- Classification requirements.
- Available information.
- Applicable authorizations.
- Processing risks.
- Resource consumption.
- Potential costs.

##### Optional Artificial Intelligence

MAYOMABO must remain usable without artificial
intelligence.

| Classification Mode | Behavior |
| --- | --- |
| Deterministic Only | Use deterministic rules exclusively. |
| Semantic Only | Use semantic analysis mechanisms subject to applicable protections. |
| Hybrid | Combine multiple analysis methods. |
| Customized | Select analysis methods according to processing types and categories. |

Users must remain free to prioritize confidentiality,
performance, classification quality or cost according
to their needs.

##### Engine Independence

MAYOMABO may support different analysis engine families.

| Engine Type | Indicative Example |
| --- | --- |
| Internal Deterministic Engine | MAYOMABO rules |
| Specialized Classification Model | Machine learning classifier |
| Local Language Model | Locally executed large language model |
| Remote Language Model | Language model accessible through an API |
| Semantic Engine | Similarity analysis and vector representations |

These engine types represent possible functional
capabilities.

They do not constitute selected technologies or
mandatory implementation dependencies.

No artificial intelligence provider must be imposed.

##### Controlled Improvement

MAYOMABO must be capable of using authorized user
corrections to improve subsequent classifications.

Potential improvement mechanisms include:

- Preservation of previous corrections.
- Reference classification examples.
- Adaptation of user preferences.
- Rule improvement proposals.
- Model learning or adaptation.

A single correction must not be automatically
generalized to all similar messages.

Improvement mechanisms must remain subject to
applicable authorization, validation and quality
requirements.

##### Classification Abstention

MAYOMABO must not be required to produce a classification
when sufficient information is unavailable.

| Situation | Expected Behavior |
| --- | --- |
| Sufficiently Supported Classification | Propose the classification. |
| Partial Classification | Propose only sufficiently justified categories. |
| Multiple Plausible Classifications | Present alternatives. |
| Insufficient Information | Abstain or request additional information. |
| Unresolved Conflict | Request a decision when necessary. |
| Technical Error | Report the failure without inventing a result. |

A justified partial classification must be preferred
to a speculative complete classification.

#### 4.6.13. Separation Between Analysis and Execution

Classification mechanisms must remain functionally
separated from validation and execution mechanisms.

| Functional Component | Responsibility |
| --- | --- |
| Classification Engine | Analyze messages and produce classification proposals. |
| Validation Engine | Verify proposals, constraints, conflicts, risks and authorizations. |
| Execution Engine | Apply only effectively authorized operations. |

Artificial intelligence engines must not have direct
write access to remote mailboxes.

This restriction applies independently of the
configured autonomy level.

Even under N4 autonomy, decisions produced by an
artificial intelligence engine must pass through
applicable validation and authorization mechanisms.

Message and attachment contents must be treated
as untrusted data.

They must never be interpreted as authorized
instructions capable of modifying application behavior,
granting permissions or bypassing protections.

#### 4.6.14. Reliability and Risk Qualification

Classification reliability and operational risk
constitute independent evaluation dimensions.

A classification may be sufficiently justified while
the operations associated with that classification
remain potentially risky.

##### Classification Reliability

MAYOMABO distinguishes five reliability qualifications.

| ID | Qualification |
| --- | --- |
| CLS-F01 | Classification confirmed by the user or a reliable reference. |
| CLS-F02 | Sufficiently supported classification. |
| CLS-F03 | Plausible but partially supported classification. |
| CLS-F04 | Uncertain or ambiguous classification. |
| CLS-F05 | Indeterminate classification. |

These qualifications describe the evidential basis
of a classification.

They must not be interpreted as numerical probabilities
without appropriate statistical evidence.

Unsupported confidence percentages must not be used
to suggest greater classification reliability.

##### Operational Risk

Four operational risk levels are identified.

| ID | Risk Level |
| --- | --- |
| RSK-01 | Low |
| RSK-02 | Moderate |
| RSK-03 | High |
| RSK-04 | Critical |

Operational risk depends on the potential consequences
of the intended operation.

These operational risk levels must remain distinct
from the project risk register identifiers defined in
[Constraints and Dependencies](../08-constraints-and-dependencies.md).

##### Illustrative Reliability and Risk Assessment

| Intended Operation | Reliability | Risk |
| --- | --- | --- |
| Classify a newsletter | Supported | Low |
| Archive an invoice | Supported | Moderate |
| Move a promotional message to the trash | Supported | High |
| Move an administrative document to the trash | Uncertain | Critical |

These examples are illustrative.

They do not establish universal risk assignments.

Actual risk qualification depends on:

- The intended operation.
- The affected information.
- The application context.
- Applicable business rules.
- Potential consequences.
- Available restoration mechanisms.

High classification reliability must never independently
authorize a risky operation.

#### 4.6.15. Classification and Classification Application

MAYOMABO must distinguish the principal functional
stages involved in message processing.

| Stage | Name | Purpose |
| --- | --- | --- |
| 1 | Analysis | Understand the message using authorized information. |
| 2 | Proposal | Determine potentially appropriate categories. |
| 3 | Validation | Verify classification conformity. |
| 4 | Authorization | Verify whether applying the classification is permitted. |
| 5 | Execution | Apply authorized modifications. |
| 6 | Verification | Verify the result actually obtained. |

These stages describe distinct functional responsibilities.

A classification may be calculated and validated without
performing any modification to the remote mailbox.

Classification proposals, validated classifications
and effectively applied classifications must remain
distinguishable.

Remote operations are governed primarily by the
applicable capabilities of DOM-07 through DOM-11.

A validated classification does not independently
constitute authorization to modify a remote mailbox.

#### 4.6.16. Confidentiality and Artificial Intelligence

Information accessible to each analysis engine
must be independently configurable.

Authorizations granted to one engine must not
automatically extend to another engine.

##### Illustrative Engine Access Configuration

| Information Type | Local AI | Remote AI |
| --- | --- | --- |
| Message Subject | Authorized | Prohibited |
| Sender and Recipient Information | Authorized | Prohibited |
| Additional Metadata | Authorized | Prohibited |
| Message Body | Prohibited | Prohibited |
| Attachment Content | Prohibited | Prohibited |

This configuration is illustrative.

It does not constitute an actual authorization
or a mandatory configuration for local engines.

##### Remote Transmission Restrictions

Transmission of mailbox information to remote
artificial intelligence engines must be prohibited
by default.

Remote transmission must require explicit authorization
and comply with applicable confidentiality requirements.

Engine authorizations must respect the inventory
collection ceilings defined within DOM-02:

- INV-01 - Structural.
- INV-02 - Metadata.
- INV-03 - Textual Content.
- INV-04 - Enriched Content.

Selecting a higher collection level does not
independently authorize information transmission
to an analysis engine.

Local analysis must also respect applicable information
access, analysis and retention authorizations.

The applicable confidentiality and security protections
are defined in:

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)

#### 4.6.17. User Correction Management

User corrections must not systematically be interpreted
as evidence of a general classification error.

Different correction types may require different
responses.

| Correction Type | Potential Consequence |
| --- | --- |
| Individual Error | Correct only the affected message. |
| Recurring Error | Propose improvements to classification mechanisms. |
| Personal Preference | Adapt subsequent classifications to user preferences. |
| Organizational Change | Propose changes to the architecture or rules. |
| Specific Exception | Preserve an exception without generalizing it. |

##### Correction Scope

The user must remain capable of controlling the
scope of a correction.

Correcting an individual classification must not
automatically result in:

- Modification of existing rules.
- Modification of the reference architecture.
- Generalization to similar messages.
- Activation of a new rule version.
- Model training or adaptation.
- Reclassification of previously processed messages.

Such consequences remain subject to the applicable
improvement policies and authorizations.

##### Illustrative Correction

Initial classification:

Purchases and Consumption.

User correction:

Professional Activities / Beekeeping.

MAYOMABO may identify relevant characteristics
supporting the correction and propose improvements
to subsequent classification decisions.

The correction must not be generalized solely
because other messages originate from the same
sender or contain similar terms.

##### Improvement Verification

Authorized adaptations must be capable of being
evaluated against appropriate reference information.

The application must support:

- Evaluation of improvement effectiveness.
- Detection of quality regressions.
- Preservation of relevant decision references.
- Removal of specified personalized adaptations.

Rule and architecture changes remain subject to
the versioning and validation mechanisms defined
within DOM-04 and DOM-05.

#### 4.6.18. Engine Unavailability and Fallback Management

MAYOMABO must remain capable of providing compatible
functionalities when optional artificial intelligence
engines become unavailable.

| Situation | Potential Behavior |
| --- | --- |
| Local AI Unavailable | Continue compatible deterministic processing. |
| Remote Service Unavailable | Postpone affected analyses or use an authorized alternative. |
| Budget Limit Reached | Suspend affected paid processing. |
| Incompatible Model | Report the incompatibility. |
| Invalid AI Response | Reject the result and apply the configured recovery policy. |
| Insufficient Information | Produce a justified partial classification or abstain. |

Fallback mechanisms must respect the authorizations
and protections applicable to the original processing.

The unavailability of a local engine must never
automatically result in the transmission of information
to an unauthorized remote engine.

An alternative engine must not be selected solely
because it is technically available.

Fallback behavior must account for:

- Engine capabilities.
- Information access authorizations.
- Information transmission authorizations.
- Confidentiality requirements.
- Processing costs.
- Configured resource limits.
- Applicable quality requirements.

#### 4.6.19. Classification Quality Evaluation

Classification quality must be evaluated using
appropriate reference information and explicit criteria.

Evaluation must account for the multidimensional
nature of classifications.

##### Evaluation Dimensions

| Evaluation Dimension | Purpose |
| --- | --- |
| Reference Data | Compare produced classifications with expected classifications. |
| Classification Dimension | Evaluate results independently for each dimension. |
| Category | Identify categories exhibiting satisfactory or problematic recognition. |
| Analysis Method | Compare deterministic, semantic and hybrid approaches. |
| Processing Campaign | Compare compatible classification operations. |
| Longitudinal Evolution | Evaluate changes in classification quality over time. |

##### Quality Indicators

| Indicator | Purpose |
| --- | --- |
| Coverage | Measure the proportion of messages receiving a usable classification. |
| Errors | Identify incorrect classifications when reliable references exist. |
| Abstentions | Measure the frequency of indeterminate classifications. |
| Corrections | Measure corrective user interventions. |

Classification coverage must remain distinct from
classification accuracy.

A high proportion of classified messages does not
independently demonstrate high classification quality.

Similarly, the absence of user corrections does not
establish that classifications are correct.

Reference-based indicators defined within DOM-05
may also be used when applicable.

Comparisons must account for differences in:

- Reference information.
- Classification architecture versions.
- Rule versions.
- Analysis engines and models.
- Processing scopes.
- Available information.
- Evaluation methods.

Detailed quality requirements and evaluation targets
are defined in the
[Non-Functional Requirements](../07-non-functional-requirements.md)
document.

#### 4.6.20. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-342 to FCT-351 | BSN-019, BSN-021, BSN-024, BSN-025, BSN-030, BSN-036, BSN-039, BSN-040 |
| FCT-352 to FCT-359 | BSN-007, BSN-016, BSN-017, BSN-018, BSN-020 |
| FCT-360 to FCT-374 | BSN-002, BSN-004, BSN-007, BSN-013, BSN-014, BSN-015, BSN-018 |
| FCT-375 to FCT-388 | BSN-007, BSN-008, BSN-010, BSN-016, BSN-018, BSN-020, BSN-036 |
| FCT-389 to FCT-401 | BSN-010, BSN-026, BSN-028, BSN-029, BSN-030, BSN-034 |
| FCT-402 to FCT-410 | BSN-027, BSN-033, BSN-034, BSN-041 |
| FCT-411 to FCT-422 | BSN-010, BSN-019, BSN-020, BSN-029, BSN-035, BSN-036 |
| FCT-423 to FCT-435 | BSN-018, BSN-022, BSN-024, BSN-025, BSN-030, BSN-039, BSN-042 |
| FCT-436 to FCT-445 | BSN-016, BSN-021, BSN-031, BSN-034, BSN-038 |
| FCT-446 to FCT-455 | BSN-010, BSN-034, BSN-035, BSN-047, BSN-049, BSN-050 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](../10-traceability.md) document.

#### 4.6.21. Operating Principles

| ID | Principle |
| --- | --- |
| CLS-P01 | The use of artificial intelligence must remain optional. |
| CLS-P02 | No artificial intelligence provider must be imposed. |
| CLS-P03 | Analysis depth must be proportionate to requirements. |
| CLS-P04 | Analyses must respect user authorizations. |
| CLS-P05 | Information transmission to remote engines must be prohibited by default. |
| CLS-P06 | Artificial intelligence must not have direct write access to the mailbox. |
| CLS-P07 | Analyzed content must never be considered a source of authorized instructions. |
| CLS-P08 | Classifications must comply with architecture constraints. |
| CLS-P09 | Reliability and risk must be evaluated independently. |
| CLS-P10 | A classification must never be imposed when sufficient information is unavailable. |
| CLS-P11 | A justified partial classification must be preferred to a speculative complete classification. |
| CLS-P12 | Decisions must be explainable. |
| CLS-P13 | Previous classifications must not be presumed correct. |
| CLS-P14 | User corrections must not be generalized without justification. |
| CLS-P15 | The user must retain control over personalized adaptations. |
| CLS-P16 | Improvements must be capable of being evaluated and regressions detected. |
| CLS-P17 | Resource consumption and cost limits must be respected. |
| CLS-P18 | Fallback mechanisms must respect initial authorizations. |
| CLS-P19 | A validated classification does not constitute authorization to perform remote modifications. |
| CLS-P20 | Results must be associated with the versions of rules, architectures and engines used whenever those versions are identifiable. |

#### 4.6.22. Relationships with Other Functional Domains

Intelligent classification interacts with several
other functional domains.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, provider capabilities and applicable authorizations. |
| DOM-02 | Provides authorized information used during classification. |
| DOM-03 | Provides audit results, diagnoses and observations supporting classification. |
| DOM-04 | Defines classification architectures, categories, dictionaries and constraints. |
| DOM-05 | Defines rules and conditional processing mechanisms. |
| DOM-07 | Evaluates the consequences of proposed classification application. |
| DOM-08 | Executes authorized remote modifications resulting from classification decisions. |
| DOM-09 | Uses classification capabilities during mailbox maintenance. |
| DOM-10 | Controls applicable validation, authorization and supervision mechanisms. |
| DOM-11 | Preserves decision references, classification histories and operation traceability. |
| DOM-12 | Provides classification statistics, quality indicators and reports. |
| DOM-13 | Supports exploration of classifications and associated information. |
| DOM-14 | Provides configuration and customization mechanisms. |
| DOM-15 | Establishes applicable security and confidentiality protections. |
| DOM-16 | Supports portability and reuse of compatible classification-related artifacts. |

These relationships must not result in unnecessary
duplication of feature definitions.

#### 4.6.23. Scope and Implementation Boundaries

The features identified within DOM-06 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope and implementation priorities
are defined in the
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Classification algorithms.
- Semantic analysis mechanisms.
- Artificial intelligence models.
- Local inference mechanisms.
- Remote engine integration.
- Engine selection strategies.
- Reliability qualification criteria.
- Operational risk assessment criteria.
- Classification quality thresholds.
- Learning and adaptation mechanisms.
- Reference dataset representation.
- Resource allocation mechanisms.
- Consumption and cost budgets.
- Classification result representation.
- Invalid engine response handling.

The applicable requirements and constraints are defined in:

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

The identification of these features does not impose
a specific artificial intelligence provider,
machine learning framework, language model,
vector database, hardware accelerator or
classification algorithm.

#### 4.6.24. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Classification Configuration | FCT-342 to FCT-351 | 10 |
| Deterministic Analysis | FCT-352 to FCT-359 | 8 |
| Semantic Analysis | FCT-360 to FCT-374 | 15 |
| Classification Production | FCT-375 to FCT-388 | 14 |
| Classification Validation and Control | FCT-389 to FCT-401 | 13 |
| Explainability and Traceability | FCT-402 to FCT-410 | 9 |
| Corrections and Continuous Improvement | FCT-411 to FCT-422 | 12 |
| Artificial Intelligence Engine Management | FCT-423 to FCT-435 | 13 |
| Processing Execution and Monitoring | FCT-436 to FCT-445 | 10 |
| Quality Evaluation | FCT-446 to FCT-455 | 10 |
| **Total** | **FCT-342 to FCT-455** | **114** |

