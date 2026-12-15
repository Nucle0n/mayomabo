# MAYOMABO - DOM-03 - Audit and Diagnosis

[Functional Requirements](../05-functional-requirements.md)

### 4.3. DOM-03 - Audit and Diagnosis

#### 4.3.1. Purpose

This domain transforms information collected during
inventory operations into understandable and actionable
information.

MAYOMABO distinguishes four complementary concepts.

| Concept | Purpose |
| --- | --- |
| Inventory | Identify what the mailbox contains. |
| Audit | Examine how the mailbox is organized. |
| Diagnosis | Identify problems affecting the existing organization. |
| Recommendation | Propose potential improvements. |

These concepts must remain distinct throughout the
analysis process.

An audit or recommendation must not independently result
in modifications to the remote mailbox.

#### 4.3.2. Audit Configuration and Execution

| ID | Feature | Description |
| --- | --- | --- |
| FCT-069 | Global Audit | Analyze the entire available scope of a mailbox. |
| FCT-070 | Targeted Audit | Analyze a subset of messages, folders, labels or categories. |
| FCT-071 | Time-Based Audit | Analyze information corresponding to a specified time period. |
| FCT-072 | Audit Configuration | Select analysis dimensions and criteria. |
| FCT-073 | Reference Inventory Selection | Define the information on which the audit is based. |
| FCT-074 | Prerequisite Verification | Verify the availability, coverage and freshness of the required information. |
| FCT-075 | Audit Monitoring | Display the progress and status of the analysis. |
| FCT-076 | Suspension and Resumption | Suspend and resume an audit whenever possible. |
| FCT-077 | Audit Cancellation | Terminate an analysis without modifying the remote mailbox. |

#### 4.3.3. Structural Audit

| ID | Feature | Description |
| --- | --- | --- |
| FCT-078 | Existing Organization Analysis | Examine the structure of folders, labels and categories. |
| FCT-079 | Hierarchical Analysis | Examine nesting levels and hierarchical relationships. |
| FCT-080 | Empty Category Detection | Identify categories containing no directly associated messages while accounting for their descendants. |
| FCT-081 | Underused Category Detection | Identify categories with low usage according to configurable criteria. |
| FCT-082 | Overloaded Category Detection | Identify categories containing a significant concentration of messages. |
| FCT-083 | Structural Redundancy Detection | Identify potentially redundant categories. |
| FCT-084 | Naming Convention Analysis | Examine the consistency of names and naming conventions. |
| FCT-085 | Multiple Association Analysis | Examine messages simultaneously associated with multiple categories. |
| FCT-086 | Unclassified Message Analysis | Identify messages whose classification does not satisfy the defined criteria. |
| FCT-087 | Existing Filter Analysis | Examine native provider rules when they are accessible. |

#### 4.3.4. Quantitative Audit

| ID | Feature | Description |
| --- | --- | --- |
| FCT-088 | Volume Analysis | Evaluate message counts and their distribution. |
| FCT-089 | Inbox Analysis | Examine inbox volume, composition and evolution when historical information is available. |
| FCT-090 | Read Status Analysis | Examine the distribution of read and unread messages. |
| FCT-091 | Temporal Analysis | Examine message distribution over time. |
| FCT-092 | Sender Analysis | Identify major senders and their communication volumes. |
| FCT-093 | Sender Domain Analysis | Examine message origins by sender domain. |
| FCT-094 | Conversation Analysis | Examine conversation counts, sizes and distribution. |
| FCT-095 | Storage Analysis | Evaluate occupied storage space when the required information is available. |
| FCT-096 | Attachment Analysis | Examine attachment presence, distribution and authorized characteristics. |
| FCT-097 | Concentration Analysis | Identify the main sources of message accumulation. |
| FCT-098 | Recurring Communication Analysis | Identify sources exhibiting recurring communication frequencies or patterns. |

#### 4.3.5. Qualitative and Semantic Audit

| ID | Feature | Description |
| --- | --- | --- |
| FCT-099 | Thematic Analysis | Identify the main subjects and areas of activity represented in the mailbox. |
| FCT-100 | Functional Analysis | Identify different message purposes, such as invoices, orders and notifications. |
| FCT-101 | Contextual Analysis | Examine the context of communications within the limits of authorized information. |
| FCT-102 | Classification Relevance Analysis | Evaluate the correspondence between messages and their existing classifications. |
| FCT-103 | Classification Inconsistency Detection | Identify potentially incorrect or contradictory associations. |
| FCT-104 | Incomplete Classification Detection | Identify messages whose classifications could be enriched. |
| FCT-105 | Emerging Category Identification | Identify groups of messages that may justify the creation of a new category. |
| FCT-106 | Potentially Redundant Message Identification | Detect similar messages without assuming that they are unnecessary. |
| FCT-107 | Potentially Unwanted Communication Identification | Identify communications that may no longer be relevant to the user. |
| FCT-108 | Sampling-Based Analysis | Analyze a sample of messages when exhaustive analysis is not desired or possible. |
| FCT-109 | Analysis Limitation Assessment | Identify uncertainties associated with available information and analysis methods. |

#### 4.3.6. Diagnosis

| ID | Feature | Description |
| --- | --- | --- |
| FCT-110 | Organizational Diagnosis | Identify the main weaknesses of the existing organization. |
| FCT-111 | Overload Diagnosis | Identify factors contributing to mailbox clutter. |
| FCT-112 | Classification Diagnosis | Identify classification consistency, relevance and coverage issues. |
| FCT-113 | Existing Rule Diagnosis | Identify potentially ineffective, redundant or contradictory rules. |
| FCT-114 | Automation Opportunity Identification | Identify recurring operations that may be suitable for automation. |
| FCT-115 | Reorganization Risk Identification | Identify elements requiring particular precautions before modification. |
| FCT-116 | Problem Prioritization | Rank detected problems according to their importance and potential consequences. |
| FCT-117 | Diagnosis Justification | Present the observations and criteria supporting each diagnosis. |
| FCT-118 | Diagnosis Reliability Qualification | Indicate the degree of certainty and limitations of the conclusions reached. |

#### 4.3.7. Recommendations and Improvement Opportunities

| ID | Feature | Description |
| --- | --- | --- |
| FCT-119 | Organizational Recommendations | Propose improvements to the existing organization. |
| FCT-120 | Classification Recommendations | Propose improvements to classification criteria. |
| FCT-121 | Automation Recommendations | Propose operations that may be suitable for automation. |
| FCT-122 | Clutter Reduction Recommendations | Propose methods for reducing mailbox clutter. |
| FCT-123 | Simplification Recommendations | Propose the consolidation or reorganization of existing categories. |
| FCT-124 | Alternative Presentation | Present multiple improvement approaches when relevant. |
| FCT-125 | Potential Benefit Estimation | Evaluate expected improvements when available information permits. |
| FCT-126 | Risk and Limitation Disclosure | Inform the user of consequences and uncertainties associated with recommendations. |
| FCT-127 | Recommendation Prioritization | Prioritize proposed improvements. |
| FCT-128 | Recommendation Management | Enable the user to accept, reject or postpone a recommendation. |

#### 4.3.8. Results and History

| ID | Feature | Description |
| --- | --- | --- |
| FCT-129 | Audit Summary | Present the main observations, conclusions and recommendations. |
| FCT-130 | Detailed Result Exploration | Enable detailed exploration of audit results. |
| FCT-131 | Result Preservation | Preserve authorized results for subsequent consultation. |
| FCT-132 | Audit History | Provide access to previously performed audits. |
| FCT-133 | Audit Comparison | Compare audits performed on compatible scopes. |
| FCT-134 | Change Detection | Identify improvements, deterioration and changes observed between audits. |
| FCT-135 | Recommendation Reassessment | Update recommendations based on new observations. |

#### 4.3.9. Audit Dimensions

MAYOMABO distinguishes four analysis dimensions,
independently of the inventory collection levels
defined within DOM-02.

##### AUD-01 - Structural Audit

Primary question:

How is the mailbox organized?

Analysis may include:

- Folders.
- Labels.
- Hierarchical relationships.
- Message associations.
- Naming conventions.

##### AUD-02 - Quantitative Audit

Primary question:

What are the volumes and distributions?

Analysis may include:

- Message counts.
- Senders.
- Time periods.
- Storage consumption.
- Read statuses.

##### AUD-03 - Qualitative Audit

Primary question:

How relevant and appropriate is the existing organization?

Analysis may include:

- Message subjects and themes.
- Message purposes.
- Communication context.
- Classification consistency.

##### AUD-04 - Longitudinal Audit

Primary question:

How does the mailbox evolve over time?

Analysis may include:

- Comparison of successive mailbox states.
- Identification of trends.
- Evaluation of reorganization results.

##### Compatibility with Inventory Collection Levels

| Audit Dimension | INV-01 | INV-02 | INV-03 | INV-04 |
| --- | --- | --- | --- | --- |
| Structural | Supported | Supported | Supported | Supported |
| Quantitative | Partial | Supported | Supported | Supported |
| Qualitative | Limited | Supported | Enriched | Enriched |
| Longitudinal | Partial | Supported | Supported | Supported |

This matrix is indicative.

Actual feasibility depends on:

- Available information.
- Granted authorizations.
- Provider capabilities.

Longitudinal audits additionally require multiple
comparable reference states.

A higher inventory collection level does not necessarily
guarantee more accurate or more relevant audit results.

#### 4.3.10. Observations, Interpretations and Recommendations

MAYOMABO must distinguish factual observations from
interpretations and recommendations.

##### Factual Observation

A factual observation describes information that can be
directly established from available data.

Example:

A category named Personal contains no directly associated
messages.

##### Interpretation

An interpretation proposes a possible explanation
for an observation.

Example:

The category may be unused, abandoned or used exclusively
as a parent category.

##### Recommendation

A recommendation proposes an action or investigation
based on available observations and interpretations.

Example:

Examine the descendants, associated filters and purpose
of the category before considering its removal.

No modification of the remote mailbox is performed
at this stage.

##### Interpretation Boundaries

MAYOMABO must justify its conclusions using information
that is actually available.

The following assumptions must not be made automatically:

- An empty category is necessarily unnecessary.
- A frequent sender is necessarily unwanted.
- An old message is necessarily unimportant.

The absence of sufficient evidence must be explicitly
reflected in the conclusions.

#### 4.3.11. Diagnosis Qualification

MAYOMABO distinguishes five diagnosis qualification levels.

| ID | Qualification | Description |
| --- | --- | --- |
| DIA-01 | Verified Finding | Observation that can be directly verified using available information. |
| DIA-02 | Supported Conclusion | Conclusion supported by sufficiently consistent evidence. |
| DIA-03 | Plausible Hypothesis | Interpretation supported by partial evidence. |
| DIA-04 | Uncertain Conclusion | Conclusion affected by insufficient or contradictory information. |
| DIA-05 | Not Assessable | The information required to formulate a conclusion is unavailable. |

These qualifications describe the evidential basis
of a diagnosis.

They must not be interpreted as numerical probabilities.

Confidence percentages must not be systematically used
when they are unsupported by reliable statistical
measurements.

##### Reliability and Importance

The reliability of a diagnosis must be distinguished
from its importance.

For example:

- A verified empty category may have no significant
  consequences.

- Significant classification inconsistencies may be
  supported by multiple observations.

- A potential risk of information loss may require
  priority investigation despite substantial uncertainty.

A potentially critical but uncertain risk may justify
priority verification.

It does not independently justify automatic modifications
to the mailbox.

#### 4.3.12. Exhaustive and Sampling-Based Audits

MAYOMABO must be capable of adapting its analysis
to information volumes, available resources and
user preferences.

##### Audit Method Comparison

| Criterion | Exhaustive Audit | Sampling-Based Audit |
| --- | --- | --- |
| Scope | All elements within the defined scope | Selected subset |
| Duration | Potentially significant | Generally shorter |
| Resource Requirements | Generally higher | Generally lower |
| Coverage | Exhaustive if collection and analysis are fully completed | Partial |
| Intended Use | Detailed diagnosis | Exploration, estimation and preparation |
| Limitations | Unavailable information, cost and duration | Selection bias and representativeness |

##### Sampling Methods

Potential sampling methods include:

- Random sampling.
- Time-based sampling.
- Category-based sampling.
- Stratified sampling.
- User-defined targeted selection.

The identification of these methods does not impose
a specific statistical implementation.

##### Sampling Result Requirements

A sampling-based audit must explicitly identify:

- The population under investigation.
- The sample size.
- The selection method.
- Applicable exclusions.
- Representativeness limitations.
- Conditions under which conclusions may be generalized.

Sampling results must not be presented as exhaustive
results.

A non-representative sample must not be used to establish
the overall accuracy of a classification system without
appropriate supporting evidence.

#### 4.3.13. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-069 to FCT-077 | BSN-024, BSN-029, BSN-031, BSN-038, BSN-039, BSN-044, BSN-047 |
| FCT-078 to FCT-087 | BSN-005, BSN-006, BSN-009, BSN-010, BSN-011, BSN-047 |
| FCT-088 to FCT-098 | BSN-001, BSN-002, BSN-044, BSN-045, BSN-046, BSN-050 |
| FCT-099 to FCT-109 | BSN-007, BSN-008, BSN-010, BSN-014, BSN-018, BSN-024, BSN-034, BSN-047 |
| FCT-110 to FCT-118 | BSN-006, BSN-010, BSN-017, BSN-028, BSN-034, BSN-041, BSN-046, BSN-047 |
| FCT-119 to FCT-128 | BSN-003, BSN-005, BSN-006, BSN-011, BSN-016, BSN-017, BSN-028, BSN-029, BSN-036, BSN-041, BSN-049 |
| FCT-129 to FCT-135 | BSN-027, BSN-033, BSN-034, BSN-044, BSN-048, BSN-049, BSN-050 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](../10-traceability.md) document.

#### 4.3.14. Operating Principles

| ID | Principle |
| --- | --- |
| AUD-P01 | An audit must not result in any modification of the remote mailbox. |
| AUD-P02 | Analyses must respect the authorized collection scope and permissions. |
| AUD-P03 | Factual observations must be distinguished from interpretations and recommendations. |
| AUD-P04 | Each diagnosis must be capable of being justified. |
| AUD-P05 | Uncertainties and missing information must be explicitly disclosed. |
| AUD-P06 | Sampling results must not be presented as exhaustive results. |
| AUD-P07 | Indicators and evaluation thresholds must be understandable and, when relevant, configurable. |
| AUD-P08 | Message age, frequency or volume must not independently determine whether messages are unnecessary. |
| AUD-P09 | Recommendations do not constitute execution authorizations. |
| AUD-P10 | Results must be associated with their scope, date and reference information. |
| AUD-P11 | Comparisons must account for differences in scope and analysis methods. |
| AUD-P12 | Analyses must respect the functional characteristics of each provider. |
| AUD-P13 | Confidence indicators must not suggest greater accuracy than has actually been demonstrated. |
| AUD-P14 | Existing classifications must not systematically be considered correct reference classifications. |

#### 4.3.15. Relationships with Other Functional Domains

Audit and diagnosis capabilities interact with several
other functional domains.

| Domain | Relationship |
| --- | --- |
| DOM-02 | Provides inventoried information used as the basis for audits. |
| DOM-04 | Uses audit results to support organizational architecture design. |
| DOM-05 | Uses existing rule diagnoses to support rule improvements. |
| DOM-06 | Provides observations concerning classification relevance and consistency. |
| DOM-07 | Uses identified risks and recommendations to support simulation and planning. |
| DOM-09 | Uses audit results to support organizational maintenance. |
| DOM-12 | Provides analysis results for statistical presentation and reporting. |

These relationships must not result in unnecessary
duplication of feature definitions.

Potential functional overlaps between DOM-03 and DOM-12
must be examined during the final functional catalog audit.

#### 4.3.16. Scope and Implementation Boundaries

The features identified within DOM-03 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope and implementation priorities
are defined in the
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Statistical methods.
- Sampling algorithms.
- Analysis algorithms.
- Evaluation thresholds.
- Performance criteria.

The applicable requirements and constraints are defined in:

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

The identification of these features does not impose
a specific statistical library, artificial intelligence
engine, analysis algorithm or visualization technology.

#### 4.3.17. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Audit Configuration and Execution | FCT-069 to FCT-077 | 9 |
| Structural Audit | FCT-078 to FCT-087 | 10 |
| Quantitative Audit | FCT-088 to FCT-098 | 11 |
| Qualitative and Semantic Audit | FCT-099 to FCT-109 | 11 |
| Diagnosis | FCT-110 to FCT-118 | 9 |
| Recommendations and Improvement Opportunities | FCT-119 to FCT-128 | 10 |
| Results and History | FCT-129 to FCT-135 | 7 |
| **Total** | **FCT-069 to FCT-135** | **67** |

