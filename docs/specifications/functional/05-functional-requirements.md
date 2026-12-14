# MAYOMABO - Functional Requirements

## 1. Document Purpose

This document defines the functional requirements and features
of MAYOMABO.

It establishes the functional reference for subsequent technical
specifications, software architecture design, implementation
and validation.

It describes what the application must accomplish independently
of the technologies selected for its implementation.

## 2. Functional Reference Structure

### 2.1. Reference Elements

| Prefix | Element |
| --- | --- |
| PRB | Problem |
| BSN | User need |
| DOM | Functional domain |
| FCT | Feature |
| REQ-F | Functional requirement |
| REQ-NF | Non-functional requirement |
| RMB | Business rule |
| TST | Validation test |

Functional requirements describe expected application behavior.

Features describe the functional capabilities provided
by the application.

Business rules define the conditions, restrictions and
protections governing these capabilities.

These elements are complementary and must remain traceable.

### 2.2. Identification Principles

Each feature and requirement must have a unique and permanent
identifier within its respective register.

Existing identifiers must not be reassigned or renumbered.

Each feature must belong to a primary functional domain.

A feature may contribute to multiple user needs and interact
with multiple functional domains.

Detailed identification conventions are defined in the
[Reference Register](11-reference-register.md).

### 2.3. Normative Relationships

Functional capabilities remain subject to applicable:

- Business rules.
- Fundamental protections.
- Non-functional requirements.
- User authorizations.
- Provider capabilities and restrictions.
- Technical and regulatory constraints.

The availability of a feature does not constitute
authorization to execute an operation.

### 2.4. Prioritization

Functional requirements and features are prioritized using
the MoSCoW method.

| Priority | Meaning |
| --- | --- |
| M | Must have |
| S | Should have |
| C | Could have |
| W | Won't have within the release under consideration |

Applicable fundamental protections must not be excluded
for prioritization reasons.

Release priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

### 2.5. Traceability

Functional requirements and features must be associated
with relevant user needs, business rules and validation tests.

These relationships may be many-to-many.

Detailed traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

## 3. Functional Domain Overview

| ID | Functional Domain |
| --- | --- |
| DOM-01 | Account and Connection Management |
| DOM-02 | Inventory |
| DOM-03 | Audit and Diagnosis |
| DOM-04 | Classification Architecture |
| DOM-05 | Rule Management |
| DOM-06 | Intelligent Classification |
| DOM-07 | Simulation and Planning |
| DOM-08 | Migration and Reorganization |
| DOM-09 | Continuous Maintenance |
| DOM-10 | Supervision and Authorization |
| DOM-11 | Traceability and Restoration |
| DOM-12 | Statistics and Reporting |
| DOM-13 | Search and Exploration |
| DOM-14 | Configuration and Customization |
| DOM-15 | Security and Confidentiality |
| DOM-16 | Portability and Interoperability |

The responsibilities and boundaries of these domains
are defined in the [Functional Scope](04-functional-scope.md)
document.

## 4. Functional Feature Register

### 4.1. DOM-01 - Account and Connection Management

#### 4.1.1. Purpose

This domain enables MAYOMABO to access email accounts
in a secure, controlled and transparent manner.

It encompasses account management, authorization management,
connection monitoring and adaptation to the capabilities
of supported email service providers.

#### 4.1.2. Account Connection and Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-001 | Account Connection | Enable the user to connect an existing email account. |
| FCT-002 | Account Identification | Identify the connected account and its provider. |
| FCT-003 | Account Overview | Display the accounts registered in MAYOMABO. |
| FCT-004 | Multiple Account Management | Enable the connection of multiple distinct accounts. |
| FCT-005 | Active Account Selection | Select the account on which to work. |
| FCT-006 | Account Customization | Assign a name, description or visual identifier to each account. |
| FCT-007 | Account Disconnection | Terminate the connection between MAYOMABO and an email account. |
| FCT-008 | Account Removal | Remove an account from MAYOMABO without deleting the account at its provider. |

#### 4.1.3. Authorization Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-009 | Authorization Presentation | Inform the user of the requested access permissions and their purpose. |
| FCT-010 | Authorization Overview | Display the authorizations that have actually been granted. |
| FCT-011 | Progressive Authorization | Request additional access permissions only when they become necessary. |
| FCT-012 | Authorization Modification | Enable authorizations to evolve within the limitations imposed by the provider. |
| FCT-013 | Access Revocation | Enable or facilitate the revocation of granted authorizations. |
| FCT-014 | Authorization Verification | Verify that available access permissions allow the intended operations. |

#### 4.1.4. Connection Status and Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-015 | Connection Verification | Verify that the account remains accessible. |
| FCT-016 | Connection Status Overview | Inform the user of the current status of each connection. |
| FCT-017 | Connection Restoration | Enable reconnection of an account whose access has expired or been interrupted. |
| FCT-018 | Connection Error Management | Identify connection issues and guide the user toward their resolution. |
| FCT-019 | Connection History | Provide access to significant events related to connections and authorizations. |

#### 4.1.5. Email Service Provider Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-020 | Provider Selection | Select a supported email service provider. |
| FCT-021 | Capability Identification | Identify the operations supported by the provider. |
| FCT-022 | Functional Adaptation | Adapt available features to the capabilities and authorizations of the account. |
| FCT-023 | Limitation Disclosure | Inform the user of restrictions specific to their provider. |

#### 4.1.6. Authorization Model

MAYOMABO must distinguish between two complementary
levels of authorization.

| Level | Authorization Type | Description |
| --- | --- | --- |
| 1 | Provider Authorizations | Determine what MAYOMABO is technically permitted to do within the email service. |
| 2 | Internal MAYOMABO Authorizations | Determine what the user actually authorizes MAYOMABO to do. |

An intended operation may only be executed when both
authorization levels permit it and all applicable
protection conditions are satisfied.

Provider authorizations establish the external boundaries
within which MAYOMABO may operate.

Internal authorizations may further restrict these boundaries
but must never extend them.

For example, even if an email service provider technically
allows MAYOMABO to move messages to the trash, the application
must abstain from performing this operation if the user
has prohibited it in the application configuration.

The authorization model remains subject to the applicable
fundamental protections defined in the
[Business Rules](06-business-rules.md) document.

#### 4.1.7. Operating Principles

The following operating principles apply to this domain:

1. An email account and a MAYOMABO user account are distinct
   concepts.

2. The data, rules, histories and authorizations associated
   with each account must be capable of being isolated.

3. Connecting an email account does not constitute general
   authorization to perform modifications.

4. Authorizations granted by the provider must be distinguished
   from authorizations defined within MAYOMABO.

5. Disconnecting an account must prevent any new operation
   requiring access to that account.

6. Removing an account from MAYOMABO must not result in any
   modification of the remote mailbox.

7. A feature that is not supported by a provider must not
   be executable through that provider.

#### 4.1.8. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-001 to FCT-003 | BSN-001, BSN-038 |
| FCT-004 to FCT-006 | BSN-039, BSN-052 |
| FCT-007 to FCT-008 | BSN-023, BSN-026, BSN-030 |
| FCT-009 to FCT-014 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-027, BSN-030 |
| FCT-015 to FCT-018 | BSN-020, BSN-021, BSN-038, BSN-042 |
| FCT-019 | BSN-027, BSN-033 |
| FCT-020 to FCT-023 | BSN-038, BSN-041, BSN-051, BSN-055 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

#### 4.1.9. Scope and Implementation Boundaries

The features identified within DOM-01 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope, implementation priorities
and release-specific restrictions are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

Account removal, account disconnection, access revocation
and local data erasure must remain distinct operations.

The applicable local data retention and erasure requirements
are defined in the related business rules and non-functional
requirements.

The identification of these features does not impose
a specific authentication protocol, storage mechanism,
provider integration library or implementation technology.

#### 4.1.10. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Account Connection and Management | FCT-001 to FCT-008 | 8 |
| Authorization Management | FCT-009 to FCT-014 | 6 |
| Connection Status and Monitoring | FCT-015 to FCT-019 | 5 |
| Email Service Provider Management | FCT-020 to FCT-023 | 4 |
| **Total** | **FCT-001 to FCT-023** | **23** |

### 4.2. DOM-02 - Inventory

#### 4.2.1. Purpose

Inventory is one of the foundations of MAYOMABO.

This domain enables the application to catalog mailbox
elements in order to establish a reliable foundation for:

- Mailbox analysis.
- Message classification.
- Organizational architecture design.
- Simulation and planning.
- Migration and reorganization.
- Continuous maintenance.
- Verification and restoration.

Large-scale inventory operations must support interruption
and resumption without requiring the entire process to be
restarted when previously collected data remains valid.

#### 4.2.2. Mailbox Element Inventory

| ID | Feature | Description |
| --- | --- | --- |
| FCT-024 | Message Inventory | Catalog accessible messages within an email account. |
| FCT-025 | Conversation Inventory | Catalog conversations and relationships between messages. |
| FCT-026 | Label Inventory | Catalog existing labels and their characteristics. |
| FCT-027 | Folder Inventory | Catalog folders and their hierarchical organization. |
| FCT-028 | Category Inventory | Catalog native and custom provider categories. |
| FCT-029 | Association Inventory | Identify relationships between messages, folders, categories and labels. |
| FCT-030 | Existing Filter Inventory | Catalog filters and rules already configured at the provider, when supported. |

#### 4.2.3. Information Collection

| ID | Feature | Description |
| --- | --- | --- |
| FCT-031 | Identifier Collection | Individually identify inventoried elements. |
| FCT-032 | Metadata Collection | Collect authorized information associated with messages. |
| FCT-033 | Status Collection | Identify message statuses, including read, unread, archived and important. |
| FCT-034 | Temporal Information Collection | Collect available and relevant dates. |
| FCT-035 | Correspondent Information Collection | Identify authorized sender, recipient and other correspondent information. |
| FCT-036 | Attachment Inventory | Identify the presence and accessible characteristics of attachments without necessarily accessing their content. |
| FCT-037 | Storage Information Collection | Collect available information concerning message sizes and occupied storage space. |
| FCT-038 | Selective Collection | Restrict collection to information that is necessary and authorized by the user. |

#### 4.2.4. Inventory Scope Definition

| ID | Feature | Description |
| --- | --- | --- |
| FCT-039 | Full Inventory | Catalog all accessible and authorized elements within an account. |
| FCT-040 | Partial Inventory | Restrict inventory to a subset of the mailbox. |
| FCT-041 | Time-Based Inventory | Restrict inventory to a specified time period. |
| FCT-042 | Targeted Inventory | Select elements to inventory according to different criteria. |
| FCT-043 | Element Exclusion | Exclude specific folders, labels, messages or categories. |
| FCT-044 | Collection Level Configuration | Define the depth and nature of the information collected. |
| FCT-045 | Scope Estimation | Estimate the number of affected elements before execution whenever possible. |

#### 4.2.5. Inventory Execution and Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-046 | Inventory Initiation | Initiate an inventory operation. |
| FCT-047 | Progress Monitoring | Display inventory progress and the number of inventoried elements. |
| FCT-048 | Remaining Time Estimation | Provide an evolving estimate of the remaining execution time when available information permits. |
| FCT-049 | Inventory Suspension | Temporarily suspend an ongoing inventory operation. |
| FCT-050 | Inventory Resumption | Resume an interrupted operation while preserving previously completed work that remains valid. |
| FCT-051 | Inventory Cancellation | Terminate an inventory operation without modifying the remote mailbox. |
| FCT-052 | Error Management | Identify errors encountered during information collection. |
| FCT-053 | Failed Element Retry | Retry collection of elements whose inventory failed. |
| FCT-054 | Inventory Result Overview | Present a summary of the completed inventory operation. |

#### 4.2.6. Inventory Updates

| ID | Feature | Description |
| --- | --- | --- |
| FCT-055 | Full Inventory Refresh | Perform a new inventory of the mailbox. |
| FCT-056 | Differential Inventory Refresh | Catalog only changes occurring since a known reference state, when supported by the provider. |
| FCT-057 | New Element Detection | Identify newly appearing messages and other elements. |
| FCT-058 | Modification Detection | Identify changes affecting previously inventoried elements. |
| FCT-059 | Missing Element Detection | Identify elements that have become absent or inaccessible without assuming their permanent deletion. |
| FCT-060 | Scheduled Inventory Refresh | Enable automatic inventory updates according to a defined frequency. |
| FCT-061 | Outdated Data Detection | Identify information that may no longer correspond to the actual mailbox state. |

#### 4.2.7. Inventory Integrity and Quality

| ID | Feature | Description |
| --- | --- | --- |
| FCT-062 | Inventory Duplicate Prevention | Prevent the same element from being inventoried multiple times as distinct elements. |
| FCT-063 | Consistency Verification | Identify inconsistencies within inventoried information. |
| FCT-064 | Coverage Verification | Evaluate inventory completeness within the defined scope. |
| FCT-065 | Missing Information Identification | Identify unavailable, incomplete or uncollected information. |
| FCT-066 | Inventory Qualification | Indicate whether an inventory is complete, partial, interrupted or outdated. |
| FCT-067 | Reference State Preservation | Preserve dated inventory states for comparison and verification purposes. |
| FCT-068 | Inventory History | Provide access to previously performed inventory operations. |

#### 4.2.8. Inventory Collection Levels

MAYOMABO distinguishes four collection levels to address
different confidentiality, accuracy and performance needs.

##### INV-01 - Structural

Catalog available structural information, including:

- Folders.
- Labels.
- Categories.
- Identifiers.
- Associations.
- Available counters.

Purpose:

Understand the general organization of the mailbox without
accessing message content.

##### INV-02 - Metadata

Extend structural information with authorized message
metadata, including:

- Subjects.
- Senders.
- Recipients.
- Dates.
- Message statuses.
- Accessible message characteristics.
- Accessible attachment characteristics.

Purpose:

Enable mailbox analysis and message classification without
accessing message bodies.

##### INV-03 - Textual Content

Enable access to message bodies within the limits
authorized by the user.

Purpose:

Enable more advanced semantic understanding of messages.

##### INV-04 - Enriched Content

Enable access to attachment content and other available
supplementary information.

Purpose:

Enable more advanced analysis of documents and complex
communications.

##### Collection Level Comparison

| Information | INV-01 | INV-02 | INV-03 | INV-04 |
| --- | :---: | :---: | :---: | :---: |
| Identifiers | Yes | Yes | Yes | Yes |
| Labels and folders | Yes | Yes | Yes | Yes |
| Associations | Yes | Yes | Yes | Yes |
| Message subjects | No | Yes | Yes | Yes |
| Senders and recipients | No | Yes | Yes | Yes |
| Dates and statuses | No | Yes | Yes | Yes |
| Attachment characteristics | No | Yes | Yes | Yes |
| Message bodies | No | No | Yes | Yes |
| Attachment content | No | No | No | Yes |

##### Collection Level Restrictions

Collection levels represent configurable access ceilings.

They do not require the systematic collection of all
information available within a selected level.

INV-02 is the standard collection level proposed to the
user, subject to their consent.

INV-03 and INV-04 require additional explicit authorization.

Actual information availability remains dependent on:

- User authorizations.
- Provider authorizations.
- Provider capabilities.
- Selected inventory scope.
- Applicable confidentiality requirements.
- Information necessary for the intended purpose.

##### Independent Data Authorizations

The following operations must remain subject to distinct
authorizations:

1. Accessing information.
2. Analyzing information.
3. Retaining information locally.
4. Transmitting information to an external service.

Authorization to access information does not automatically
constitute authorization to analyze, retain or transmit it.

The applicable conditions are defined in the
[Business Rules](06-business-rules.md) document.

#### 4.2.9. Inventory Lifecycle

Inventory operations must support execution monitoring,
suspension, resumption, cancellation and error management.

The functional lifecycle must account for the preservation
of previously completed work and the verification of
collected information.

The execution status of an inventory must be distinguished
from the quality of its results.

##### Inventory Qualification Dimensions

| Dimension | Possible States |
| --- | --- |
| Execution | Pending, running, suspended, completed, canceled, failed |
| Coverage | Complete within the authorized scope, partial, undetermined |
| Freshness | Up to date, potentially outdated, outdated |
| Consistency | Verified, anomalies detected, unverified |

These dimensions must be evaluated independently.

For example:

- A completed inventory may have partial coverage.
- A completed inventory may contain unverified information.
- An inventory that was complete at a given date may
  subsequently become outdated.
- An interrupted inventory may contain valid information
  that can be reused during a subsequent resumption.

A successful execution status must not be interpreted
as evidence of complete, current or consistent results.

#### 4.2.10. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-024 to FCT-030 | BSN-005, BSN-006, BSN-044, BSN-045, BSN-047 |
| FCT-031 to FCT-037 | BSN-007, BSN-012, BSN-013, BSN-014, BSN-045, BSN-046 |
| FCT-038 | BSN-022, BSN-024, BSN-025 |
| FCT-039 to FCT-045 | BSN-001, BSN-024, BSN-029, BSN-030, BSN-039 |
| FCT-046 to FCT-054 | BSN-016, BSN-029, BSN-031, BSN-034, BSN-038, BSN-042 |
| FCT-055 to FCT-061 | BSN-017, BSN-020, BSN-021, BSN-050 |
| FCT-062 to FCT-066 | BSN-010, BSN-026, BSN-034, BSN-044 |
| FCT-067 to FCT-068 | BSN-033, BSN-048, BSN-049, BSN-050 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

#### 4.2.11. Operating Principles

| ID | Principle |
| --- | --- |
| INV-P01 | Inventory must be a non-destructive operation. |
| INV-P02 | Inventory must not modify messages, their statuses or their remote classification. |
| INV-P03 | Only necessary and authorized information may be collected. |
| INV-P04 | Inventory scope must be configurable. |
| INV-P05 | Inventory progress must be capable of being durably preserved. |
| INV-P06 | An interruption must not require the entire inventory to be restarted when previously collected information remains valid. |
| INV-P07 | An incomplete inventory must never be presented as complete. |
| INV-P08 | Inventoried information must be associated with its origin and collection date. |
| INV-P09 | The absence of an element does not, by itself, constitute evidence of its permanent deletion. |
| INV-P10 | Changes occurring during inventory execution must be accounted for during consistency verification. |

##### Concurrent Mailbox Changes

A mailbox may continue to evolve while an inventory
operation is running.

Messages may arrive, be moved or be deleted independently
of MAYOMABO.

Organizational structures and message associations may also
change during collection.

Inventory results must account for these possibilities
when evaluating their coverage, freshness and consistency.

#### 4.2.12. Scope and Implementation Boundaries

The features identified within DOM-02 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope and implementation priorities
are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements, constraints and subsequent technical design:

- Local data retention periods.
- Expected inventory performance.
- Provider-specific capabilities.
- Inventory resumption mechanisms.
- Differential synchronization mechanisms.
- Local persistence mechanisms.
- Resource consumption.

The applicable requirements and constraints are defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not impose
a specific collection algorithm, database technology,
provider integration library or synchronization mechanism.

#### 4.2.13. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Mailbox Element Inventory | FCT-024 to FCT-030 | 7 |
| Information Collection | FCT-031 to FCT-038 | 8 |
| Inventory Scope Definition | FCT-039 to FCT-045 | 7 |
| Inventory Execution and Monitoring | FCT-046 to FCT-054 | 9 |
| Inventory Updates | FCT-055 to FCT-061 | 7 |
| Inventory Integrity and Quality | FCT-062 to FCT-068 | 7 |
| **Total** | **FCT-024 to FCT-068** | **45** |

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
[Traceability](10-traceability.md) document.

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
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Statistical methods.
- Sampling algorithms.
- Analysis algorithms.
- Evaluation thresholds.
- Performance criteria.

The applicable requirements and constraints are defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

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

### 4.4. DOM-04 - Classification Architecture

#### 4.4.1. Purpose

Classification architecture is one of the fundamental
pillars of MAYOMABO.

This domain enables users to design, customize, evaluate
and evolve the organization of their mailboxes independently
of the mechanisms subsequently used to classify messages.

MAYOMABO must support different organizational approaches
without imposing a predefined classification architecture.

The design of an organizational architecture must remain
independent of its deployment to a remote mailbox.

#### 4.4.2. Architecture Creation and Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-136 | Architecture Creation | Create a new classification architecture. |
| FCT-137 | Existing Organization Import | Build an architecture from the current organization of a mailbox. |
| FCT-138 | Template-Based Creation | Use an organizational template as a starting point. |
| FCT-139 | Assisted Architecture Generation | Propose an architecture adapted to audit results and user preferences. |
| FCT-140 | Architecture Duplication | Create an independent copy of an existing architecture. |
| FCT-141 | Architecture Modification | Modify an architecture without immediately modifying the remote mailbox. |
| FCT-142 | Architecture Identification | Assign a name, description and identification information to each architecture. |
| FCT-143 | Architecture Overview | Provide access to available architectures and their characteristics. |
| FCT-144 | Architecture Archiving | Preserve an architecture that is no longer used. |
| FCT-145 | Architecture Deletion | Delete a local architecture subject to applicable dependencies and retention obligations. |
| FCT-146 | Target Architecture Selection | Designate the architecture that the user intends to apply to their mailbox. |

#### 4.4.3. Classification Category Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-147 | Category Creation | Add categories to an architecture. |
| FCT-148 | Category Modification | Modify category characteristics. |
| FCT-149 | Category Renaming | Modify category names without losing their logical identity. |
| FCT-150 | Category Deletion | Remove categories from an architecture under design. |
| FCT-151 | Category Relocation | Modify the position of categories within the organization. |
| FCT-152 | Category Duplication | Duplicate a category and, when requested, its descendants. |
| FCT-153 | Category Merging | Consolidate multiple existing categories. |
| FCT-154 | Category Splitting | Distribute the scope of a category across multiple distinct categories. |
| FCT-155 | Hierarchy Management | Define relationships between parent and child categories. |
| FCT-156 | Visual Organization | Customize ordering, colors and visual identifiers when relevant. |
| FCT-157 | Activation and Deactivation | Activate or deactivate a category without necessarily deleting it. |
| FCT-158 | Category Protection | Identify categories that must not be modified without specific authorization. |

#### 4.4.4. Classification Dimension Definition

| ID | Feature | Description |
| --- | --- | --- |
| FCT-159 | Thematic Classification | Organize messages according to their subject or area of activity. |
| FCT-160 | Functional Classification | Organize messages according to their nature or purpose. |
| FCT-161 | Operational Classification | Organize messages according to associated actions, priorities or follow-up requirements. |
| FCT-162 | Contextual Classification | Organize messages according to specific projects, events or contexts. |
| FCT-163 | Custom Dimensions | Enable users to define their own classification dimensions. |
| FCT-164 | Multidimensional Classification | Enable messages to be associated with multiple complementary dimensions. |
| FCT-165 | Exclusive Classification | Define sets of mutually exclusive categories. |
| FCT-166 | Multiple Classification | Allow multiple categories within the same dimension. |
| FCT-167 | Cross-Cutting Category Management | Define categories applicable independently of the primary subject of a message. |
| FCT-168 | Undetermined Classification Management | Provide categories for messages whose classification remains uncertain. |

#### 4.4.5. Classification Dictionary

| ID | Feature | Description |
| --- | --- | --- |
| FCT-169 | Category Definition | Precisely describe the meaning and purpose of each category. |
| FCT-170 | Inclusion Criteria Definition | Describe the conditions under which a message may be associated with a category. |
| FCT-171 | Exclusion Criteria Definition | Describe situations in which a category must not be assigned. |
| FCT-172 | Example Management | Associate representative examples with categories. |
| FCT-173 | Counterexample Management | Document situations that may lead to classification errors. |
| FCT-174 | Synonym Management | Define equivalent or related terms associated with categories. |
| FCT-175 | Semantic Boundary Definition | Clarify differences between categories with similar meanings. |
| FCT-176 | Relationship Definition | Describe complementary, dependency or exclusion relationships between categories. |
| FCT-177 | Dictionary Overview | Provide access to definitions and criteria associated with an architecture. |
| FCT-178 | Assisted Dictionary Authoring | Propose definitions, criteria and examples adapted to the architecture. |

#### 4.4.6. Architecture Constraints and Consistency

| ID | Feature | Description |
| --- | --- | --- |
| FCT-179 | Association Constraint Definition | Define permitted and prohibited combinations of categories. |
| FCT-180 | Cardinality Definition | Define the minimum or maximum number of categories assignable within a dimension. |
| FCT-181 | Hierarchical Inheritance Management | Define whether assigning a child category implies assigning its parent categories. |
| FCT-182 | Conflict Detection | Identify contradictory constraints. |
| FCT-183 | Redundancy Detection | Identify categories whose definitions or purposes overlap. |
| FCT-184 | Ambiguity Detection | Identify insufficiently differentiated categories. |
| FCT-185 | Hierarchy Verification | Detect invalid, inconsistent or circular relationships. |
| FCT-186 | Definition Verification | Identify categories whose documentation is missing or insufficient. |
| FCT-187 | Overall Consistency Validation | Verify that an architecture complies with its own constraints. |
| FCT-188 | Assisted Anomaly Resolution | Propose corrections to detected problems. |

#### 4.4.7. Provider Compatibility

| ID | Feature | Description |
| --- | --- | --- |
| FCT-189 | Label Mapping | Associate logical categories with provider labels. |
| FCT-190 | Folder Mapping | Associate logical categories with provider folders. |
| FCT-191 | Native Category Mapping | Use available native classification mechanisms. |
| FCT-192 | Compatibility Verification | Verify whether an architecture can be represented by a given provider. |
| FCT-193 | Limitation Detection | Identify architecture characteristics that are not supported. |
| FCT-194 | Adaptation Proposals | Propose alternative representations when limitations exist. |
| FCT-195 | Remote Representation Preview | Present how the organization could appear within the provider environment. |
| FCT-196 | Existing Mapping Management | Identify logical categories corresponding to elements already present in the mailbox. |

#### 4.4.8. Architecture Evaluation and Comparison

| ID | Feature | Description |
| --- | --- | --- |
| FCT-197 | Structural Evaluation | Evaluate architecture depth, complexity and consistency. |
| FCT-198 | Coverage Evaluation | Evaluate the ability of an architecture to represent identified message types. |
| FCT-199 | Maintainability Evaluation | Identify characteristics that may facilitate or complicate organizational maintenance. |
| FCT-200 | Architecture Comparison | Compare multiple proposals according to explicit criteria. |
| FCT-201 | Advantages and Disadvantages Presentation | Present the strengths, weaknesses and trade-offs of each architecture. |
| FCT-202 | Sampling-Based Evaluation | Evaluate an architecture using a representative or targeted set of messages. |
| FCT-203 | Architecture Recommendation | Recommend an architecture adapted to user objectives and preferences. |

#### 4.4.9. Version and Evolution Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-204 | Architecture Versioning | Preserve different versions of an architecture. |
| FCT-205 | Modification History | Provide access to modifications made across versions. |
| FCT-206 | Version Comparison | Identify additions, removals and modifications between two versions. |
| FCT-207 | Evolution Documentation | Associate descriptions and justifications with changes. |
| FCT-208 | Version Restoration | Restore a previous version of the logical architecture. |
| FCT-209 | Cross-Version Mapping Management | Identify relationships between previous and new categories. |
| FCT-210 | Affected Dependency Identification | Identify rules, configurations and classifications that may be affected by an architectural change. |
| FCT-211 | Transition Preparation | Prepare the transition from one architecture version to another. |
| FCT-212 | Version Validation | Approve a version intended to serve as a reference for future operations. |

#### 4.4.10. Templates and Reuse

| ID | Feature | Description |
| --- | --- | --- |
| FCT-213 | Template Library | Provide access to available organizational templates. |
| FCT-214 | Template Customization | Adapt a template to user needs. |
| FCT-215 | Custom Template Creation | Transform an architecture into a reusable template. |
| FCT-216 | Architecture Import | Import an architecture from a compatible representation. |
| FCT-217 | Architecture Export | Export an architecture and its associated definitions. |
| FCT-218 | Cross-Account Reuse | Reuse or adapt an architecture across multiple email accounts. |
| FCT-219 | Imported Architecture Verification | Verify the integrity, consistency and compatibility of imported architectures before use. |

#### 4.4.11. Conceptual Classification Model

MAYOMABO distinguishes four fundamental concepts.

| Concept | Definition | Example |
| --- | --- | --- |
| Architecture | Set of categories, dimensions, definitions and constraints constituting an organization. | B+ v1.1 |
| Dimension | Axis according to which a message may be classified. | Thematic classification |
| Logical Category | Classification element defined independently of an email service provider. | Digital / Computing and Hardware |
| Remote Representation | Concrete element used to represent a logical category within a provider environment. | Gmail label |

These concepts must remain distinct.

A logical category may be represented by:

- A provider label.
- A provider folder.
- A native provider category.
- Information retained exclusively within MAYOMABO,
  when necessary.

Available representations depend on provider capabilities.

This conceptual separation prevents the classification
architecture from being structurally dependent on the
organizational model of a specific email service provider.

#### 4.4.12. Classification Dimensions

MAYOMABO defines six predefined dimension types.

Users may additionally define custom dimensions.

| ID | Dimension | Associated Question | Example |
| --- | --- | --- | --- |
| DIM-01 | Thematic | What is the message about? | Computing |
| DIM-02 | Functional | What is its nature or purpose? | Invoice |
| DIM-03 | Operational | What needs to be done? | To Process |
| DIM-04 | Contextual | To which context does it belong? | MAYOMABO Project |
| DIM-05 | Cross-Cutting | What particular characteristic does it exhibit? | Security |
| DIM-06 | Internal Administrative | What processing does it require within MAYOMABO? | Uncertain Classification |

These dimensions represent available organizational
possibilities rather than an imposed structure.

##### Multidimensional Classification Example

Consider a fictional message concerning an invoice
for computer hardware.

| Dimension | Potential Classification |
| --- | --- |
| Thematic | Digital / Computing and Hardware |
| Functional | Documents / Invoices |
| Contextual | MAYOMABO Project |
| Operational | Follow-Up and Actions / To Process |

Contextual and operational classifications must only be
assigned when sufficient information supports them.

A single message may therefore be retrieved through
multiple complementary classification axes without
requiring the creation of multiple copies of the message.

#### 4.4.13. Organizational Models

MAYOMABO must not impose a single organizational philosophy.

Four organizational model families are identified.

##### MOD-01 - Linear Organization

Organization based on simple categories without
hierarchical relationships.

Example:

- Computing
- Education
- Finance
- Personal

##### MOD-02 - Hierarchical Organization

Organization based on categories arranged across
multiple hierarchical levels.

Example:

- Digital
  - Computing
    - Hardware
    - Software
- Finance
  - Banking
  - Insurance

##### MOD-03 - Multidimensional Organization

Organization based on multiple independent
classification axes.

Example:

- Thematic dimension.
- Functional dimension.
- Operational dimension.
- Contextual dimension.

A message may be classified simultaneously according
to multiple complementary dimensions.

##### MOD-04 - Hybrid Organization

Organization combining multiple classification dimensions
and hierarchical structures.

The B+ architecture developed during the initial Gmail
experiment is an example of a hybrid organization.

##### Organizational Model Boundaries

These models represent organizational families.

They do not necessarily constitute four distinct
technical mechanisms.

Users must remain free to select, combine and customize
organizational approaches according to their needs.

#### 4.4.14. Classification Dictionary Model

Each logical category must be capable of being associated
with a sufficiently precise definition to support
understanding by both users and classification mechanisms.

A classification dictionary may include:

- Category name.
- Associated dimension.
- Definition.
- Inclusion criteria.
- Exclusion criteria.
- Representative examples.
- Counterexamples.
- Synonyms and related terms.
- Semantic boundaries.
- Relationships with other categories.

##### Illustrative Category Definition

Category:

Documents / Invoices

Dimension:

Functional.

Definition:

Identifiable documents constituting an invoice relating
to goods or services.

Inclusion criteria:

- Identified purchase invoices.
- Identified service invoices.
- Identified subscription invoices.

Exclusion criteria:

- Quotations.
- Order confirmations.
- Payment requests.
- Availability notifications that do not establish
  the presence of an invoice.

Representative examples:

- A monthly telecommunications invoice attached
  to a message.
- A purchase invoice explicitly identifiable within
  a message.

Counterexamples:

- Your order has been shipped.
- Your next invoice will be available in a few days.

Related categories:

- Documents / Payment Receipts.
- Documents / Contracts.
- Communications and Information / Notifications.

##### Dictionary and Classification Rule Separation

The classification dictionary describes what a category
means.

Classification rules describe how messages eligible for
association with that category are identified.

The business definition of a category must remain
independent of any particular detection method.

Classification rule management is defined within DOM-05.

#### 4.4.15. Configurable Classification Constraints

MAYOMABO must enable users to define constraints specific
to each classification architecture.

These constraints must not rely on universal assumptions
about how a mailbox should be organized.

##### Cardinalities

A cardinality defines how many categories may be assigned
to a message within a given classification dimension.

Cardinalities must support configurable minimum and
maximum values.

Examples:

| Cardinality | Meaning |
| --- | --- |
| (0, 1) | No category or one category may be assigned. |
| (1, 1) | Exactly one category must be assigned. |
| (0, n) | No category or multiple categories may be assigned. |
| (1, n) | At least one category must be assigned. |

For example, a thematic dimension configured with a
cardinality of (0, 1) allows a message to remain
unclassified or to receive one thematic category.

Assigning multiple directly selected thematic categories
would violate that configured constraint.

A distinction must be maintained between:

- Directly assigned categories.
- Categories resulting from hierarchical inheritance.

Cardinality verification must account for this distinction.

The absence of sufficient classification evidence must
not result in an unjustified assignment solely to satisfy
a minimum cardinality.

##### Hierarchical Inheritance

Hierarchical inheritance determines whether assigning
a child category implies assigning its parent categories.

Consider the following hierarchy:

- Digital
  - Computing
    - Hardware

Without hierarchical inheritance:

- Hardware is directly assigned.

With hierarchical inheritance:

- Hardware is directly assigned.
- Computing is inherited.
- Digital is inherited.

The B+ v1.1 architecture developed during the initial
Gmail experiment uses parent category assignment.

MAYOMABO must nevertheless support alternative
inheritance configurations.

Logical inheritance must remain distinguishable from
the actual associations deployed to the provider.

##### Category Relationships

| Relationship | Description | Example |
| --- | --- | --- |
| Complementarity | Two categories may be assigned simultaneously. | Computing and Invoices |
| Exclusion | Two categories may not be assigned simultaneously within a defined context. | To Process and Processing Completed |
| Dependency | Assigning a category requires assigning another category. | Hardware and Computing when inheritance is enabled |
| Preference | A category should be preferred under specified circumstances. | A specific category rather than a generic category |

Relationships must be defined according to the selected
architecture.

Architecture verification must identify invalid,
contradictory or circular constraints.

#### 4.4.16. Architecture Lifecycle

Architecture design must remain independent of its
effective application to a remote mailbox.

The following lifecycle describes the principal
functional stages.

| Stage | Name | Purpose |
| --- | --- | --- |
| 1 | Creation or Import | Establish a working architecture. |
| 2 | Customization | Modify categories, dimensions and definitions. |
| 3 | Verification | Perform consistency and compatibility checks. |
| 4 | Evaluation | Assess relevance and compare alternatives. |
| 5 | Validation | Approve a reference version. |
| 6 | Simulation | Prepare intended mailbox modifications. |
| 7 | Authorized Deployment | Apply approved and authorized operations. |
| 8 | Maintenance and Evolution | Use the architecture and prepare future versions. |

Simulation and deployment belong primarily to DOM-07
and DOM-08 respectively.

They are included here to illustrate the complete
architecture lifecycle.

Architecture validation does not constitute
deployment authorization.

##### Architecture Statuses

| Status | Description |
| --- | --- |
| Draft | Architecture under design. |
| Pending Verification | Architecture requiring verification. |
| Validated | Version approved as a reference. |
| Partially Deployed | Some intended modifications have been applied. |
| Deployed | The target organization has been applied and verified within the intended scope. |
| Archived | Architecture retained but no longer intended for use. |

The design status of an architecture version and its
deployment status must be tracked separately.

For example, the same validated architecture version
may be deployed to one account and remain undeployed
on another account.

A validated architecture must not be presented as
deployed solely because its design has been approved.

#### 4.4.17. Architecture Versioning

Versioning must enable organizational evolution without
losing the history of previous decisions.

##### Historical Reference Example

The initial Gmail experiment included several
organizational alternatives and subsequent revisions.

| Architecture | Description |
| --- | --- |
| A | Initial organizational approach. |
| B | Alternative organizational approach. |
| B+ v1.0 | Selected and enriched hybrid architecture. |
| B+ v1.1 | Revised architecture incorporating seven adjustments to classification principles. |

B+ v1.1 constituted the reference architecture of
the initial experiment.

Architectures A and B represented alternatives rather
than successive versions of the same architecture.

This historical example does not impose B+ v1.1 as
a default architecture for MAYOMABO users.

##### Versioning Principles

The following principles apply to architecture versioning:

1. A validated version must remain accessible in its
   original reference state.

2. Modifying a validated version must result in the
   creation of a new version.

3. Rules and classifications must be capable of being
   associated with the architecture version used.

4. Simulations must be associated with a precisely
   identified architecture version.

5. Restoring an architecture version must not automatically
   modify the remote mailbox.

6. Relationships between previous and new categories
   must be preserved.

The architecture version numbering system remains
subject to subsequent specification.

Architecture version identifiers must remain distinct
from application release version identifiers.

#### 4.4.18. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-136 to FCT-146 | BSN-005, BSN-006, BSN-009, BSN-029, BSN-036, BSN-037, BSN-039 |
| FCT-147 to FCT-158 | BSN-005, BSN-009, BSN-011, BSN-026, BSN-030, BSN-036, BSN-039 |
| FCT-159 to FCT-168 | BSN-007, BSN-008, BSN-010, BSN-014, BSN-015, BSN-018, BSN-036 |
| FCT-169 to FCT-178 | BSN-007, BSN-010, BSN-018, BSN-019, BSN-035, BSN-041, BSN-042 |
| FCT-179 to FCT-188 | BSN-005, BSN-008, BSN-010, BSN-034, BSN-039, BSN-047 |
| FCT-189 to FCT-196 | BSN-009, BSN-026, BSN-028, BSN-041, BSN-051, BSN-053, BSN-055 |
| FCT-197 to FCT-203 | BSN-006, BSN-028, BSN-036, BSN-041, BSN-047, BSN-049 |
| FCT-204 to FCT-212 | BSN-009, BSN-026, BSN-028, BSN-032, BSN-033, BSN-034, BSN-048, BSN-050 |
| FCT-213 to FCT-219 | BSN-036, BSN-037, BSN-038, BSN-042, BSN-052, BSN-053, BSN-054, BSN-055 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

#### 4.4.19. Operating Principles

| ID | Principle |
| --- | --- |
| ARC-P01 | No classification architecture must be imposed on the user. |
| ARC-P02 | Logical categories must be distinguished from their representation within provider environments. |
| ARC-P03 | Multiple architectures must be capable of coexisting without interfering with one another. |
| ARC-P04 | Architecture design and modification must not modify the remote mailbox. |
| ARC-P05 | Architecture validation does not constitute deployment authorization. |
| ARC-P06 | Classification dimensions and constraints must be configurable. |
| ARC-P07 | Categories must be capable of being defined independently of their detection mechanisms. |
| ARC-P08 | Provider incompatibilities must be explicitly disclosed. |
| ARC-P09 | Adaptation to a provider must not result in silent loss of classification information. |
| ARC-P10 | Structural modifications must be capable of being evaluated before application. |
| ARC-P11 | Validated versions must be preserved in their reference state. |
| ARC-P12 | Dependencies affected by a modification must be identifiable. |
| ARC-P13 | Logical architecture restoration must be distinguished from mailbox restoration. |
| ARC-P14 | Proposed templates must remain optional and customizable. |
| ARC-P15 | Imported architectures must be verified before use. |
| ARC-P16 | Deleting a logical category must not automatically result in the deletion of a remote label, folder or message. |

#### 4.4.20. Relationships with Other Functional Domains

Classification architecture interacts with several
other functional domains.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, provider capabilities and applicable authorizations. |
| DOM-02 | Provides information concerning existing organizational structures and message associations. |
| DOM-03 | Provides audit results, diagnoses and organizational recommendations. |
| DOM-05 | Defines rules used to identify messages eligible for association with logical categories. |
| DOM-06 | Uses architecture definitions and constraints to produce classification proposals. |
| DOM-07 | Evaluates intended architecture deployment and modification operations before execution. |
| DOM-08 | Performs authorized deployment and organizational migration operations. |
| DOM-09 | Supports maintenance and evolution of deployed organizational structures. |
| DOM-10 | Controls validation and authorization of applicable operations. |
| DOM-11 | Supports traceability, reference state preservation and restoration. |
| DOM-12 | Provides statistical indicators and reports supporting architecture evaluation. |
| DOM-14 | Provides configuration and customization mechanisms. |
| DOM-15 | Establishes applicable security and confidentiality protections. |
| DOM-16 | Supports architecture portability, import, export and cross-provider reuse. |

These relationships must not result in unnecessary
duplication of feature definitions.

#### 4.4.21. Scope and Implementation Boundaries

The features identified within DOM-04 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope and implementation priorities
are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Internal architecture representation.
- Category identity management.
- Hierarchy representation.
- Constraint representation and evaluation.
- Architecture version numbering.
- Provider mapping mechanisms.
- Import and export formats.
- Architecture evaluation methods.
- Architecture comparison methods.

The applicable requirements and constraints are defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not impose
a specific database model, serialization format,
hierarchy implementation, artificial intelligence
engine or constraint evaluation algorithm.

#### 4.4.22. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Architecture Creation and Management | FCT-136 to FCT-146 | 11 |
| Classification Category Management | FCT-147 to FCT-158 | 12 |
| Classification Dimension Definition | FCT-159 to FCT-168 | 10 |
| Classification Dictionary | FCT-169 to FCT-178 | 10 |
| Architecture Constraints and Consistency | FCT-179 to FCT-188 | 10 |
| Provider Compatibility | FCT-189 to FCT-196 | 8 |
| Architecture Evaluation and Comparison | FCT-197 to FCT-203 | 7 |
| Version and Evolution Management | FCT-204 to FCT-212 | 9 |
| Templates and Reuse | FCT-213 to FCT-219 | 7 |
| **Total** | **FCT-136 to FCT-219** | **84** |

### 4.5. DOM-05 - Rule Management

#### 4.5.1. Purpose

This domain enables MAYOMABO to define, organize, test,
apply and maintain rules governing message processing.

It establishes the relationship between the organization
desired by the user and the operations that MAYOMABO
may perform.

Three complementary functional domains must be distinguished.

| Domain | Primary Question | Responsibility |
| --- | --- | --- |
| DOM-04 | How should the mailbox be organized? | Definition of categories, their meanings and relationships. |
| DOM-05 | Under which conditions should messages be processed? | Definition of criteria, decisions, actions and exceptions. |
| DOM-06 | How should the appropriate processing of each message be determined? | Evaluation of rules, available information and semantic analysis mechanisms. |

Rules must not be restricted to classification.

They may also govern:

- Message organization.
- Archiving.
- Moving messages to the trash.
- Message protection.
- Processing exclusions.
- Follow-up and prioritization.
- Maintenance operations.

All rule-based operations remain subject to applicable
fundamental protections and authorizations.

#### 4.5.2. Rule Creation and Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-220 | Rule Creation | Create a new processing rule. |
| FCT-221 | Rule Modification | Modify the conditions, actions and parameters of a rule. |
| FCT-222 | Rule Duplication | Create a new rule from an existing rule. |
| FCT-223 | Rule Deletion | Delete a rule subject to applicable dependencies and retention obligations. |
| FCT-224 | Rule Identification | Assign a name, description and identifier to each rule. |
| FCT-225 | Rule Overview | Provide access to available rules and their characteristics. |
| FCT-226 | Rule Search and Filtering | Find rules according to different criteria. |
| FCT-227 | Rule Activation | Make a rule available for use within its authorized scope. |
| FCT-228 | Rule Deactivation | Suspend the use of a rule without deleting its definition. |
| FCT-229 | Rule Archiving | Preserve a rule that is no longer used. |
| FCT-230 | Rule Grouping | Organize rules into coherent groups. |
| FCT-231 | Template-Based Rule Creation | Use a predefined rule as a starting point. |
| FCT-232 | Assisted Rule Creation | Propose a rule based on observations, examples or user instructions. |

#### 4.5.3. Condition Definition

| ID | Feature | Description |
| --- | --- | --- |
| FCT-233 | Sender Conditions | Define criteria concerning sender addresses and identities. |
| FCT-234 | Recipient Conditions | Define criteria concerning accessible direct or indirect recipients. |
| FCT-235 | Domain Conditions | Identify messages according to sender or recipient domains. |
| FCT-236 | Subject Conditions | Define criteria concerning message subjects. |
| FCT-237 | Content Conditions | Define criteria concerning message bodies when access is authorized. |
| FCT-238 | Attachment Conditions | Use attachment presence, type, size or authorized content. |
| FCT-239 | Temporal Conditions | Define criteria concerning dates, message age or time periods. |
| FCT-240 | Status Conditions | Use read, importance, archive or other available statuses. |
| FCT-241 | Classification Conditions | Use existing or proposed categories, folders and labels. |
| FCT-242 | Conversation Conditions | Use conversation characteristics and context. |
| FCT-243 | Size Conditions | Define criteria concerning message sizes. |
| FCT-244 | Frequency Conditions | Use observed communication frequencies and patterns. |
| FCT-245 | Semantic Conditions | Define criteria concerning the meaning, nature or intent of a message. |
| FCT-246 | Previous Processing Conditions | Use previously performed decisions and operations. |
| FCT-247 | Reliability Conditions | Use the reliability qualification of a classification or analysis. |
| FCT-248 | Risk Conditions | Use identified risks before authorizing processing. |

#### 4.5.4. Conditional Expression Construction

| ID | Feature | Description |
| --- | --- | --- |
| FCT-249 | Exact Comparison | Verify an exact match with a defined value. |
| FCT-250 | Partial Matching | Verify the presence of a term or sequence. |
| FCT-251 | Numerical and Temporal Comparisons | Compare values, dates, durations and intervals. |
| FCT-252 | Set Membership Matching | Verify membership in a defined set of values. |
| FCT-253 | Pattern Matching | Define advanced pattern recognition criteria. |
| FCT-254 | Case Sensitivity Management | Configure whether uppercase and lowercase differences are considered. |
| FCT-255 | Logical Conjunction | Combine multiple conditions that must be satisfied simultaneously (AND). |
| FCT-256 | Logical Disjunction | Combine multiple alternative conditions (OR). |
| FCT-257 | Logical Negation | Invert the result of a condition (NOT). |
| FCT-258 | Condition Nesting | Construct expressions containing multiple groups of conditions. |
| FCT-259 | Missing Value Management | Define the expected behavior when information is unavailable. |
| FCT-260 | Expression Verification | Detect invalid or inconsistent expressions. |

#### 4.5.5. Action Definition

| ID | Feature | Description |
| --- | --- | --- |
| FCT-261 | Category Assignment | Associate one or more categories with a message. |
| FCT-262 | Category Removal | Remove specific classification associations. |
| FCT-263 | Message Relocation | Move messages when supported by the provider. |
| FCT-264 | Message Archiving | Define a message archiving action. |
| FCT-265 | Inbox Restoration | Define an action returning messages to the inbox. |
| FCT-266 | Status Modification | Define explicitly authorized status changes. |
| FCT-267 | Move to Trash | Define an action moving messages to the trash subject to applicable protection rules. |
| FCT-268 | Message Protection | Prevent specific operations on affected messages. |
| FCT-269 | Processing Exclusion | Exclude messages from specific analyses or operations. |
| FCT-270 | Flagging for Verification | Identify messages requiring human intervention. |
| FCT-271 | Priority Assignment | Define a processing priority. |
| FCT-272 | Follow-Up Action Identification | Identify messages requiring particular attention or action. |
| FCT-273 | Notification Triggering | Define notifications triggered when specified conditions are satisfied. |
| FCT-274 | Action Combination | Associate multiple compatible actions with a single rule. |
| FCT-275 | Action Ordering | Define action order when it influences the result. |
| FCT-276 | Processing Termination | Prevent the evaluation of specified subsequent rules within a defined scope. |

Defining an action within a rule does not independently
constitute authorization to execute that action.

#### 4.5.6. Application Scopes and Contexts

| ID | Feature | Description |
| --- | --- | --- |
| FCT-277 | Global Rules | Define rules reusable across multiple compatible accounts. |
| FCT-278 | Account-Specific Rules | Restrict a rule to a specified account. |
| FCT-279 | Architecture-Specific Rules | Associate a rule with a classification architecture. |
| FCT-280 | Version-Specific Rules | Associate a rule with a specified architecture version. |
| FCT-281 | Provider-Specific Rules | Define rules using provider-specific characteristics. |
| FCT-282 | Message Scope | Restrict rule application to a defined set of messages. |
| FCT-283 | Temporal Scope | Restrict rule validity or application over time. |
| FCT-284 | Migration Context | Define rules specific to historical reorganization. |
| FCT-285 | Maintenance Context | Define rules specific to continuous processing. |
| FCT-286 | Exception Management | Define situations in which a rule must not apply. |
| FCT-287 | Autonomy Configuration | Associate a rule with an autonomy level compatible with general authorizations. |
| FCT-288 | Trigger Conditions | Define the circumstances under which a rule must be evaluated. |

#### 4.5.7. Priorities, Conflicts and Dependencies

| ID | Feature | Description |
| --- | --- | --- |
| FCT-289 | Priority Definition | Define the relative priority of rules. |
| FCT-290 | Rule Ordering | Define rule evaluation order when necessary. |
| FCT-291 | Dependency Management | Identify rules depending on other rules or results. |
| FCT-292 | Circular Dependency Detection | Identify processing sequences that may generate cycles. |
| FCT-293 | Conflict Detection | Identify rules that may produce incompatible decisions. |
| FCT-294 | Redundancy Detection | Identify rules producing equivalent results. |
| FCT-295 | Overlap Detection | Identify rules that may apply to the same messages. |
| FCT-296 | Unreachable Rule Detection | Identify rules whose conditions or priorities prevent their application. |
| FCT-297 | Repetitive Action Detection | Identify processing that may unnecessarily repeat an operation. |
| FCT-298 | Conflict Resolution Configuration | Define authorized conflict resolution strategies. |
| FCT-299 | Assisted Resolution | Propose corrections to detected conflicts and inconsistencies. |
| FCT-300 | Unresolved Conflict Reporting | Identify situations requiring a human decision. |

#### 4.5.8. Verification, Testing and Validation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-301 | Rule Validity Verification | Verify rule structure and parameters. |
| FCT-302 | Dependency Verification | Verify the existence of referenced categories, architectures and other elements. |
| FCT-303 | Required Authorization Verification | Identify the access permissions required to evaluate and apply a rule. |
| FCT-304 | Compatibility Verification | Verify compatibility with the relevant provider and account. |
| FCT-305 | Single-Message Testing | Evaluate a rule on a specified message without executing its remote actions. |
| FCT-306 | Sample-Based Testing | Evaluate a rule on multiple selected messages. |
| FCT-307 | Synthetic Data Testing | Evaluate a rule without using real messages. |
| FCT-308 | Rule Set Testing | Evaluate interactions between multiple rules. |
| FCT-309 | Match Preview | Identify messages satisfying the conditions of a rule. |
| FCT-310 | Action Preview | Present the actions that a rule would propose. |
| FCT-311 | Expected Result Comparison | Compare obtained results with reference results. |
| FCT-312 | False Positive Identification | Identify incorrectly selected messages when a reference exists. |
| FCT-313 | False Negative Identification | Identify incorrectly ignored messages when a reference exists. |
| FCT-314 | Test Result Preservation | Preserve authorized test results and their context. |
| FCT-315 | Rule Validation | Approve a rule version intended for use. |
| FCT-316 | Rule Set Validation | Approve a coherent set of rules. |

#### 4.5.9. Rule Monitoring and Improvement

| ID | Feature | Description |
| --- | --- | --- |
| FCT-317 | Usage Statistics | Provide information about rule evaluation and application frequencies. |
| FCT-318 | Match History | Provide access to matches identified during processing. |
| FCT-319 | Decision History | Provide access to decisions produced by rules. |
| FCT-320 | Result Explanation | Identify the conditions that led to a decision. |
| FCT-321 | Unused Rule Identification | Identify rules that produced no matches during a defined period. |
| FCT-322 | Problematic Rule Identification | Identify rules frequently associated with errors, conflicts or corrections. |
| FCT-323 | Relevance Change Detection | Identify rules whose results change significantly over time. |
| FCT-324 | User Correction Integration | Use user corrections as information supporting improvement. |
| FCT-325 | Improvement Recommendations | Propose modifications to existing rules. |
| FCT-326 | New Rule Proposals | Identify recurring processing that may justify the creation of a rule. |
| FCT-327 | Periodic Reassessment | Enable regular verification of rule relevance. |
| FCT-328 | Preventive Suspension | Suspend a rule presenting a significant problem according to an authorized policy. |

#### 4.5.10. Versioning and Reuse

| ID | Feature | Description |
| --- | --- | --- |
| FCT-329 | Rule Versioning | Preserve different versions of a rule. |
| FCT-330 | Modification History | Provide access to changes made to rules. |
| FCT-331 | Version Comparison | Identify differences between multiple versions. |
| FCT-332 | Modification Documentation | Associate descriptions and justifications with changes. |
| FCT-333 | Version Restoration | Restore a previous rule version without automatically modifying the mailbox. |
| FCT-334 | Rule Set Versioning | Identify versions of rule sets used together. |
| FCT-335 | Rule Library | Provide access to predefined and reusable rules. |
| FCT-336 | Rule Import | Import rules from a compatible representation. |
| FCT-337 | Rule Export | Export authorized rule definitions and parameters. |
| FCT-338 | Cross-Account Reuse | Reuse or adapt rules across multiple accounts. |
| FCT-339 | Native Filter Import | Convert existing provider filters into MAYOMABO rules whenever possible. |
| FCT-340 | Native Filter Export | Prepare the conversion of compatible rules into provider filters. |
| FCT-341 | Imported Rule Verification | Verify the integrity, consistency, dependencies and risks of imported rules before use. |

#### 4.5.11. Conceptual Rule Model

A rule is defined around eight principal components.

| Component | Associated Question |
| --- | --- |
| Identification | Which rule is this? |
| Scope | To which elements may it apply? |
| Trigger | When must it be evaluated? |
| Conditions | Which criteria must be satisfied? |
| Exceptions | Under which circumstances must it be ignored? |
| Actions | Which processing must it propose? |
| Priority | How does it interact with other rules? |
| Authorizations | Under which conditions may its actions be executed? |

These components describe the functional structure
of a rule independently of its technical representation.

##### Illustrative Rule

The following example is inspired by the initial
Gmail experiment.

Rule:

Invoice Availability Notification.

Scope:

- Personal Gmail account.
- B+ v1.1 classification architecture.

Conditions:

- The sender domain matches free-mobile.fr.
- The subject indicates that an invoice is available.
- Both conditions must be satisfied.

Exceptions:

- Messages reporting a payment incident.
- Messages requiring urgent action.

Proposed classifications:

- Digital / Telecommunications and Internet.
- Communications and Information / Notifications.

Autonomy:

N2 - Assisted.

Restrictions:

- No archiving.
- No moving messages to the trash.
- No read status modification.

An invoice availability notification must not automatically
receive the Documents / Invoices classification.

The presence of an actual identifiable invoice must be
established using sufficient authorized information.

This example is illustrative.

It does not represent an active or production-validated rule.

#### 4.5.12. Rule Typology

MAYOMABO distinguishes seven rule families according
to their purpose.

| ID | Type | Purpose |
| --- | --- | --- |
| TPR-01 | Classification | Assign or remove categories. |
| TPR-02 | Organization | Archive, move or reorganize messages. |
| TPR-03 | Protection | Prevent specific operations. |
| TPR-04 | Exclusion | Exclude specified elements from processing. |
| TPR-05 | Follow-Up and Priority | Identify messages requiring particular attention. |
| TPR-06 | Clutter Reduction | Identify and process unwanted communications according to granted authorizations. |
| TPR-07 | Orchestration | Define processing triggers and sequences. |

A rule may belong to multiple families when its
associated actions are compatible.

##### Rule Evaluation Modes

Rule evaluation modes are independent of rule families.

Three principal evaluation modes are identified.

###### Deterministic Rules

Use explicit and reproducible conditions.

Example:

The sender belongs to a specified domain and the
message subject contains a specified term.

###### Semantic Rules

Use the meaning, context or intent of a communication.

Example:

The message contains a request requiring a response
from the user.

###### Hybrid Rules

Combine deterministic and semantic conditions.

Example:

The message originates from a banking institution
and reports a potentially fraudulent transaction.

##### Evaluation Mode Boundaries

A deterministic rule is not necessarily semantically
reliable.

A condition may be entirely reproducible while being
inadequately designed.

Semantic evaluation mechanisms are further defined
within DOM-06.

Fundamental deterministic capabilities must remain
available independently of optional artificial
intelligence mechanisms.

#### 4.5.13. Logical Condition Construction

MAYOMABO must enable users to construct simple rules
without requiring programming knowledge.

Advanced conditional expressions must also be supported.

##### Fundamental Logical Operators

| Operator | Meaning |
| --- | --- |
| AND | All combined conditions must be satisfied. |
| OR | At least one combined condition must be satisfied. |
| NOT | Invert the logical result of a condition. |

Conditional expressions may contain nested groups.

Example:

    (sender_condition AND subject_condition)
    AND NOT payment_incident_condition

This expression illustrates a rule identifying invoice
availability notifications while excluding payment
incident messages.

##### Logical Evaluation Results

A condition cannot always be evaluated as true or false.

MAYOMABO must distinguish three fundamental logical results.

| Result | Meaning |
| --- | --- |
| TRUE | The condition is satisfied. |
| FALSE | The condition is not satisfied. |
| INDETERMINATE | Available information is insufficient to establish a result. |

For example, a condition requiring message body analysis
cannot necessarily be evaluated when the user has only
authorized metadata access.

The absence of access authorization must not cause
the condition to be evaluated as FALSE.

##### Logical Conjunction

| AND | TRUE | FALSE | INDETERMINATE |
| --- | --- | --- | --- |
| TRUE | TRUE | FALSE | INDETERMINATE |
| FALSE | FALSE | FALSE | FALSE |
| INDETERMINATE | INDETERMINATE | FALSE | INDETERMINATE |

##### Logical Disjunction

| OR | TRUE | FALSE | INDETERMINATE |
| --- | --- | --- | --- |
| TRUE | TRUE | TRUE | TRUE |
| FALSE | TRUE | FALSE | INDETERMINATE |
| INDETERMINATE | TRUE | INDETERMINATE | INDETERMINATE |

##### Logical Negation

| Input | NOT |
| --- | --- |
| TRUE | FALSE |
| FALSE | TRUE |
| INDETERMINATE | INDETERMINATE |

##### Technical Evaluation Errors

Technical evaluation errors must remain distinct
from logical evaluation results.

An evaluation error must not be interpreted as
a FALSE condition.

The evaluation mechanism must distinguish:

- A satisfied condition.
- An unsatisfied condition.
- Insufficient information.
- A technical evaluation failure.

Missing information must not be transformed into
an unjustified processing decision.

#### 4.5.14. Priority and Conflict Management

Multiple rules may simultaneously apply to the same message.

Their proposed actions may be complementary,
redundant or incompatible.

##### Constraint Hierarchy

The following precedence hierarchy governs rule-based
processing.

| Level | Constraint | Description |
| --- | --- | --- |
| 1 | Fundamental MAYOMABO Constraints | Data integrity, security and prohibition of permanent deletion. |
| 2 | Provider Capabilities and Authorizations | Technical limitations and effectively granted access permissions. |
| 3 | User Restrictions | Prohibited operations, exclusions and autonomy limits. |
| 4 | Protection Rules | Specific protection of messages or categories. |
| 5 | Processing Rules | Classification, archiving, relocation and other actions. |
| 6 | Default Behaviors | Processing defined when no applicable rule exists. |

Higher-level constraints must not be bypassed
by lower-priority rules.

The first three levels constitute cumulative mandatory
conditions rather than alternative authorizations.

##### Illustrative Conflict

Consider a message containing a security alert.

Rule A:

Recurring notifications.

Proposed action:

Archive the message.

Rule B:

Security alert protection.

Restriction:

Prevent archiving.

Resolution:

The applicable protection restriction prevails.

The message must not be archived.

##### Conflict Resolution Strategies

| Strategy | Behavior |
| --- | --- |
| Combination | Combine compatible actions. |
| Explicit Priority | Retain the higher-priority rule when this behavior is authorized. |
| Specificity | Prefer a more specific rule according to defined criteria. |
| Protection | Apply the relevant protection restriction. |
| Abstention | Do not execute the conflicting action. |
| Human Intervention | Submit the conflict to the user. |

Rule evaluation order must not independently constitute
an implicit conflict resolution strategy.

Unresolved conflicts affecting mandatory protections
must result in safe abstention.

#### 4.5.15. Rule Lifecycle

A rule must not become operational solely because
it has been created.

The following lifecycle describes its principal
functional stages.

| Stage | Name | Purpose |
| --- | --- | --- |
| 1 | Creation | Define conditions, actions and exceptions. |
| 2 | Verification | Verify validity, dependencies and required authorizations. |
| 3 | Testing | Evaluate the rule using authorized real or synthetic information. |
| 4 | Validation | Approve a reference version. |
| 5 | Activation | Enable the use of that version within a defined scope. |
| 6 | Use | Evaluate the rule during processing. |
| 7 | Monitoring | Monitor results, errors and changes in relevance. |
| 8 | Revision or Archiving | Prepare a new version, deactivate or archive the rule. |

Rule definition, validation, activation and execution
authorization must remain distinct.

Validation does not constitute general execution
authorization.

##### Rule Status Dimensions

| Dimension | Possible States |
| --- | --- |
| Design | Draft, pending verification, verified, validated |
| Activation | Inactive, active, suspended, archived |
| Compatibility | Compatible, partially compatible, incompatible, undetermined |
| Quality | Not evaluated, satisfactory according to defined criteria, requires monitoring, problematic |

These dimensions must be tracked independently.

For example:

- A validated rule may remain inactive.
- A rule may be active on one account and incompatible
  with another account.
- A historically validated rule may subsequently
  become problematic.
- A suspended rule may retain its validated definition.

A validated or active rule must not be considered
permanently reliable solely because of its status.

#### 4.5.16. Historical Migration and Continuous Maintenance

MAYOMABO must distinguish historical message processing
from continuous mailbox maintenance.

| Criterion | Historical Migration | Continuous Maintenance |
| --- | --- | --- |
| Population | Existing messages | New messages and modifications |
| Objective | Reorganize existing information | Maintain the organization |
| Temporal Context | Retrospective | Current |
| Follow-Up Actions | Require verification of current relevance | May correspond to ongoing requests |
| Frequency | Occasional or batch-based | Regular or event-driven |
| Principal Risk | Large-scale modifications or anachronistic interpretation | Repeated errors over time |

##### Temporal Relevance Example

Consider a message received several years ago requesting
confirmation of registration before a specified deadline.

The historical existence of this request does not
independently justify assigning a current To Process
classification.

An equivalent recently received message may justify
that classification if the request remains applicable.

Rules must account for:

- Application context.
- Temporal relevance.
- Validity of available information.
- Differences between historical and current processing.

#### 4.5.17. Rule Autonomy

The four previously defined autonomy levels apply
to rule-based processing.

| Level | Name | Behavior |
| --- | --- | --- |
| N1 | Manual | The user decides and initiates each operation. |
| N2 | Assisted | MAYOMABO proposes processing that the user must validate. |
| N3 | Semi-Autonomous | MAYOMABO executes preauthorized processing and requests user intervention when uncertainty requires it. |
| N4 | Autonomous | MAYOMABO determines and executes processing within the limits of an authorized policy. |

##### Illustrative Configuration

| Processing Type | Configured Behavior |
| --- | --- |
| Newsletter Classification | N4 - Autonomous |
| Administrative Document Classification | N3 - Semi-Autonomous |
| Promotional Message Archiving | N2 - Assisted |
| Historical Category Reorganization | N2 - Assisted |
| Moving Unwanted Communications to Trash | Prohibited |

This configuration is illustrative.

It does not constitute a default configuration or
authorization policy.

##### Autonomy Restrictions

A rule must never grant greater autonomy than that
authorized for the relevant operation.

For example, a rule configured with N4 autonomy must
not automatically archive messages when the user
requires N2 autonomy for all archiving operations.

A prohibited operation must remain prohibited regardless
of the autonomy level configured within a rule.

Autonomy must remain independent of provider permissions,
execution authorizations and applicable protections.

#### 4.5.18. Rule Quality Evaluation

Technical rule validity does not establish that
a rule produces appropriate results.

Rule quality must be evaluated against its intended
purpose and the consequences of incorrect decisions.

##### Classification Evaluation Outcomes

When reliable reference results are available, rule
evaluation may distinguish four principal outcomes.

| Outcome | Abbreviation | Meaning |
| --- | --- | --- |
| True Positive | TP | A relevant message was correctly selected. |
| False Positive | FP | A non-relevant message was incorrectly selected. |
| False Negative | FN | A relevant message was incorrectly ignored. |
| True Negative | TN | A non-relevant message was correctly ignored. |

Indeterminate results and technical errors must be
recorded separately.

They must not be silently assimilated into the four
reference-based outcomes.

##### Quality Indicators

| Indicator | Purpose |
| --- | --- |
| Precision | Measure the proportion of correct selections among all selections. |
| Recall | Measure the proportion of relevant messages that were selected. |
| Specificity | Measure the ability to ignore non-relevant messages. |
| F1 Score | Combine precision and recall. |
| Indeterminate Rate | Measure the proportion of messages for which the rule cannot establish a result. |
| Technical Error Rate | Measure evaluation failures. |
| Conflict Rate | Measure conflicts with other rules. |
| Correction Rate | Measure the frequency of user corrections. |

##### Reference Formulas

    Precision = TP / (TP + FP)

    Recall = TP / (TP + FN)

    Specificity = TN / (TN + FP)

    F1 = 2 * Precision * Recall / (Precision + Recall)

An indicator must not be presented as measurable
when the required reference information is unavailable
or its denominator is undefined.

##### Illustrative Evaluation

Consider a fictional evaluation with the following
reference results.

| Outcome | Count |
| --- | ---: |
| True Positives | 90 |
| False Positives | 10 |
| False Negatives | 20 |
| True Negatives | 180 |
| Total | 300 |

The resulting indicators are:

| Indicator | Result |
| --- | ---: |
| Precision | 90.0% |
| Recall | 81.8% |
| Specificity | 94.7% |
| F1 Score | 85.7% |

These values are illustrative.

They do not represent measured MAYOMABO performance
or mandatory quality thresholds.

##### Risk-Based Quality Requirements

The consequences of false positives and false negatives
may differ significantly depending on the intended action.

For example, incorrectly moving an important message
to the trash may have more significant consequences
than failing to identify an unwanted communication.

A universal quality threshold must not be imposed
independently of rule purpose and action risk.

Applicable quality requirements must account for:

- The nature of proposed actions.
- The consequences of incorrect decisions.
- Available reference information.
- The reliability of evaluation methods.
- Applicable protection requirements.

Detailed quality requirements are defined in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

#### 4.5.19. Rule Versioning

Rules must be capable of evolving without compromising
the traceability of previous processing.

##### Illustrative Version History

| Version | Change |
| --- | --- |
| v1.0 | Initial identification of invoice notifications using sender domain and subject conditions. |
| v1.1 | Addition of an exception for payment incident messages. |
| v1.2 | Improvement of conditions to account for newly observed formulations. |

This example illustrates the evolution of a rule.

It does not impose a specific rule version numbering
mechanism.

##### Versioning Requirements

An operation must be capable of being associated with
the exact rule version that contributed to its decision.

Validated rule versions must be preserved in their
reference state.

Significant modifications to conditions, actions or
exceptions must undergo renewed validation before
production use.

Restoring a previous rule version must not automatically
restore previous message classifications.

Rule set versions must also be identifiable when
multiple rules are used together.

Rule version identifiers must remain distinct from
application release version identifiers.

#### 4.5.20. MAYOMABO Rules and Native Provider Filters

MAYOMABO must distinguish its internal rules from
filters executed directly by email service providers.

| Characteristic | MAYOMABO Rule | Native Provider Filter |
| --- | --- | --- |
| Execution Environment | MAYOMABO | Provider |
| Semantic Conditions | Possible | Dependent on provider capabilities |
| Multidimensional Classification | Configurable | Dependent on provider capabilities |
| Conflict Management | Controlled by MAYOMABO | Dependent on native behavior |
| Traceability | Provided by MAYOMABO | Variable |
| Reversibility | Dependent on operations and preserved information | Variable |
| Operation Without MAYOMABO Running | Dependent on deployment mode | Generally possible |

Native filter import and export must account for
these differences.

A MAYOMABO rule may not necessarily be converted into
a native provider filter without losing functional
capabilities or protection guarantees.

##### Conversion Restrictions

A rule must not be automatically exported to a provider
when the provider cannot preserve its applicable:

- Protection restrictions.
- Exceptions.
- Autonomy limits.

Conversion limitations must be explicitly disclosed.

Imported or converted rules must be verified before use.

Importing a rule must not independently authorize
its activation or execution.

#### 4.5.21. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-220 to FCT-232 | BSN-016, BSN-017, BSN-019, BSN-036, BSN-038, BSN-039, BSN-042 |
| FCT-233 to FCT-248 | BSN-007, BSN-008, BSN-015, BSN-018, BSN-019, BSN-024, BSN-030 |
| FCT-249 to FCT-260 | BSN-007, BSN-017, BSN-018, BSN-019, BSN-034, BSN-039 |
| FCT-261 to FCT-276 | BSN-003, BSN-004, BSN-007, BSN-015, BSN-016, BSN-017, BSN-020, BSN-026, BSN-030 |
| FCT-277 to FCT-288 | BSN-019, BSN-021, BSN-024, BSN-030, BSN-036, BSN-039, BSN-040, BSN-052 |
| FCT-289 to FCT-300 | BSN-010, BSN-019, BSN-026, BSN-030, BSN-034, BSN-035, BSN-039 |
| FCT-301 to FCT-316 | BSN-010, BSN-026, BSN-028, BSN-029, BSN-034, BSN-035, BSN-041, BSN-047 |
| FCT-317 to FCT-328 | BSN-019, BSN-020, BSN-033, BSN-034, BSN-035, BSN-041, BSN-047, BSN-049, BSN-050 |
| FCT-329 to FCT-341 | BSN-019, BSN-026, BSN-032, BSN-033, BSN-051, BSN-053, BSN-054, BSN-055 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

#### 4.5.22. Operating Principles

| ID | Principle |
| --- | --- |
| RUL-P01 | Rules must be understandable and customizable. |
| RUL-P02 | Rules must be capable of being defined independently of their technical implementation. |
| RUL-P03 | Creating or modifying a rule must not directly modify the mailbox. |
| RUL-P04 | Rule definition, validation, activation and execution authorization must remain distinct. |
| RUL-P05 | A rule must never bypass fundamental MAYOMABO constraints. |
| RUL-P06 | A rule must never exceed authorizations granted by the user. |
| RUL-P07 | A rule must only use information whose access and analysis are authorized. |
| RUL-P08 | Missing information must not be interpreted as false conditions. |
| RUL-P09 | Technical errors must be distinguished from evaluation results. |
| RUL-P10 | Significant conflicts must be detected and explicitly addressed. |
| RUL-P11 | Protection restrictions must prevail over incompatible actions. |
| RUL-P12 | Rules must be capable of being tested without modifying the remote mailbox. |
| RUL-P13 | Rule quality must be evaluated according to the nature and risks of its actions. |
| RUL-P14 | Rules must be capable of accounting for temporal context and processing mode. |
| RUL-P15 | Decisions must be explainable and associated with the rules used. |
| RUL-P16 | Validated versions must be preserved in their reference state. |
| RUL-P17 | Significant modifications must undergo renewed validation. |
| RUL-P18 | Automatically generated improvement proposals must not be activated without complying with the applicable validation policy. |
| RUL-P19 | Imported or converted rules must be verified before use. |
| RUL-P20 | Repeated processing must not cause unintended accumulation of actions or uncontrolled processing loops. |

#### 4.5.23. Relationships with Other Functional Domains

Rule management interacts with several other
functional domains.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, provider capabilities and applicable authorizations. |
| DOM-02 | Provides authorized information used during rule evaluation. |
| DOM-03 | Provides diagnoses and recommendations supporting rule creation and improvement. |
| DOM-04 | Provides classification architectures, dictionaries, categories and constraints. |
| DOM-06 | Evaluates rules and uses their results to determine classification proposals. |
| DOM-07 | Simulates rule application and evaluates intended actions before execution. |
| DOM-08 | Executes authorized operations resulting from rule-based decisions. |
| DOM-09 | Uses rules during authorized mailbox maintenance. |
| DOM-10 | Controls applicable validation, authorization and supervision mechanisms. |
| DOM-11 | Preserves rule versions, decision references and operation traceability. |
| DOM-12 | Provides rule usage statistics and quality indicators. |
| DOM-13 | Supports rule search and exploration. |
| DOM-14 | Provides configuration and customization mechanisms. |
| DOM-15 | Establishes applicable security and confidentiality protections. |
| DOM-16 | Supports rule import, export, portability and reuse. |

These relationships must not result in unnecessary
duplication of feature definitions.

#### 4.5.24. Scope and Implementation Boundaries

The features identified within DOM-05 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope and implementation priorities
are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Internal rule representation.
- Conditional expression representation.
- Rule evaluation mechanisms.
- Semantic evaluation mechanisms.
- Dependency resolution mechanisms.
- Conflict detection algorithms.
- Conflict resolution implementation.
- Rule version numbering.
- Native filter conversion mechanisms.
- Rule import and export formats.
- Quality measurement mechanisms.
- Rule evaluation performance.

The applicable requirements and constraints are defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not impose
a specific programming language, rule engine,
expression syntax, artificial intelligence engine
or database representation.

#### 4.5.25. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Rule Creation and Management | FCT-220 to FCT-232 | 13 |
| Condition Definition | FCT-233 to FCT-248 | 16 |
| Conditional Expression Construction | FCT-249 to FCT-260 | 12 |
| Action Definition | FCT-261 to FCT-276 | 16 |
| Application Scopes and Contexts | FCT-277 to FCT-288 | 12 |
| Priorities, Conflicts and Dependencies | FCT-289 to FCT-300 | 12 |
| Verification, Testing and Validation | FCT-301 to FCT-316 | 16 |
| Rule Monitoring and Improvement | FCT-317 to FCT-328 | 12 |
| Versioning and Reuse | FCT-329 to FCT-341 | 13 |
| **Total** | **FCT-220 to FCT-341** | **122** |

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
[Constraints and Dependencies](08-constraints-and-dependencies.md).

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

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)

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
[Non-Functional Requirements](07-non-functional-requirements.md)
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
[Traceability](10-traceability.md) document.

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
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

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

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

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

### 4.7. DOM-07 - Simulation and Planning

#### 4.7.1. Purpose

Simulation and planning constitute essential safety
mechanisms within MAYOMABO.

This domain enables users to anticipate the consequences
of mailbox modifications before their effective execution.

It provides capabilities for:

- Evaluating proposed modifications.
- Identifying affected and unaffected elements.
- Comparing alternative processing scenarios.
- Assessing operational risks.
- Evaluating restoration possibilities.
- Preparing precisely identified execution plans.
- Organizing progressive migrations.
- Verifying the continued validity of execution plans.

Simulation must not modify the remote mailbox.

A successful simulation does not constitute execution
authorization.

#### 4.7.2. Simulation Configuration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-456 | Simulation Creation | Create a new simulation operation. |
| FCT-457 | Simulation Level Selection | Select an individual, targeted, sampling-based or exhaustive simulation. |
| FCT-458 | Scope Definition | Select the accounts, messages and elements concerned. |
| FCT-459 | Reference State Selection | Identify the inventory serving as the basis for the simulation. |
| FCT-460 | Target Architecture Selection | Define the architecture and its version. |
| FCT-461 | Rule Selection | Define the rules and versions used. |
| FCT-462 | Classification Selection | Define the classification results to be used. |
| FCT-463 | Operation Selection | Define the types of modifications to simulate. |
| FCT-464 | Exclusion Configuration | Exclude specified elements or operations. |
| FCT-465 | Sampling Configuration | Define how messages are selected for simulation. |
| FCT-466 | Prerequisite Verification | Verify the availability and consistency of required elements. |

#### 4.7.3. Simulation Execution

| ID | Feature | Description |
| --- | --- | --- |
| FCT-467 | Category Creation Simulation | Evaluate the consequences of creating remote categories. |
| FCT-468 | Category Modification Simulation | Evaluate renaming, relocation and other modifications. |
| FCT-469 | Category Merge Simulation | Evaluate the consequences of consolidating categories. |
| FCT-470 | Category Split Simulation | Evaluate the consequences of subdividing categories. |
| FCT-471 | Category Deletion Simulation | Identify the consequences of removing categories. |
| FCT-472 | Classification Simulation | Evaluate proposed category associations. |
| FCT-473 | Reclassification Simulation | Evaluate modifications to existing classifications. |
| FCT-474 | Archiving Simulation | Identify messages that would be archived. |
| FCT-475 | Message Relocation Simulation | Evaluate changes to folders or locations. |
| FCT-476 | Status Modification Simulation | Evaluate intended message status changes. |
| FCT-477 | Move-to-Trash Simulation | Identify affected messages and associated risks. |
| FCT-478 | Rule Simulation | Evaluate the effects of a rule or rule set. |
| FCT-479 | Combined Processing Simulation | Evaluate interactions between multiple operations. |
| FCT-480 | Complete Migration Simulation | Evaluate an overall transition toward a target organization. |
| FCT-481 | Maintenance Simulation | Evaluate the foreseeable effects of a maintenance policy. |

#### 4.7.4. Consequence Analysis

| ID | Feature | Description |
| --- | --- | --- |
| FCT-482 | Affected Element Identification | Precisely identify the elements affected by intended operations. |
| FCT-483 | Unchanged Element Identification | Identify elements that would remain unchanged. |
| FCT-484 | Structural Modification Calculation | Quantify category creations, modifications and deletions. |
| FCT-485 | Added Association Calculation | Quantify new classification associations. |
| FCT-486 | Removed Association Calculation | Quantify associations that would be removed. |
| FCT-487 | Status Change Calculation | Quantify intended message status modifications. |
| FCT-488 | Organizational Consequence Analysis | Evaluate effects on mailbox structure. |
| FCT-489 | Functional Consequence Analysis | Evaluate effects on everyday mailbox usage. |
| FCT-490 | Dependency Impact Analysis | Identify affected rules, categories and processing mechanisms. |
| FCT-491 | Potential Information Loss Detection | Identify classification information that may be lost. |
| FCT-492 | Simulated Conflict Detection | Identify incompatible operations. |
| FCT-493 | Prohibited Operation Detection | Identify modifications that violate applicable restrictions. |
| FCT-494 | Risk Assessment | Qualify risks associated with intended operations. |
| FCT-495 | Reversibility Assessment | Identify restoration possibilities and limitations. |
| FCT-496 | Resource Estimation | Estimate resources required for execution. |
| FCT-497 | Duration Estimation | Estimate the time required to perform operations. |
| FCT-498 | Cost Estimation | Estimate potential processing costs. |

#### 4.7.5. Result Presentation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-499 | Simulation Summary | Present the principal simulation results. |
| FCT-500 | Before-and-After Comparison | Compare the reference state with the simulated state. |
| FCT-501 | Structural Modification Visualization | Present intended organizational changes. |
| FCT-502 | Detailed Operation Exploration | Provide access to individual intended modifications. |
| FCT-503 | Message-Based Exploration | Present expected consequences for a specified message. |
| FCT-504 | Category-Based Exploration | Present expected consequences for a specified category. |
| FCT-505 | Operation-Type Exploration | Group results according to modification types. |
| FCT-506 | Result Filtering | Isolate results according to different criteria. |
| FCT-507 | Anomaly Presentation | Identify problems detected during simulation. |
| FCT-508 | Uncertainty Presentation | Identify results exhibiting limited reliability. |
| FCT-509 | Risk Presentation | Present risks and their supporting justifications. |
| FCT-510 | Restoration Limitation Presentation | Inform the user of actual restoration possibilities. |

#### 4.7.6. Scenario Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-511 | Scenario Creation | Define multiple alternative processing strategies. |
| FCT-512 | Scenario Duplication | Create a variant of an existing scenario. |
| FCT-513 | Scenario Modification | Modify scenario parameters and assumptions. |
| FCT-514 | Comparative Simulation | Simulate multiple scenarios using a comparable basis. |
| FCT-515 | Quantitative Comparison | Compare measurable scenario results. |
| FCT-516 | Qualitative Comparison | Compare advantages, limitations and organizational consequences. |
| FCT-517 | Risk Comparison | Compare risks associated with different scenarios. |
| FCT-518 | Reversibility Comparison | Compare restoration possibilities. |
| FCT-519 | Resource Comparison | Compare estimated costs and durations. |
| FCT-520 | Scenario Recommendation | Recommend a scenario adapted to user objectives. |
| FCT-521 | Scenario Selection | Select a scenario as the basis for execution planning. |

#### 4.7.7. Execution Plan Construction

| ID | Feature | Description |
| --- | --- | --- |
| FCT-522 | Plan Generation | Construct an execution plan from simulation results or authorized decisions. |
| FCT-523 | Operation Identification | Precisely define each intended operation. |
| FCT-524 | Reference State Identification | Identify states required to verify operations. |
| FCT-525 | Dependency Identification | Determine relationships between operations. |
| FCT-526 | Operation Ordering | Define operation execution order. |
| FCT-527 | Operation Grouping | Establish coherent groups of operations. |
| FCT-528 | Plan Modification | Enable adjustments to intended operations. |
| FCT-529 | Operation Exclusion | Remove specified operations from a plan. |
| FCT-530 | Operation Addition | Add operations to a plan subject to required verification. |
| FCT-531 | Unnecessary Operation Detection | Identify redundant operations or operations producing no effect. |
| FCT-532 | Plan Consistency Verification | Verify plan conformity and dependencies. |
| FCT-533 | Required Authorization Identification | Determine required validations and permissions. |
| FCT-534 | Plan Versioning | Precisely identify different versions of a plan. |
| FCT-535 | Plan Validation | Approve a plan as a reference for potential execution. |

#### 4.7.8. Progressive Planning

| ID | Feature | Description |
| --- | --- | --- |
| FCT-536 | Batch Partitioning | Divide operations into manageable groups. |
| FCT-537 | Batch Size Configuration | Define limits applicable to each batch. |
| FCT-538 | Pilot Batch Preparation | Select an initial group of operations. |
| FCT-539 | Checkpoint Planning | Define intermediate verification points. |
| FCT-540 | Continuation Condition Definition | Determine criteria allowing execution to continue. |
| FCT-541 | Stop Condition Definition | Determine situations requiring execution interruption. |
| FCT-542 | Intermediate Validation Planning | Identify required human interventions. |
| FCT-543 | Temporal Planning | Define desired execution periods. |
| FCT-544 | Provider Constraint Management | Adapt planning to applicable provider limitations. |
| FCT-545 | Resource Planning | Account for available resources. |
| FCT-546 | Restoration Operation Planning | Prepare potential restoration mechanisms. |
| FCT-547 | Planning Reorganization | Adapt operation grouping and execution order. |

#### 4.7.9. Plan Validity and Updating

| ID | Feature | Description |
| --- | --- | --- |
| FCT-548 | Reference Data Freshness Verification | Verify the continued validity of reference information. |
| FCT-549 | Mailbox Change Detection | Identify mailbox modifications affecting intended operations. |
| FCT-550 | Architecture Change Detection | Identify architectural changes that may invalidate a plan. |
| FCT-551 | Rule Change Detection | Identify modifications affecting simulated decisions. |
| FCT-552 | Authorization Change Detection | Identify operations that have become prohibited. |
| FCT-553 | Validity Qualification | Determine whether a plan remains usable. |
| FCT-554 | Plan Invalidation | Prevent the use of an invalid plan. |
| FCT-555 | Partial Plan Refresh | Reevaluate only affected elements whenever possible. |
| FCT-556 | Complete Plan Refresh | Recalculate the entire plan. |
| FCT-557 | Plan Version Comparison | Identify differences between plan versions. |
| FCT-558 | Authorization Reassessment | Verify whether modifications remain covered by applicable authorizations. |

#### 4.7.10. Simulation Operation Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-559 | Simulation Initiation | Initiate a simulation operation. |
| FCT-560 | Progress Monitoring | Provide access to calculation progress. |
| FCT-561 | Remaining Time Estimation | Estimate remaining duration whenever possible. |
| FCT-562 | Simulation Suspension | Temporarily suspend simulation processing. |
| FCT-563 | Simulation Resumption | Resume processing while preserving results that remain valid. |
| FCT-564 | Simulation Cancellation | Terminate a simulation without modifying the remote mailbox. |
| FCT-565 | Error Management | Identify problems encountered during simulation. |
| FCT-566 | Failed Processing Retry | Retry processing that has failed. |
| FCT-567 | Result Qualification | Identify complete, partial or inconclusive simulations. |

#### 4.7.11. History and Preservation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-568 | Simulation Preservation | Preserve authorized simulation results and parameters. |
| FCT-569 | Simulation History | Provide access to previous simulations. |
| FCT-570 | Scenario History | Provide access to previously investigated strategies. |
| FCT-571 | Plan History | Provide access to execution plans and their versions. |
| FCT-572 | Decision-to-Simulation Association | Identify decisions made on the basis of simulation results. |
| FCT-573 | Simulation-to-Execution Comparison | Compare predicted consequences with actual results. |
| FCT-574 | Discrepancy Identification | Identify differences between predictions and actual results. |
| FCT-575 | Discrepancy Analysis | Use discrepancies to improve subsequent simulations. |
| FCT-576 | Result Export | Export authorized results using a compatible representation. |
| FCT-577 | Simulation and Plan Archiving | Preserve elements that are no longer intended for use. |

#### 4.7.12. Fundamental Functional Orientations

The following nine orientations govern the design
of simulation and planning capabilities.

| ID | Orientation |
| --- | --- |
| SIM-O01 | Separation between simulation, planning, authorization and execution. |
| SIM-O02 | Multiple simulation levels adapted to user requirements. |
| SIM-O03 | Detailed visualization of foreseeable consequences. |
| SIM-O04 | Comparison of multiple processing scenarios. |
| SIM-O05 | Mandatory preliminary simulation for specified high-risk operations. |
| SIM-O06 | Authorization associated with a precisely identified execution plan. |
| SIM-O07 | Detection of outdated simulations and execution plans. |
| SIM-O08 | Progressive planning with pilot batches and checkpoints. |
| SIM-O09 | Preliminary assessment of restoration possibilities. |

#### 4.7.13. Separation Between Simulation and Execution

MAYOMABO must distinguish four principal functional
stages.

| Stage | Name | Purpose |
| --- | --- | --- |
| 1 | Simulation | Evaluate the consequences of intended operations without modifying the mailbox. |
| 2 | Planning | Construct a precise, ordered and verifiable execution plan. |
| 3 | Authorization | Obtain required authorizations or verify applicable preauthorizations. |
| 4 | Execution | Perform authorized operations and verify their actual results. |

Simulation and planning belong primarily to DOM-07.

Authorization and execution are governed primarily
by DOM-10 and DOM-08 respectively.

A successful simulation must never be interpreted
as authorization to execute the simulated operations.

These stages represent distinct functional
responsibilities rather than an inflexible execution
sequence applicable to every operation.

#### 4.7.14. Simulation Levels

MAYOMABO distinguishes five simulation levels.

| ID | Level | Description |
| --- | --- | --- |
| SIM-01 | Individual | Simulate operations affecting a specified message or element. |
| SIM-02 | Targeted | Simulate operations affecting a selected set of elements. |
| SIM-03 | Sampling-Based | Simulate operations affecting a sample of a larger population. |
| SIM-04 | Exhaustive | Simulate operations affecting the entire intended scope. |
| SIM-05 | Comparative | Compare multiple processing scenarios. |

These simulation levels may be combined.

For example, a comparative simulation may be
performed on:

- An individual message.
- A targeted set of messages.
- A sample of a larger population.
- The entire intended scope.

The selected simulation level must account for
the purpose, risks, available information and
applicable requirements of the intended operation.

#### 4.7.15. Consequence Visualization

Simulation results must enable users to understand
the foreseeable consequences of intended operations.

##### Illustrative Simulation

The following fictional simulation concerns a
mailbox containing 10,000 messages.

| Indicator | Result |
| --- | ---: |
| Messages Within Scope | 10,000 |
| Messages to Modify | 8,200 |
| Unchanged Messages | 1,800 |

##### Before-and-After Comparison

| Indicator | Reference State | Simulated State |
| --- | ---: | ---: |
| Inbox Messages | 7,500 | 2,100 |
| Unclassified Messages | 7,800 | 350 |
| Custom Categories | 76 | 65 |

##### Intended Operations

| Operation | Count |
| --- | ---: |
| Category Associations to Add | 18,450 |
| Category Associations to Remove | 3,200 |
| Messages to Archive | 5,400 |
| Messages Requiring Manual Verification | 350 |
| Messages to Move to Trash | 0 |
| Messages to Permanently Delete | 0 |

These values are fictional.

They do not represent measured MAYOMABO results,
actual mailbox modifications or authorized operations.

##### Counting Boundaries

MAYOMABO must distinguish:

- The number of affected messages.
- The number of affected categories.
- The number of affected associations.
- The number of intended operations.

A single message may be affected by multiple
operations.

Operation counts must therefore not be interpreted
as counts of distinct messages.

Users must be able to explore intended modifications
down to the individual message level.

#### 4.7.16. Scenario Comparison

MAYOMABO must enable users to compare alternative
strategies before selecting an execution plan.

Scenarios may differ according to:

- Classification architecture.
- Classification rules.
- Analysis methods.
- Processing restrictions.
- Migration strategies.

##### Illustrative Scenario Comparison

| Criterion | Scenario A | Scenario B | Scenario C |
| --- | ---: | ---: | ---: |
| Final Categories | 25 | 65 | 110 |
| Classified Messages | 88% | 96% | 97% |
| Added Associations | 9,500 | 18,450 | 24,800 |
| Archived Messages | 0 | 5,400 | 7,200 |
| Complexity | Low | Moderate | High |
| Estimated Risk | Low | Moderate | High |

Scenario descriptions:

- Scenario A: Simplified organization.
- Scenario B: Hybrid organization.
- Scenario C: Detailed organization.

These scenarios and results are illustrative.

The scenario exhibiting the highest classification
coverage is not necessarily the most appropriate
scenario for the user.

Scenario selection must account for user objectives,
organizational preferences, operational consequences,
risks and restoration possibilities.

Scenario comparisons must be based on sufficiently
comparable reference information and processing scopes.

#### 4.7.17. Mandatory Simulation Policy

Simulation requirements must remain proportionate
to the nature and risks of intended operations.

An exhaustive simulation is not necessarily required
before every routine operation.

However, specified operations must undergo preliminary
simulation.

| Operation | Simulation Policy |
| --- | --- |
| Individual Manual Classification | Optional |
| Routine Classification Using a Validated Rule | Optional |
| Activation of a New Automatic Classification Rule | Mandatory |
| Large-Scale Reorganization | Mandatory |
| Remote Category Merging or Deletion | Mandatory |
| Large-Scale Archiving | Mandatory |
| Activation of an Automatic Move-to-Trash Rule | Mandatory |
| Large-Scale Move-to-Trash Operation | Mandatory |
| Permanent Message Deletion | Prohibited Operation |

The criteria used to qualify an operation as
large-scale remain subject to subsequent specification.

Users may impose additional simulation requirements
even for operations presenting limited risks.

Mandatory simulation requirements must not be bypassed
through:

- Artificial partitioning of an operation.
- Changes to execution scheduling.
- Changes to autonomy levels.
- The existence of a preauthorization policy.

A preauthorization policy may authorize an automated
simulation and validation process.

It must not eliminate an applicable mandatory
simulation requirement.

The applicable fundamental protections are defined
in the [Business Rules](06-business-rules.md) document.

#### 4.7.18. Execution Plan Identification and Versioning

An execution plan must constitute a precise and
identifiable representation of intended modifications.

##### Execution Plan Information

An execution plan must identify, as applicable:

- Affected messages and other elements.
- Relevant reference states.
- Intended operations.
- Dependencies between operations.
- Operation execution order.
- Classification architecture versions.
- Rule versions.
- Execution conditions.
- Required authorizations.
- Restoration conditions and limitations.

The identification of these elements does not
impose a specific technical representation.

##### Plan Version Example

| Plan Reference | Version | Affected Messages | Added Associations |
| --- | ---: | ---: | ---: |
| PLAN-001 | 1 | 100 | 250 |
| PLAN-001 | 2 | 120 | 310 |

In this fictional example, version 1 has been authorized.

Version 2 contains significant modifications and
requires authorization reassessment.

Authorization granted for version 1 must not
automatically be considered applicable to version 2.

##### Authorization Boundaries

MAYOMABO must not execute a plan different from
the plan effectively authorized.

A significant modification must result in
authorization reassessment.

Under N3 and N4 autonomy, this reassessment may
be automated when the modified plan fully complies
with a valid and applicable preauthorization policy.

All mandatory verification and protection requirements
must remain applicable.

The execution plan version numbering mechanism
remains subject to subsequent specification.

#### 4.7.19. Simulation and Plan Freshness

A mailbox may evolve between simulation and
execution.

Changes may affect:

- Messages.
- Message statuses.
- Category associations.
- Remote categories.
- Classification architectures.
- Classification rules.
- Granted authorizations.

MAYOMABO must identify changes that may invalidate
previously calculated results or execution plans.

##### Change Management

| Detected Change | Expected Behavior |
| --- | --- |
| New Message Outside the Intended Scope | Preserve the plan if the change does not affect it. |
| Modification of an Affected Message | Reevaluate associated operations. |
| Modification of a Referenced Rule | Verify continued plan validity. |
| Modification of the Target Architecture | Reevaluate affected dependencies. |
| Authorization Revocation | Block operations that have become prohibited. |
| Deletion of a Required Target Category | Suspend dependent operations. |

A plan must not be considered indefinitely valid.

Plan freshness and validity must be verified before
execution.

Partial reevaluation should be supported when
affected elements can be reliably identified.

Complete reevaluation may be required when the
consequences of a change cannot be sufficiently
isolated.

#### 4.7.20. Progressive Operation Planning

Large-scale migrations must be capable of being
organized progressively.

Progressive planning may include:

- Pilot batches.
- Production batches.
- Intermediate verification points.
- Intermediate human validations.
- Continuation conditions.
- Stop conditions.
- Restoration preparation.

##### Illustrative Batch Planning

Consider a fictional migration involving 10,000 messages.

| Parameter | Value |
| --- | ---: |
| Total Messages | 10,000 |
| Pilot Batch Size | 50 |
| Maximum Production Batch Size | 500 |
| Remaining Production Messages | 9,950 |
| Production Batches | 20 |
| Total Batches Including Pilot | 21 |
| Final Production Batch Size | 450 |

This example illustrates progressive planning.

It does not impose mandatory batch sizes or
execution thresholds.

Actual batch sizes must account for:

- Operational risks.
- Provider limitations.
- Available resources.
- Applicable authorizations.
- Verification requirements.
- Restoration possibilities.

Successful execution of a pilot batch does not
independently demonstrate the relevance, accuracy
or safety of the entire migration.

Batch partitioning must not be used to circumvent
applicable cumulative restrictions.

#### 4.7.21. Restoration and Reversibility Assessment

Before executing a reorganization, MAYOMABO must
evaluate the extent to which intended modifications
may be reversed.

##### Reversibility Qualifications

| ID | Qualification | Description |
| --- | --- | --- |
| REV-01 | Fully Reversible | The operation is fully reversible under identified conditions. |
| REV-02 | Partially Reversible | Only part of the operation can be reversed. |
| REV-03 | Conditionally Reversible | The operation is reversible under specified conditions or during a limited period. |
| REV-04 | Reversibility Not Guaranteed | Reversibility cannot be guaranteed or determined. |
| REV-05 | Irreversible | The operation cannot be reversed. |

Reversibility qualifications must be accompanied by
the applicable restoration conditions and limitations.

For example, moving a message to the trash may
remain reversible only until the provider
automatically removes that message.

An operation must not be presented as fully
reversible when its restoration depends on
unverified assumptions.

Identifying an operation as irreversible does not
constitute authorization to execute it.

Fundamental MAYOMABO prohibitions remain applicable
regardless of the assigned reversibility qualification.

Restoration execution and reference state preservation
are further defined within DOM-11.

#### 4.7.22. Differential Execution Planning

Execution plans should favor necessary and authorized
state differences rather than complete replacement
of existing message states.

##### Illustrative Message Reclassification

Initial message state:

- Amazon.
- Purchases.
- Unread.
- In the inbox.

Intended modifications:

- Add Transactions / Orders.
- Add Digital / Computing and Hardware.
- Remove Amazon, subject to appropriate authorization.

Simulated message state:

- Purchases.
- Transactions / Orders.
- Digital / Computing and Hardware.
- Unread.
- In the inbox.

The read status and inbox membership remain unchanged.

Only explicitly intended and authorized modifications
may be executed.

##### Differential Planning Benefits

Differential planning supports:

- Preservation of unrelated information.
- Reduction of unintended modifications.
- More precise execution verification.
- Identification of operation dependencies.
- Preparation of differential restoration operations.

This approach must remain subject to the applicable
preservation and authorization rules.

#### 4.7.23. Operation Dependency Verification

Some operations may depend on the successful
completion of other operations.

For example, a category migration may require
the following sequence:

1. Create the required target categories.
2. Add the intended new classification associations.
3. Verify that the new associations are present.
4. Verify that removing old associations is authorized.
5. Remove the authorized obsolete associations.
6. Verify the resulting message state.

If adding or verifying the required new associations
fails, dependent removal operations must be blocked
for the affected elements.

The objective is to preserve existing information
and prevent unintended classification loss.

Dependency verification must account for the actual
results of prerequisite operations.

The applicable preservation guarantees are defined
in the [Business Rules](06-business-rules.md) document.

#### 4.7.24. Simulation and Plan Qualification

MAYOMABO must distinguish multiple independent
qualification dimensions.

| Dimension | Possible States |
| --- | --- |
| Simulation Execution | Pending, running, suspended, completed, canceled, failed |
| Coverage | Complete within the intended scope, partial, undetermined |
| Freshness | Current, potentially outdated, outdated |
| Plan Consistency | Unverified, compliant, anomalies detected |
| Plan Validity | Valid, requires reassessment, invalid |
| Authorization | Unauthorized, partially authorized, authorized, revoked, expired |

These dimensions must remain independent.

For example:

- A completed simulation may have partial coverage.
- A complete simulation may subsequently become outdated.
- A consistent plan may no longer be valid.
- A valid plan may remain unauthorized.
- A previously authorized plan may become prohibited
  following authorization revocation.

No single status must be interpreted as evidence
that all execution prerequisites are satisfied.

#### 4.7.25. Calculated Results and Statistical Estimates

MAYOMABO must distinguish results calculated from
known populations from statistical estimates and
extrapolations.

##### Illustrative Sampling-Based Simulation

| Indicator | Value |
| --- | ---: |
| Total Population | 10,000 |
| Analyzed Messages | 300 |
| Population Coverage | 3% |
| Classified Messages Within Sample | 270 |
| Observed Classification Coverage | 90% |

The observed classification coverage of 90% applies
to the analyzed sample.

It does not independently establish that 9,000
messages will be correctly classified across the
entire population.

Any extrapolation must account for:

- Sampling method.
- Sample representativeness.
- Population characteristics.
- Available reference information.
- Statistical limitations.

Classification coverage must not be confused with
classification accuracy.

The applicable sampling and evaluation principles
are further defined within DOM-03 and DOM-06.

#### 4.7.26. Simulation-to-Execution Comparison

After executing a plan, MAYOMABO must be capable
of comparing actual results with predicted
consequences.

##### Illustrative Execution Summary

| Operation | Planned | Executed | Difference |
| --- | ---: | ---: | ---: |
| Category Creation | 65 | 65 | 0 |
| Association Addition | 18,450 | 18,438 | -12 |
| Association Removal | 3,200 | 3,198 | -2 |
| Message Archiving | 5,400 | 5,390 | -10 |
| Move to Trash | 0 | 0 | 0 |

These values are fictional.

Discrepancies must be identifiable and explainable
whenever sufficient information is available.

Potential explanations include:

- Technical failures.
- External mailbox modifications.
- Operations blocked by protection mechanisms.
- Operations that have become unnecessary.

A discrepancy does not necessarily indicate an error.

It may result from the correct application of
a protection requirement.

Actual execution results must be based on appropriate
verification rather than solely on the acceptance
of operation requests by the provider.

#### 4.7.27. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-456 to FCT-466 | BSN-024, BSN-028, BSN-029, BSN-030, BSN-036, BSN-039 |
| FCT-467 to FCT-481 | BSN-003, BSN-009, BSN-017, BSN-026, BSN-028, BSN-047 |
| FCT-482 to FCT-498 | BSN-026, BSN-028, BSN-032, BSN-034, BSN-041, BSN-045, BSN-049 |
| FCT-499 to FCT-510 | BSN-028, BSN-034, BSN-038, BSN-041, BSN-042, BSN-044 |
| FCT-511 to FCT-521 | BSN-028, BSN-029, BSN-036, BSN-037, BSN-041, BSN-047 |
| FCT-522 to FCT-535 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-032, BSN-034 |
| FCT-536 to FCT-547 | BSN-016, BSN-026, BSN-028, BSN-029, BSN-031, BSN-032, BSN-039 |
| FCT-548 to FCT-558 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-034 |
| FCT-559 to FCT-567 | BSN-031, BSN-034, BSN-038, BSN-042 |
| FCT-568 to FCT-577 | BSN-027, BSN-033, BSN-034, BSN-048, BSN-049, BSN-050, BSN-054 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

#### 4.7.28. Operating Principles

| ID | Principle |
| --- | --- |
| SIM-P01 | A simulation must not result in any modification of the remote mailbox. |
| SIM-P02 | A simulation must respect information access and analysis authorizations. |
| SIM-P03 | Simulations must be associated with an identifiable reference state. |
| SIM-P04 | The versions of architectures, rules and parameters used must be identifiable. |
| SIM-P05 | Foreseeable consequences must be presented in an understandable manner. |
| SIM-P06 | Message, category and operation counts must be distinguished. |
| SIM-P07 | Calculated results must be distinguished from estimates and extrapolations. |
| SIM-P08 | Partial simulations must not be presented as exhaustive. |
| SIM-P09 | Risks, uncertainties and limitations must be explicitly disclosed. |
| SIM-P10 | Operations subject to mandatory simulation must not be able to bypass that requirement. |
| SIM-P11 | Simulation validation does not constitute execution authorization. |
| SIM-P12 | Authorizations must apply to an identified plan or an explicit preauthorization policy. |
| SIM-P13 | A significant plan modification must result in authorization reassessment. |
| SIM-P14 | Plan validity must be verified before execution. |
| SIM-P15 | Operations must respect their dependencies. |
| SIM-P16 | Modifications must be limited to necessary and authorized changes. |
| SIM-P17 | Large-scale migrations must be capable of being organized progressively. |
| SIM-P18 | Restoration possibilities and limitations must be evaluated beforehand. |
| SIM-P19 | Actual results must be capable of being compared with simulated results. |
| SIM-P20 | Significant discrepancies must be identifiable and explainable. |

#### 4.7.29. Relationships with Other Functional Domains

Simulation and planning interact with several
other functional domains.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, provider capabilities and applicable authorizations. |
| DOM-02 | Provides reference inventory information. |
| DOM-03 | Provides audit results, diagnoses and identified risks. |
| DOM-04 | Provides target architectures, categories and organizational constraints. |
| DOM-05 | Provides processing rules and their reference versions. |
| DOM-06 | Provides classification proposals and associated qualifications. |
| DOM-08 | Executes authorized plans and provides actual operation results. |
| DOM-09 | Uses simulation and planning capabilities during maintenance. |
| DOM-10 | Controls validation, authorization and supervision mechanisms. |
| DOM-11 | Supports reference state preservation, traceability and restoration. |
| DOM-12 | Provides statistical indicators and simulation reports. |
| DOM-13 | Supports exploration of simulations, scenarios and execution plans. |
| DOM-14 | Provides configuration and customization mechanisms. |
| DOM-15 | Establishes applicable security and confidentiality protections. |
| DOM-16 | Supports authorized export and portability of compatible simulation-related artifacts. |

These relationships must not result in unnecessary
duplication of feature definitions.

#### 4.7.30. Scope and Implementation Boundaries

The features identified within DOM-07 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope and implementation priorities
are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Mandatory simulation thresholds.
- Large-scale operation qualification criteria.
- Simulation algorithms.
- Sampling methods.
- Statistical extrapolation methods.
- Execution plan representation.
- Execution plan version numbering.
- Reference state representation.
- Simulation and plan validity periods.
- Batch size determination.
- Checkpoint mechanisms.
- Continuation and stop criteria.
- Dependency verification mechanisms.
- Risk assessment criteria.
- Reversibility assessment criteria.
- Preauthorization mechanisms.
- Resource and duration estimation mechanisms.
- Cost estimation mechanisms.

The applicable requirements and constraints are defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not impose
a specific simulation engine, scheduling mechanism,
dependency resolution algorithm, database representation
or execution plan serialization format.

#### 4.7.31. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Simulation Configuration | FCT-456 to FCT-466 | 11 |
| Simulation Execution | FCT-467 to FCT-481 | 15 |
| Consequence Analysis | FCT-482 to FCT-498 | 17 |
| Result Presentation | FCT-499 to FCT-510 | 12 |
| Scenario Management | FCT-511 to FCT-521 | 11 |
| Execution Plan Construction | FCT-522 to FCT-535 | 14 |
| Progressive Planning | FCT-536 to FCT-547 | 12 |
| Plan Validity and Updating | FCT-548 to FCT-558 | 11 |
| Simulation Operation Management | FCT-559 to FCT-567 | 9 |
| History and Preservation | FCT-568 to FCT-577 | 10 |
| **Total** | **FCT-456 to FCT-577** | **122** |

### 4.8. DOM-08 - Migration and Reorganization

#### 4.8.1. Purpose

Migration and reorganization constitute the functional
domain responsible for applying authorized modifications
to remote mailboxes.

This domain transforms validated and authorized
processing decisions into controlled, verifiable
operations.

Its principal objectives are:

- Deploying target classification architectures.
- Applying authorized classifications.
- Reorganizing existing messages.
- Preserving existing information.
- Supporting progressive execution.
- Managing interruptions and failures.
- Preventing unintended repetitive operations.
- Managing concurrent mailbox modifications.
- Verifying actual operation results.
- Supporting migration supervision and closure.

Migration mechanisms must comply with all applicable
fundamental protections, authorizations and execution
conditions.

#### 4.8.2. Migration Configuration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-578 | Migration Creation | Create a new migration operation. |
| FCT-579 | Migration Strategy Selection | Select an additive, progressive, complete, selective or hybrid migration strategy. |
| FCT-580 | Migration Scope Definition | Identify the accounts, messages and organizational elements concerned. |
| FCT-581 | Target Architecture Selection | Identify the target architecture and its reference version. |
| FCT-582 | Execution Plan Selection | Identify the execution plan and version intended for application. |
| FCT-583 | Migration Exclusion Configuration | Exclude specified messages, categories or operations. |
| FCT-584 | Preservation Configuration | Define additional information and message statuses that must remain unchanged. |
| FCT-585 | Execution Limit Configuration | Define applicable operational limits and restrictions. |
| FCT-586 | Migration Prerequisite Verification | Verify required dependencies, capabilities, authorizations and reference information. |
| FCT-587 | Migration Configuration Validation | Verify the consistency and applicability of the migration configuration. |

#### 4.8.3. Target Architecture Deployment

| ID | Feature | Description |
| --- | --- | --- |
| FCT-588 | Remote Category Creation | Create authorized remote categories required by the target architecture. |
| FCT-589 | Remote Category Renaming | Rename remote categories when supported and authorized. |
| FCT-590 | Remote Category Relocation | Modify category positions within supported organizational structures. |
| FCT-591 | Remote Hierarchy Deployment | Apply supported hierarchical relationships. |
| FCT-592 | Category Property Application | Apply supported and authorized category properties. |
| FCT-593 | Existing Category Reuse | Reuse compatible remote categories without unnecessary duplication. |
| FCT-594 | Provider Mapping Application | Apply the validated mappings between logical categories and remote representations. |
| FCT-595 | Partial Architecture Deployment | Deploy only the authorized portion of a target architecture. |
| FCT-596 | Deployment Dependency Verification | Verify that required remote categories exist before dependent operations are executed. |
| FCT-597 | Deployment Result Verification | Verify the remote organizational structure actually obtained. |

#### 4.8.4. Classification Application

| ID | Feature | Description |
| --- | --- | --- |
| FCT-598 | Individual Classification Application | Apply authorized classification associations to a specified message. |
| FCT-599 | Collective Classification Application | Apply authorized classifications to multiple messages. |
| FCT-600 | Category Association Addition | Add intended classification associations. |
| FCT-601 | Category Association Removal | Remove explicitly authorized classification associations. |
| FCT-602 | Multidimensional Classification Application | Apply associations belonging to multiple classification dimensions. |
| FCT-603 | Hierarchical Classification Application | Apply associations resulting from configured hierarchical relationships. |
| FCT-604 | Differential Classification Application | Apply only necessary and authorized association changes. |
| FCT-605 | Existing Association Preservation | Preserve associations unrelated to the intended modifications. |
| FCT-606 | Replacement Association Verification | Verify required replacement associations before removing previous associations. |
| FCT-607 | Redundant Association Operation Prevention | Avoid unnecessary modifications when the intended association state already exists. |
| FCT-608 | Classification Application Verification | Verify that authorized classification associations have been effectively applied. |

#### 4.8.5. Message Reorganization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-609 | Message Archiving | Archive messages within the authorized scope. |
| FCT-610 | Inbox Restoration | Return authorized messages to the inbox. |
| FCT-611 | Message Relocation | Move messages between supported remote locations. |
| FCT-612 | Read Status Modification | Apply explicitly authorized read or unread status changes. |
| FCT-613 | Importance Status Modification | Apply explicitly authorized importance status changes. |
| FCT-614 | Move to Trash | Move messages to the trash subject to applicable protections and specific authorization. |
| FCT-615 | Combined Reorganization | Apply compatible and authorized organizational modifications. |
| FCT-616 | Unrelated Status Preservation | Preserve message statuses unrelated to intended operations. |
| FCT-617 | Message Information Preservation | Preserve message contents, attachments and original communication information. |
| FCT-618 | Reorganization Result Verification | Verify the actual results of authorized message reorganization operations. |

Permanent message deletion and emptying the trash
are prohibited operations.

#### 4.8.6. Progressive Execution and Batch Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-619 | Migration Initiation | Initiate execution of an admissible migration plan. |
| FCT-620 | Pilot Batch Execution | Execute the authorized pilot batch. |
| FCT-621 | Production Batch Execution | Execute authorized production batches. |
| FCT-622 | Operation Sequence Enforcement | Respect the execution order and dependencies defined in the plan. |
| FCT-623 | Checkpoint Management | Establish and preserve intermediate execution checkpoints. |
| FCT-624 | Intermediate Verification | Perform the verification required between batches. |
| FCT-625 | Intermediate Validation Enforcement | Wait for required intermediate validations before continuing. |
| FCT-626 | Continuation Condition Enforcement | Continue execution only when applicable conditions are satisfied. |
| FCT-627 | Stop Condition Enforcement | Suspend or stop execution when applicable stop conditions are reached. |
| FCT-628 | Provider Rate Adaptation | Adapt execution rates to applicable provider limitations. |
| FCT-629 | Resource Limit Enforcement | Respect configured resource and concurrency limits. |
| FCT-630 | Cumulative Operation Limit Enforcement | Enforce applicable limits across batches and related operations. |
| FCT-631 | Completed Work Preservation | Preserve completed and verified work throughout progressive execution. |

#### 4.8.7. Operation Verification

| ID | Feature | Description |
| --- | --- | --- |
| FCT-632 | Pre-Execution State Verification | Verify relevant current remote states before execution. |
| FCT-633 | Execution Authorization Verification | Verify that intended operations remain authorized. |
| FCT-634 | Execution Dependency Verification | Verify that required prerequisite operations have succeeded. |
| FCT-635 | Operation Intent Recording | Record intended modifications before performing remote operations. |
| FCT-636 | Restoration Reference Verification | Verify the availability of required restoration reference information. |
| FCT-637 | Provider Response Evaluation | Evaluate responses returned by the provider without assuming effective success. |
| FCT-638 | Effective Result Verification | Verify the remote state actually obtained. |
| FCT-639 | Expected Result Comparison | Compare observed results with intended operation results. |
| FCT-640 | Protected Information Verification | Verify the preservation of relevant protected information. |
| FCT-641 | Operation Discrepancy Detection | Identify differences between intended and observed results. |
| FCT-642 | Operation Result Qualification | Distinguish verified success, partial results, failures and uncertain results. |
| FCT-643 | Unnecessary Operation Identification | Identify operations whose intended result is already satisfied. |
| FCT-644 | Dependent Operation Blocking | Prevent dependent operations when mandatory prerequisites are not satisfied. |

#### 4.8.8. Error and Interruption Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-645 | Execution Error Detection | Identify errors encountered during migration. |
| FCT-646 | Execution Error Qualification | Distinguish technical failures, authorization failures, conflicts and uncertain results. |
| FCT-647 | Error Isolation | Isolate affected operations whenever safe continuation remains possible. |
| FCT-648 | Failed Operation Retry | Retry failed operations according to applicable recovery policies. |
| FCT-649 | Uncertain Result Reconciliation | Verify actual remote states before retrying operations with uncertain outcomes. |
| FCT-650 | Repeated Failure Detection | Identify recurring failures requiring processing suspension. |
| FCT-651 | Connectivity Interruption Management | Suspend or retry affected operations according to the applicable policy. |
| FCT-652 | Authorization Interruption Management | Suspend operations affected by expired or revoked authorizations. |
| FCT-653 | Migration Suspension | Temporarily suspend the initiation of new migration operations. |
| FCT-654 | Migration Resumption | Resume an interrupted migration while preserving verified work. |
| FCT-655 | Application Interruption Recovery | Recover migration progress after application closure or system interruption. |
| FCT-656 | Migration Cancellation | Permanently terminate the current migration execution. |
| FCT-657 | In-Flight Operation Reconciliation | Determine the results of already initiated operations when verification remains authorized. |
| FCT-658 | Recovery Prerequisite Verification | Reevaluate states, dependencies and authorizations before resuming execution. |

#### 4.8.9. Concurrent Modification Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-659 | Concurrent Modification Detection | Identify external modifications affecting intended operations. |
| FCT-660 | Unrelated Modification Preservation | Preserve concurrent modifications unrelated to the migration. |
| FCT-661 | Concurrent Status Modification Management | Preserve externally modified message statuses unless an applicable authorized operation requires otherwise. |
| FCT-662 | Concurrent Association Modification Management | Identify external association changes that may affect intended classifications. |
| FCT-663 | Required Category Unavailability Detection | Identify missing or inaccessible categories required by pending operations. |
| FCT-664 | Message Unavailability Detection | Identify messages that have become inaccessible. |
| FCT-665 | Affected Decision Reassessment | Reevaluate operations affected by concurrent modifications. |
| FCT-666 | Concurrent Conflict Identification | Identify incompatible external and intended modifications. |
| FCT-667 | Concurrent Conflict Resolution | Apply authorized conflict resolution policies. |
| FCT-668 | Unresolved Conflict Abstention | Prevent execution when a relevant concurrent conflict cannot be safely resolved. |

#### 4.8.10. Legacy Organization Cleanup

| ID | Feature | Description |
| --- | --- | --- |
| FCT-669 | Cleanup Operation Creation | Establish a cleanup operation independently of the migration itself. |
| FCT-670 | Legacy Category Selection | Identify previous categories potentially concerned by cleanup. |
| FCT-671 | Legacy Association Identification | Identify existing associations affected by intended cleanup. |
| FCT-672 | Cleanup Dependency Identification | Identify rules, categories and other elements depending on legacy organization. |
| FCT-673 | Classification Information Preservation Verification | Verify that relevant classification information has been preserved. |
| FCT-674 | Cleanup Simulation Enforcement | Require applicable preliminary simulations before cleanup execution. |
| FCT-675 | Cleanup Authorization Verification | Verify specific authorizations required for intended cleanup operations. |
| FCT-676 | Legacy Association Removal | Remove authorized obsolete classification associations. |
| FCT-677 | Legacy Category Deletion | Delete authorized obsolete remote categories when message preservation is guaranteed. |
| FCT-678 | Empty Category Relevance Verification | Evaluate whether empty categories remain useful for future processing. |
| FCT-679 | Provider Deletion Consequence Verification | Verify the provider-specific consequences of removing organizational elements. |
| FCT-680 | Cleanup Result Verification | Verify cleanup results and the preservation of affected messages. |

#### 4.8.11. Migration Supervision

| ID | Feature | Description |
| --- | --- | --- |
| FCT-681 | Migration Progress Monitoring | Present the current progress of migration execution. |
| FCT-682 | Batch Progress Monitoring | Present the current batch and overall batch progression. |
| FCT-683 | Operation Status Monitoring | Distinguish pending, running, verified, failed, blocked, skipped and suspended operations. |
| FCT-684 | Effective Modification Monitoring | Present counts of modifications actually performed and verified. |
| FCT-685 | Migration Error Monitoring | Present detected errors and affected elements. |
| FCT-686 | Migration Inspection | Enable detailed inspection of individual operations and their results. |
| FCT-687 | Remaining Duration Estimation | Estimate remaining migration duration whenever possible. |
| FCT-688 | Resource Consumption Monitoring | Present relevant execution resource consumption. |
| FCT-689 | Migration Intervention Controls | Provide applicable suspension, resumption and stop controls. |
| FCT-690 | Required Intervention Identification | Identify situations requiring user intervention before execution can continue. |

#### 4.8.12. Migration Closure and Reporting

| ID | Feature | Description |
| --- | --- | --- |
| FCT-691 | Final Migration Verification | Verify the actual results of the migration within its intended scope. |
| FCT-692 | Authorized Plan Comparison | Compare verified results with the authorized execution plan. |
| FCT-693 | Outstanding Operation Identification | Identify operations that remain incomplete, blocked or unverified. |
| FCT-694 | Final Preservation Verification | Verify applicable message and information preservation requirements. |
| FCT-695 | Final Anomaly Identification | Identify unresolved anomalies and discrepancies. |
| FCT-696 | Migration Result Qualification | Assign an explicit final qualification to the migration. |
| FCT-697 | Restoration Possibility Presentation | Present available restoration mechanisms and their limitations. |
| FCT-698 | Migration Summary Generation | Generate a summary of performed operations, results and limitations. |
| FCT-699 | Migration History Association | Associate migration results with the applicable execution references and history. |
| FCT-700 | Migration Closure | Close the migration while preserving required results, references and unresolved issues. |

#### 4.8.13. Fundamental Functional Orientations

The following ten orientations govern migration
and reorganization capabilities.

| ID | Orientation |
| --- | --- |
| MIG-O01 | Multiple migration strategies, with an additive approach recommended by default for an initial large-scale reorganization. |
| MIG-O02 | Preservation of previous classifications until replacement classifications have been verified. |
| MIG-O03 | Preliminary intent recording, controlled execution and operation verification. |
| MIG-O04 | Resumption of interrupted migrations without losing valid work. |
| MIG-O05 | Idempotence and prevention of unintended repetitive operations. |
| MIG-O06 | Detection and management of concurrent modifications. |
| MIG-O07 | Default preservation of messages, attachments and unrelated statuses. |
| MIG-O08 | Legacy category cleanup performed independently of migration. |
| MIG-O09 | Real-time migration supervision and control. |
| MIG-O10 | Final verification and explicit result qualification. |

#### 4.8.14. Migration Strategies

MAYOMABO distinguishes five migration strategies.

| ID | Strategy | Description |
| --- | --- | --- |
| MIG-S01 | Additive | Introduce the new organization without removing the previous organization. |
| MIG-S02 | Progressive | Introduce the new organization and progressively remove obsolete elements. |
| MIG-S03 | Complete | Migrate the entire selected scope toward a target organization. |
| MIG-S04 | Selective | Reorganize only specified messages or categories. |
| MIG-S05 | Hybrid | Combine multiple strategies across different mailbox areas. |

##### Recommended Initial Strategy

An additive migration should constitute the recommended
default strategy for an initial large-scale reorganization.

This approach enables users to evaluate the new
organization while preserving existing classification
information.

It reflects the approach used during the initial
Gmail experiment.

The recommended strategy must not constitute an
imposed organizational policy.

##### Strategy Boundaries

Selecting a migration strategy does not independently
authorize any associated operation.

In particular, selecting a complete migration must
not imply authorization to:

- Remove existing categories.
- Remove existing classification associations.
- Archive messages.
- Modify message statuses.
- Move messages to the trash.

All intended operations remain subject to applicable
simulation, validation and authorization requirements.

#### 4.8.15. Preservation of Existing Classifications

MAYOMABO must favor the addition and verification
of replacement classifications before removing
previous classifications.

##### Illustrative Progressive Migration

Initial classification:

- Amazon.
- Purchases.

Intermediate classification:

- Amazon.
- Purchases.
- Transactions / Orders.
- Digital / Computing.

After verification and authorized removal:

- Transactions / Orders.
- Digital / Computing.

Previous associations must not be removed solely
because replacement associations have been proposed.

Their removal requires:

- Sufficient preservation of relevant information.
- Verification of applicable replacement associations.
- Satisfaction of operation dependencies.
- Applicable execution authorization.

If a required replacement operation fails, dependent
removal operations must remain blocked.

#### 4.8.16. Controlled Operation Execution

Each operation or coherent group of operations
must follow an appropriate control process.

| Stage | Name | Purpose |
| --- | --- | --- |
| 1 | Preliminary Verification | Verify current states, authorizations and dependencies. |
| 2 | Intent Recording | Preserve intended modifications and required restoration information. |
| 3 | Execution | Apply only admissible and authorized modifications. |
| 4 | Result Verification | Verify the actual remote state obtained. |
| 5 | Result Recording | Record results, errors and discrepancies. |

The operation must not proceed when a mandatory
prerequisite cannot be satisfied.

Provider acceptance of an operation request does
not independently establish effective success.

The actual result must be verified.

##### Differential Execution

Execution must favor the application of necessary
and authorized state differences.

Unrelated classifications, message properties and
external modifications must be preserved.

Complete replacement of an existing message state
must not be used when it would introduce unnecessary
or unauthorized modifications.

#### 4.8.17. Interruption and Failure Management

Migration execution must account for potentially
extended processing durations and external dependencies.

| Situation | Expected Behavior |
| --- | --- |
| Internet Connectivity Loss | Suspend or retry affected operations according to the applicable policy. |
| MAYOMABO Closure | Preserve required execution information and support subsequent resumption. |
| Authorization Expiration | Suspend affected operations. |
| Provider Rate Limitation | Adapt the execution rate within applicable limits. |
| Operation Failure | Record the failure and block dependent operations. |
| Uncertain Operation Result | Verify the actual remote state before retrying. |
| Repeated Anomalies | Suspend affected processing according to applicable stop conditions. |
| User Stop Request | Stop initiating new operations and reconcile operations already in progress when authorized. |

Completed and verified work must be preserved.

##### Resumption Requirements

Before resuming an interrupted migration, MAYOMABO
must verify:

- Applicable execution authorizations.
- Continued plan validity.
- Relevant current remote states.
- Completed and verified operations.
- Operations with uncertain results.
- Remaining operation dependencies.
- Applicable resource and execution limits.

Resumption must not blindly repeat previously
performed operations.

##### Cancellation and Restoration

Canceling a migration must not automatically trigger
restoration of previous modifications.

Restoration constitutes a distinct operation subject
to applicable requirements and authorizations.

Restoration mechanisms are defined primarily within
DOM-11.

#### 4.8.18. Idempotence and Repetition Prevention

Migration operations must be designed to avoid
unintended additional modifications when repeated.

An operation is idempotent when repeating it after
its intended result has been achieved does not
produce additional unintended effects.

##### Illustrative Association Addition

Intended operation:

Add Documents / Invoices to a message.

| Attempt | Previous State | Result |
| --- | --- | --- |
| 1 | Association absent | Association added. |
| 2 | Association already present | No additional modification required. |
| 3 | Association already present | No additional modification required. |

The intended association is present after the
first successful operation.

Subsequent attempts must not produce unnecessary
additional modifications.

##### Uncertain Operation Outcomes

When direct idempotence cannot be guaranteed,
MAYOMABO must use appropriate verification and
reconciliation mechanisms.

An interrupted or uncertain request must not be
automatically interpreted as an unsuccessful request.

The actual remote state must be investigated before
a potentially consequential retry.

#### 4.8.19. Concurrent Modification Management

Users must remain capable of using their mailboxes
during migration whenever provider capabilities permit.

Concurrent modifications may originate from:

- The user.
- Native provider filters.
- Other authorized applications.
- Other MAYOMABO operations.
- Provider-side processing.

MAYOMABO must not blindly overwrite concurrent
modifications.

##### Concurrent Modification Policy

| Detected Modification | Expected Behavior |
| --- | --- |
| Addition of an Unrelated Category | Preserve the new association. |
| Read Status Modification | Preserve the new status unless an applicable authorized operation requires otherwise. |
| Manual Removal of a Target Category Association | Identify a potential conflict. |
| Deletion of a Required Category | Suspend dependent operations. |
| Message Becoming Inaccessible | Report its unavailability. |
| Modification Affecting a Classification Decision | Reevaluate affected operations. |

Unresolved conflicts must favor safe abstention.

Concurrent modification management must account for
provider capabilities and the limitations of available
verification mechanisms.

MAYOMABO must not claim guarantees against concurrent
modifications that cannot be technically established.

#### 4.8.20. Default Message Preservation Policy

By default, migration must modify only information
necessary for the intended organization.

| Information or Property | Default Policy |
| --- | --- |
| Message Body | Preserve. |
| Attachments | Preserve. |
| Original Sender and Recipient Information | Preserve. |
| Original Message Dates | Preserve. |
| Read Status | Preserve. |
| Importance Status | Preserve. |
| Inbox Membership | Preserve. |
| Unrelated Classification Associations | Preserve. |
| Move to Trash | Prohibited without specific authorization. |
| Permanent Message Deletion | Always prohibited. |
| Emptying the Trash | Always prohibited. |

Modifiable statuses may be changed through specific
operations when those operations are explicitly
authorized.

Fundamental preservation requirements must remain
applicable regardless of the selected migration
strategy or autonomy level.

#### 4.8.21. Legacy Organization Cleanup

Legacy organization cleanup must constitute an
operation distinct from migration.

Its principal functional stages are:

1. Inventory previous categories.
2. Identify their associations and dependencies.
3. Verify preservation of relevant classification
   information.
4. Simulate intended removal operations.
5. Obtain or verify applicable authorizations.
6. Remove authorized obsolete associations.
7. Verify actual results.
8. Remove obsolete categories when authorized and
   compatible with message preservation requirements.

##### Empty Category Evaluation

An empty category must not automatically be
considered unnecessary.

It may remain relevant for:

- Future messages.
- Existing classification rules.
- Intended organizational structures.
- User-defined organizational requirements.

##### Provider-Specific Consequences

Removing a label and removing a folder may have
different consequences depending on the provider.

MAYOMABO must verify the consequences of the
intended operation before execution.

Category deletion must be blocked when applicable
message preservation guarantees cannot be satisfied.

#### 4.8.22. Migration Supervision and Control

Users must be capable of monitoring and controlling
ongoing migrations.

##### Illustrative Migration Progress

| Indicator | Value |
| --- | ---: |
| Messages Within Scope | 10,000 |
| Processed and Verified | 6,420 |
| Awaiting Verification | 50 |
| Failed | 10 |
| Remaining | 3,520 |
| Current Batch | 13 / 20 |
| Added Associations | 14,382 |
| Removed Associations | 0 |
| Messages Moved to Trash | 0 |

In this fictional example, 64.8% of the messages
have reached an initial processing outcome.

However, only 64.2% have been processed and verified.

These indicators must remain distinguishable.

##### Available Controls

Migration supervision must provide applicable controls
for:

- Suspending execution.
- Inspecting operations.
- Resuming suspended execution.
- Stopping execution.

Stopping execution must prevent the initiation of
new operations.

Operations already submitted to the provider may
require subsequent reconciliation.

An immediate interruption of every in-flight operation
must not be guaranteed when provider capabilities
do not support it.

#### 4.8.23. Operation Status Qualification

Migration operation statuses must distinguish
execution progress from result verification.

The following status dimensions constitute a proposed
functional representation.

| Dimension | Possible States |
| --- | --- |
| Execution | Pending, running, suspended, completed, canceled, failed, blocked, skipped |
| Verification | Unverified, pending verification, verified, discrepancy detected, indeterminate |

These dimensions must remain independent.

For example:

- A submitted operation may remain unverified.
- A completed request may produce an unexpected result.
- A failed request may require remote state reconciliation.
- A blocked operation may result from correct application
  of a protection requirement.
- A skipped operation may already have its intended
  result satisfied.

The definitive status representation remains subject
to subsequent specification and consistency review
with other functional domains.

#### 4.8.24. Final Migration Verification and Closure

A migration must not be considered successful solely
because all requests have been submitted to the
provider.

Final verification must account for:

- Intended operations.
- Effectively performed operations.
- Verified results.
- Unresolved discrepancies.
- Incomplete operations.
- Protected information.
- Applicable restoration possibilities.

##### Final Migration Qualifications

| Qualification | Description |
| --- | --- |
| Successful | All intended operations have been performed and verified. |
| Partially Successful | Only part of the intended operations has been performed and verified. |
| Failed | The migration has not achieved its objectives. |
| Canceled | Migration execution has been permanently interrupted. |
| Indeterminate | Available information is insufficient to establish a reliable conclusion. |

Final qualifications must be accompanied by sufficient
information to understand the actual results.

Cancellation does not imply that previously completed
operations have been reversed.

##### Technical and Semantic Quality

Technical execution quality must remain distinct from
semantic classification quality.

A technically successful migration establishes that
the intended modifications were effectively applied
and verified.

It does not independently establish that the underlying
classification decisions were semantically correct.

Classification quality evaluation is defined primarily
within DOM-05 and DOM-06.

#### 4.8.25. User Need Traceability

The following grouped traceability relationships are
proposed during the individualization of DOM-08.

They are derived from the previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-578 to FCT-587 | BSN-009, BSN-026, BSN-028, BSN-029, BSN-030, BSN-036, BSN-039 |
| FCT-588 to FCT-597 | BSN-005, BSN-009, BSN-026, BSN-034, BSN-036, BSN-051, BSN-053 |
| FCT-598 to FCT-608 | BSN-007, BSN-008, BSN-009, BSN-016, BSN-026, BSN-034 |
| FCT-609 to FCT-618 | BSN-003, BSN-009, BSN-016, BSN-026, BSN-030, BSN-034 |
| FCT-619 to FCT-631 | BSN-016, BSN-026, BSN-029, BSN-030, BSN-031, BSN-034 |
| FCT-632 to FCT-644 | BSN-026, BSN-027, BSN-030, BSN-032, BSN-033, BSN-034 |
| FCT-645 to FCT-658 | BSN-026, BSN-031, BSN-033, BSN-034, BSN-042 |
| FCT-659 to FCT-668 | BSN-009, BSN-026, BSN-030, BSN-034, BSN-035 |
| FCT-669 to FCT-680 | BSN-006, BSN-009, BSN-011, BSN-026, BSN-028, BSN-029, BSN-032 |
| FCT-681 to FCT-690 | BSN-027, BSN-031, BSN-033, BSN-034, BSN-038, BSN-042 |
| FCT-691 to FCT-700 | BSN-026, BSN-032, BSN-033, BSN-034, BSN-048, BSN-049 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

#### 4.8.26. Relationships with Other Functional Domains

Migration and reorganization interact with several
other functional domains.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, provider capabilities and applicable authorizations. |
| DOM-02 | Provides reference inventory information and mailbox state information. |
| DOM-03 | Provides audit results and organizational diagnoses. |
| DOM-04 | Defines target architectures, categories and organizational constraints. |
| DOM-05 | Provides applicable rules and processing decisions. |
| DOM-06 | Provides validated classification proposals. |
| DOM-07 | Provides simulations, execution plans, dependencies and progressive planning. |
| DOM-09 | Reuses authorized execution capabilities during maintenance. |
| DOM-10 | Controls applicable validation, authorization and supervision mechanisms. |
| DOM-11 | Provides operation traceability, reference state preservation and restoration mechanisms. |
| DOM-12 | Provides migration statistics, indicators and reports. |
| DOM-13 | Supports exploration of migrations and associated operations. |
| DOM-14 | Provides configuration and customization mechanisms. |
| DOM-15 | Establishes applicable security and confidentiality protections. |
| DOM-16 | Supports authorized export and portability of migration-related artifacts. |

These relationships must not result in unnecessary
duplication of feature definitions.

#### 4.8.27. Scope and Implementation Boundaries

The features identified within DOM-08 describe the
overall target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope and implementation priorities
are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Remote operation execution mechanisms.
- Provider-specific operation capabilities.
- Operation intent representation.
- Execution checkpoint representation.
- Operation status representation.
- Interruption recovery mechanisms.
- Idempotence and reconciliation mechanisms.
- Retry policies and limits.
- Concurrent modification detection mechanisms.
- Conflict resolution mechanisms.
- Batch execution mechanisms.
- Provider rate adaptation mechanisms.
- Stop and continuation thresholds.
- Remote state verification mechanisms.
- Migration result qualification criteria.

The applicable requirements and constraints are defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not impose
a specific execution engine, transaction mechanism,
task queue, concurrency model, database representation
or provider integration technology.

#### 4.8.28. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Migration Configuration | FCT-578 to FCT-587 | 10 |
| Target Architecture Deployment | FCT-588 to FCT-597 | 10 |
| Classification Application | FCT-598 to FCT-608 | 11 |
| Message Reorganization | FCT-609 to FCT-618 | 10 |
| Progressive Execution and Batch Management | FCT-619 to FCT-631 | 13 |
| Operation Verification | FCT-632 to FCT-644 | 13 |
| Error and Interruption Management | FCT-645 to FCT-658 | 14 |
| Concurrent Modification Management | FCT-659 to FCT-668 | 10 |
| Legacy Organization Cleanup | FCT-669 to FCT-680 | 12 |
| Migration Supervision | FCT-681 to FCT-690 | 10 |
| Migration Closure and Reporting | FCT-691 to FCT-700 | 10 |
| **Total** | **FCT-578 to FCT-700** | **123** |

### 4.9. DOM-09 - Continuous Maintenance

#### 4.9.1. Purpose

Continuous maintenance enables MAYOMABO to preserve
and progressively improve mailbox organization over time.

The application must not be limited to occasional
reorganization of existing messages.

Its principal maintenance objectives are:

- Processing new and modified communications.
- Maintaining organizational consistency.
- Limiting unnecessary mailbox clutter.
- Updating pending actions and follow-up situations.
- Monitoring classification quality.
- Monitoring rule relevance.
- Identifying organizational degradation.
- Maintaining synchronization with remote mailboxes.
- Controlling autonomous processing.
- Providing periodic activity reports.

Maintenance must remain configurable and subject
to applicable authorizations, autonomy levels,
resource limits and fundamental protections.

#### 4.9.2. Maintenance Policy Configuration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-701 | Maintenance Policy Creation | Define a new maintenance policy. |
| FCT-702 | Maintenance Policy Modification | Modify the parameters of an existing policy. |
| FCT-703 | Maintenance Policy Duplication | Create a policy from an existing configuration. |
| FCT-704 | Maintenance Policy Removal | Remove a maintenance policy without automatically modifying the mailbox. |
| FCT-705 | Account-Specific Configuration | Define maintenance policies independently for each account. |
| FCT-706 | Maintenance Type Selection | Select the maintenance types to be performed. |
| FCT-707 | Maintenance Scope Definition | Define the messages, categories and other elements concerned. |
| FCT-708 | Maintenance Exclusion Configuration | Exclude specified elements or operations. |
| FCT-709 | Maintenance Autonomy Configuration | Define autonomy levels independently for each processing type. |
| FCT-710 | Maintenance Rule Selection | Identify the validated rules available for maintenance. |
| FCT-711 | Maintenance Policy Verification | Verify policy consistency, dependencies and applicable authorizations. |
| FCT-712 | Maintenance Policy Activation | Enable a validated maintenance policy within its authorized scope. |
| FCT-713 | Maintenance Policy Deactivation | Disable a policy without deleting its definition or reversing previous operations. |

#### 4.9.3. Scheduling and Processing Triggers

| ID | Feature | Description |
| --- | --- | --- |
| FCT-714 | Manual Maintenance Trigger | Enable the user to initiate maintenance on demand. |
| FCT-715 | Scheduled Maintenance | Define maintenance execution schedules. |
| FCT-716 | Recurring Maintenance | Define recurring processing frequencies. |
| FCT-717 | Event-Based Maintenance | Trigger maintenance following identifiable events. |
| FCT-718 | Continuous Maintenance Monitoring | Monitor mailbox changes according to configured policies. |
| FCT-719 | Trigger Configuration | Define the circumstances under which maintenance may begin. |
| FCT-720 | Execution Period Configuration | Restrict processing to specified time periods. |
| FCT-721 | Maintenance Priority Configuration | Define relative processing priorities. |
| FCT-722 | Deferred Maintenance | Postpone processing when required conditions are not satisfied. |
| FCT-723 | Missed Schedule Detection | Identify scheduled maintenance that could not be performed. |
| FCT-724 | Duplicate Trigger Prevention | Prevent overlapping triggers from causing unintended repetitive processing. |
| FCT-725 | Trigger History | Provide access to significant maintenance triggering events. |

#### 4.9.4. Monitoring and Differential Synchronization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-726 | New Message Detection | Identify messages received since the last valid synchronization. |
| FCT-727 | Modified Message Detection | Identify changes affecting previously inventoried messages. |
| FCT-728 | Category Change Detection | Identify remote category creations, modifications and removals. |
| FCT-729 | Association Change Detection | Identify modifications to message classification associations. |
| FCT-730 | Status Change Detection | Identify changes to accessible message statuses. |
| FCT-731 | Differential Synchronization | Update local information using identifiable remote changes. |
| FCT-732 | Synchronization Reference Preservation | Preserve references required for subsequent differential synchronization. |
| FCT-733 | Synchronization Gap Detection | Identify missing or incomplete change information. |
| FCT-734 | Synchronization Consistency Verification | Verify consistency between relevant local and remote information. |
| FCT-735 | Affected Element Identification | Identify elements requiring maintenance following detected changes. |
| FCT-736 | Unchanged Element Exclusion | Avoid unnecessary reprocessing of unaffected elements. |
| FCT-737 | Expanded Synchronization | Perform broader synchronization when differential mechanisms are insufficient. |

#### 4.9.5. Classification of New Communications

| ID | Feature | Description |
| --- | --- | --- |
| FCT-738 | New Communication Classification | Classify newly detected messages using applicable mechanisms. |
| FCT-739 | Modified Communication Reassessment | Reevaluate messages affected by relevant changes. |
| FCT-740 | Maintenance Rule Evaluation | Evaluate rules authorized for maintenance processing. |
| FCT-741 | Progressive Maintenance Analysis | Adapt analysis depth to classification requirements and available authorizations. |
| FCT-742 | Unrecognized Communication Detection | Identify messages that cannot be classified using existing mechanisms. |
| FCT-743 | Uncertain Classification Management | Submit uncertain classifications for additional analysis or human intervention when required. |
| FCT-744 | Maintenance Classification Validation | Verify classification proposals before their application. |
| FCT-745 | Authorized Classification Application | Initiate application of admissible maintenance classifications through DOM-08. |
| FCT-746 | Maintenance Reclassification | Reevaluate existing classifications when relevant circumstances change. |
| FCT-747 | Classification Processing Status Tracking | Distinguish processed, pending, uncertain, blocked and failed classifications. |

#### 4.9.6. Organizational Maintenance

| ID | Feature | Description |
| --- | --- | --- |
| FCT-748 | Organizational Consistency Monitoring | Monitor compliance with the reference classification architecture. |
| FCT-749 | Unclassified Message Monitoring | Identify messages lacking relevant classifications. |
| FCT-750 | Overloaded Category Detection | Identify categories exhibiting potentially excessive or heterogeneous content. |
| FCT-751 | Unused Category Detection | Identify categories exhibiting limited or absent usage. |
| FCT-752 | Organizational Redundancy Detection | Identify potentially redundant organizational elements. |
| FCT-753 | Inbox Accumulation Monitoring | Monitor changes in inbox volume and composition. |
| FCT-754 | Recurring Communication Monitoring | Identify recurring communications contributing to mailbox accumulation. |
| FCT-755 | Clutter Reduction Proposal | Propose appropriate processing of secondary or unwanted communications. |
| FCT-756 | Authorized Clutter Reduction | Initiate admissible clutter reduction operations through DOM-08. |
| FCT-757 | Organizational Degradation Detection | Identify indicators suggesting deterioration of mailbox organization. |
| FCT-758 | Organizational Improvement Recommendation | Recommend adaptations to the existing organization. |
| FCT-759 | Targeted Organizational Reassessment | Initiate reassessment of affected organizational elements. |

#### 4.9.7. Pending Action and Follow-Up Maintenance

| ID | Feature | Description |
| --- | --- | --- |
| FCT-760 | Pending Action Monitoring | Monitor communications associated with pending actions. |
| FCT-761 | Follow-Up Situation Monitoring | Monitor communications associated with ongoing situations. |
| FCT-762 | Deadline Monitoring | Identify relevant approaching or elapsed deadlines. |
| FCT-763 | Response Detection | Identify accessible communications that may constitute responses to pending requests. |
| FCT-764 | Situation Evolution Detection | Identify relevant changes in ongoing communication contexts. |
| FCT-765 | Pending Action Reassessment | Reevaluate whether a previously identified action remains necessary. |
| FCT-766 | Follow-Up Status Proposal | Propose updated operational classifications. |
| FCT-767 | Follow-Up Closure Proposal | Propose closure when sufficient supporting information exists. |
| FCT-768 | Uncertain Follow-Up Management | Preserve uncertainty when the current situation cannot be reliably determined. |
| FCT-769 | Authorized Follow-Up Update | Apply admissible operational classification changes through DOM-08. |

#### 4.9.8. Rule and Quality Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-770 | Classification Quality Monitoring | Monitor available classification quality indicators. |
| FCT-771 | Classification Coverage Monitoring | Monitor the proportion of communications receiving usable classifications. |
| FCT-772 | Classification Uncertainty Monitoring | Monitor changes in uncertain and indeterminate classifications. |
| FCT-773 | User Correction Monitoring | Identify changes in the frequency and nature of user corrections. |
| FCT-774 | Rule Relevance Monitoring | Monitor whether existing rules remain appropriate. |
| FCT-775 | Rule Conflict Monitoring | Identify recurring or increasing conflicts between rules. |
| FCT-776 | Rule Error Monitoring | Identify rules frequently associated with processing errors. |
| FCT-777 | Recurring Classification Error Detection | Identify repeated classification problems. |
| FCT-778 | Quality Degradation Detection | Identify significant deterioration in available quality indicators. |
| FCT-779 | Rule Reassessment Recommendation | Recommend verification or revision of existing rules. |
| FCT-780 | New Rule Recommendation | Identify recurring situations that may justify additional rules. |
| FCT-781 | Preventive Rule Suspension | Initiate suspension of problematic rules according to applicable policies. |

#### 4.9.9. Notification Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-782 | Maintenance Notification Generation | Generate notifications concerning relevant maintenance events. |
| FCT-783 | Notification Severity Qualification | Qualify notifications according to their importance and required intervention. |
| FCT-784 | Informational Notification Management | Present routine maintenance information. |
| FCT-785 | Intervention Notification Management | Notify the user when a decision or authorization is required. |
| FCT-786 | Warning Notification Management | Notify the user of significant anomalies or approaching limits. |
| FCT-787 | Critical Alert Management | Notify the user of critical situations according to a specific alert policy. |
| FCT-788 | Notification Frequency Configuration | Define notification frequency according to user preferences. |
| FCT-789 | Notification Channel Configuration | Select supported and authorized notification channels. |
| FCT-790 | Notification Grouping | Consolidate related notifications to reduce unnecessary interruptions. |
| FCT-791 | Quiet Period Configuration | Define periods during which noncritical notifications may be deferred. |
| FCT-792 | Notification Preference Management | Configure notification behavior according to event type and severity. |
| FCT-793 | Notification History | Provide access to relevant previously generated notifications. |

#### 4.9.10. Resource and Budget Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-794 | Maintenance Resource Limit Configuration | Define resource limits applicable to maintenance processing. |
| FCT-795 | Processor Usage Control | Control processor usage according to configured limits. |
| FCT-796 | Memory Usage Control | Control memory consumption according to available resources and configured limits. |
| FCT-797 | Hardware Accelerator Usage Control | Control optional GPU or other hardware accelerator usage. |
| FCT-798 | External Service Budget Configuration | Define budgets applicable to authorized external services. |
| FCT-799 | External Service Consumption Monitoring | Monitor measurable external service usage and costs. |
| FCT-800 | Concurrent Processing Limitation | Limit the number of simultaneous maintenance operations. |
| FCT-801 | Resource Availability Verification | Verify that required resources are available before processing. |
| FCT-802 | Resource-Based Processing Deferral | Defer nonurgent processing when required resources are unavailable. |
| FCT-803 | Resource-Based Processing Suspension | Suspend affected processing when applicable resource limits are reached. |
| FCT-804 | Budget Limit Enforcement | Prevent authorized external service budgets from being exceeded. |

#### 4.9.11. Recovery After Unavailability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-805 | Maintenance Unavailability Detection | Identify periods during which maintenance could not be performed. |
| FCT-806 | Last Valid Synchronization Identification | Identify the reference state available for maintenance recovery. |
| FCT-807 | Missed Change Identification | Identify changes occurring during maintenance unavailability. |
| FCT-808 | Pending Processing Preservation | Preserve identifiable pending maintenance work. |
| FCT-809 | Maintenance Backlog Identification | Identify accumulated messages and other elements requiring processing. |
| FCT-810 | Recovery Scope Definition | Determine the scope of required catch-up processing. |
| FCT-811 | Progressive Catch-Up Planning | Organize accumulated processing into manageable groups. |
| FCT-812 | Catch-Up Execution | Initiate admissible catch-up processing. |
| FCT-813 | Recovery Authorization Verification | Verify that required authorizations remain valid. |
| FCT-814 | Authorized Alternative Processing | Use compatible and authorized alternatives when optional mechanisms are unavailable. |
| FCT-815 | Recovery Synchronization | Perform appropriate synchronization when previous change references are unavailable. |
| FCT-816 | Recovery Result Verification | Verify catch-up results and identify remaining processing limitations. |

#### 4.9.12. Autonomous Behavior Control

| ID | Feature | Description |
| --- | --- | --- |
| FCT-817 | Autonomous Operation Limit Configuration | Define quantitative limits for autonomous operations. |
| FCT-818 | Cumulative Operation Monitoring | Monitor cumulative effects across related maintenance operations. |
| FCT-819 | Excessive Archiving Prevention | Block or suspend archiving exceeding applicable limits. |
| FCT-820 | Excessive Move-to-Trash Prevention | Enforce strict limits on authorized move-to-trash operations. |
| FCT-821 | Reclassification Cycle Detection | Identify repeated classification changes forming potentially uncontrolled cycles. |
| FCT-822 | Structural Modification Limitation | Control cumulative category creations and other structural modifications. |
| FCT-823 | Repeated Error Detection | Identify autonomous processing repeatedly producing problematic results. |
| FCT-824 | Contradictory Operation Detection | Identify incompatible autonomous processing decisions. |
| FCT-825 | Functional Circuit Breaker Activation | Suspend affected processing when applicable protection thresholds are reached. |
| FCT-826 | Suspension Cause Identification | Identify the conditions responsible for preventive suspension. |
| FCT-827 | Suspended Processing Inspection | Enable inspection of affected operations and relevant supporting information. |
| FCT-828 | Controlled Maintenance Resumption | Resume suspended processing only when applicable recovery conditions are satisfied. |
| FCT-829 | Global Autonomous Maintenance Stop | Prevent initiation of new autonomous maintenance operations across the applicable scope. |
| FCT-830 | Cumulative Limit Circumvention Prevention | Prevent artificial processing partitioning from bypassing applicable limits. |

#### 4.9.13. Periodic Maintenance Reporting

| ID | Feature | Description |
| --- | --- | --- |
| FCT-831 | Maintenance Report Generation | Generate reports describing maintenance activity and results. |
| FCT-832 | Report Frequency Configuration | Define the frequency of periodic maintenance reports. |
| FCT-833 | Report Content Configuration | Select information included in maintenance reports. |
| FCT-834 | Account-Specific Maintenance Reporting | Generate reports for specified accounts. |
| FCT-835 | Maintenance Activity Summary | Summarize maintenance operations performed during a defined period. |
| FCT-836 | Maintenance Classification Summary | Present classification results, coverage and unresolved cases. |
| FCT-837 | Maintenance Anomaly Summary | Present detected errors, conflicts and significant anomalies. |
| FCT-838 | Maintenance Resource Summary | Present relevant resource consumption and external service costs. |
| FCT-839 | Maintenance Recommendation Summary | Present recommendations resulting from maintenance observations. |
| FCT-840 | Maintenance Report History | Provide access to previously generated maintenance reports. |
| FCT-841 | Maintenance Report Comparison | Compare maintenance results across compatible reporting periods. |
| FCT-842 | Maintenance Report Export | Export authorized maintenance reports using compatible representations. |

#### 4.9.14. Fundamental Functional Orientations

The following eleven orientations govern continuous
maintenance capabilities.

| ID | Orientation |
| --- | --- |
| MNT-O01 | Multiple complementary maintenance triggering modes. |
| MNT-O02 | Preference for differential maintenance. |
| MNT-O03 | Multiple independently configurable maintenance types. |
| MNT-O04 | Customizable policies according to account, processing type and autonomy level. |
| MNT-O05 | Contextual updating of pending actions. |
| MNT-O06 | Detection of progressive organizational degradation. |
| MNT-O07 | Prioritized and controlled notifications. |
| MNT-O08 | Resource consumption and cost control. |
| MNT-O09 | Catch-up processing following periods of unavailability. |
| MNT-O10 | Prevention of undesirable autonomous behavior and provision of suspension mechanisms. |
| MNT-O11 | Customizable periodic maintenance reports. |

#### 4.9.15. Maintenance Triggering Modes

MAYOMABO distinguishes four complementary
maintenance triggering modes.

| ID | Mode | Description |
| --- | --- | --- |
| MNT-M01 | On Demand | Maintenance is manually initiated by the user. |
| MNT-M02 | Scheduled | Maintenance is initiated according to defined schedules or frequencies. |
| MNT-M03 | Event-Based | Maintenance is initiated following an identifiable event. |
| MNT-M04 | Continuous | MAYOMABO monitors mailbox changes and initiates maintenance when necessary. |

These modes may coexist.

They must be independently configurable according
to account and processing type.

##### Triggering and Autonomy

Maintenance triggering modes must remain independent
of the four autonomy levels.

| Dimension | Associated Question |
| --- | --- |
| Triggering Mode | When should maintenance begin? |
| Autonomy Level | Who determines and validates the intended processing? |
| Authorization | Which operations may effectively be performed? |

For example, scheduled maintenance may operate
under N2 autonomy.

In this situation, MAYOMABO may automatically
analyze messages and produce proposals according
to a schedule, while their application remains
subject to user validation and applicable
execution authorizations.

Automatic triggering must not independently
authorize remote mailbox modifications.

##### Deployment Boundaries

Continuous maintenance does not necessarily imply
uninterrupted application availability.

Maintenance availability depends on:

- Application execution.
- Deployment mode.
- System availability.
- Network connectivity.
- Provider capabilities.
- Applicable authorizations.

MAYOMABO must not claim to perform maintenance
while its required execution environment is
unavailable.

#### 4.9.16. Differential Maintenance

MAYOMABO must favor processing new or modified
elements rather than repeatedly analyzing the
entire mailbox.

##### Illustrative Differential Maintenance

Consider a fictional mailbox containing 25,000
messages.

| Indicator | Count |
| --- | ---: |
| Total Messages | 25,000 |
| Unchanged Messages | 24,950 |
| New or Modified Messages | 50 |
| Messages Requiring Examination | 50 |

In this example, differential maintenance reduces
the examination scope by 99.8% compared with
complete mailbox examination.

This value represents a reduction in processing
scope.

It does not establish an equivalent reduction in
execution duration, resource consumption or cost.

##### Expanded Reassessment

Broader reassessment may become necessary following:

- Classification architecture modifications.
- Rule modifications.
- Changes to classification methods.
- Synchronization inconsistencies.
- Loss of valid synchronization references.
- Relevant changes to previously processed information.

The reassessment scope should remain limited to
affected elements whenever they can be reliably
identified.

Differential maintenance must not silently exclude
elements requiring processing.

#### 4.9.17. Maintenance Types

Maintenance must not be restricted to classification
of new messages.

MAYOMABO distinguishes eight maintenance types.

| ID | Type | Objective |
| --- | --- | --- |
| MNT-T01 | Classification | Classify new communications. |
| MNT-T02 | Organization | Maintain organizational consistency. |
| MNT-T03 | Clutter Reduction | Limit accumulation of secondary communications. |
| MNT-T04 | Follow-Up | Update pending actions and ongoing situations. |
| MNT-T05 | Rules | Monitor the relevance of existing rules. |
| MNT-T06 | Quality | Detect errors and inconsistencies. |
| MNT-T07 | Optimization | Identify potential improvements. |
| MNT-T08 | Synchronization | Maintain consistency between local and remote mailbox information. |

Each maintenance type must be independently
configurable, activatable and deactivatable.

Multiple maintenance types may participate in
the same maintenance operation.

Shared capabilities must be reused without
unnecessarily duplicating functional definitions.

#### 4.9.18. Maintenance Policy Configuration

Maintenance policies must enable users to control
the daily behavior of MAYOMABO.

A maintenance policy may define:

- Applicable accounts.
- Maintenance types.
- Processing scopes.
- Triggering modes.
- Execution schedules.
- Applicable rules.
- Autonomy levels.
- Authorized operations.
- Exclusions and restrictions.
- Quantitative limits.
- Resource limits.
- Notification preferences.
- Suspension and recovery conditions.

Maintenance policies must remain subject to the
authorization mechanisms defined within DOM-10.

##### Illustrative Maintenance Policy

| Processing Type | Trigger | Autonomy |
| --- | --- | --- |
| New Message Classification | Event-Based | N4 |
| Newsletter Archiving | Daily | N3 |
| Pending Action Follow-Up | Daily | N3 |
| Inconsistency Detection | Weekly | N4 |
| Rule Optimization | Monthly | N2 |
| Category Reorganization | Manual | N2 |
| Move to Trash | Disabled | N2 |

This configuration is fictional.

It does not constitute a default maintenance policy
or an actual execution authorization.

An autonomy level associated with disabled
processing does not authorize that processing.

##### Policy Activation Boundaries

Activating a maintenance policy must not:

- Grant additional provider permissions.
- Grant additional internal authorizations.
- Bypass mandatory simulation requirements.
- Activate unvalidated rule versions.
- Override applicable protection restrictions.
- Authorize prohibited operations.

New accounts must not receive automatic write
authorizations solely because an existing
maintenance policy is available.

#### 4.9.19. Contextual Follow-Up Management

Operational classifications may describe temporary
situations rather than permanent message
characteristics.

MAYOMABO must be capable of identifying relevant
changes affecting pending actions.

##### Illustrative Follow-Up Lifecycle

| Stage | Observed Event | Potential Classification |
| --- | --- | --- |
| 1 | An organization requests a supporting document. | To Process |
| 2 | The user sends the requested document. | Awaiting Response, if a response is expected. |
| 3 | The organization confirms that the application is complete. | Proposed Follow-Up Closure |

This example illustrates contextual evolution.

The category names are illustrative and must not
be imposed on user-defined architectures.

##### Follow-Up Decision Boundaries

A pending action must not automatically be
considered completed solely because:

- The user has sent a response.
- A specified period has elapsed.
- A deadline has passed.
- A message has been read.
- A conversation has been archived.

Follow-up conclusions must be supported by
sufficient relevant and authorized information.

When the current situation cannot be reliably
determined, MAYOMABO must preserve uncertainty
or request human intervention when required.

Follow-up processing must not independently
authorize sending messages or performing
external actions on behalf of the user.

#### 4.9.20. Organizational Degradation Detection

An initially appropriate mailbox organization may
progressively become less suitable.

MAYOMABO must monitor indicators that may reveal
such degradation.

| Indicator | Potential Interpretation |
| --- | --- |
| Unclassified Messages | Increasing number of unrecognized communications. |
| Overloaded Categories | Organization becoming excessively general. |
| Unused Categories | Potentially obsolete organizational elements. |
| User Corrections | Potentially inappropriate rules or classifications. |
| Rule Conflicts | Increasing organizational or processing inconsistencies. |
| Uncertain Classifications | Potentially insufficient analysis mechanisms. |
| Inbox Accumulation | Potentially ineffective maintenance policies. |

These indicators must not independently establish
the existence or cause of organizational degradation.

For example, an increase in unclassified messages
may result from:

- Changes in communication patterns.
- New correspondents.
- New user activities.
- Modified organizational preferences.
- Insufficient classification rules.
- Unavailable analysis mechanisms.
- Incomplete synchronization.

##### Longitudinal Monitoring

MAYOMABO must support comparison of relevant
organizational indicators over time.

Comparisons must account for differences in:

- Mailbox populations.
- Processing scopes.
- Available information.
- Architecture versions.
- Rule versions.
- Analysis methods.
- Measurement periods.

A detected degradation may justify reassessment
or improvement recommendations.

It must not automatically authorize organizational
modifications.

#### 4.9.21. Notification Policy

MAYOMABO must not become an additional source
of information overload.

Four notification levels are distinguished.

| Level | Purpose | Examples |
| --- | --- | --- |
| Informational | Communicate routine activity. | Maintenance completed, report available. |
| Intervention Required | Request a user decision. | Uncertain classification, authorization required. |
| Warning | Communicate significant anomalies or approaching limits. | Problematic rule, budget nearly reached. |
| Critical | Communicate situations requiring particular attention. | Data integrity risk, significant anomaly, processing suspension. |

##### Notification Configuration

Users must be capable of configuring:

- Notification frequency.
- Supported notification channels.
- Notification grouping.
- Notification preferences.
- Quiet periods.

Critical alerts must be governed by a specific
notification policy.

Notification preferences must not disable
mandatory protection mechanisms.

For example, suppressing a warning notification
must not prevent the application from suspending
an operation that violates an applicable
protection requirement.

##### Notification Confidentiality

Notifications must respect applicable information
disclosure and transmission restrictions.

External notification channels must not receive
mailbox information without the required
authorization.

The application must distinguish notification
delivery from successful user intervention.

#### 4.9.22. Resource Consumption and Cost Control

Continuous maintenance must not unnecessarily
monopolize user computing resources.

Users must be capable of defining appropriate
resource and cost limits.

| Resource or Constraint | Configurable Behavior |
| --- | --- |
| Execution Periods | Define when maintenance may operate. |
| Processor Usage | Limit processor consumption. |
| Memory Usage | Limit memory consumption. |
| Hardware Acceleration | Control optional GPU usage. |
| External Services | Define applicable usage and cost budgets. |
| Concurrent Operations | Limit simultaneous processing. |
| Resource Availability | Define conditions requiring processing suspension. |
| Processing Priority | Prioritize maintenance operations according to their importance. |

Nonurgent maintenance may be deferred when
required resources are unavailable.

This capability is particularly relevant when
optional local artificial intelligence engines
require significant computing resources.

##### Budget and Resource Boundaries

Resource or budget availability must not
independently authorize processing.

Reaching an applicable resource or cost limit
must result in appropriate suspension, deferral
or authorized fallback behavior.

Fallback mechanisms must not introduce
unauthorized external transmission.

Detailed resource consumption requirements are
defined in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

#### 4.9.23. Recovery After Unavailability

MAYOMABO must be capable of recovering maintenance
activity following periods of unavailability.

| Situation | Expected Behavior |
| --- | --- |
| Computer Unavailable for Several Days | Identify changes since the last valid synchronization. |
| Internet Connectivity Unavailable | Defer affected remote processing. |
| Authorization Expired | Suspend affected operations. |
| AI Engine Unavailable | Use only compatible and authorized alternatives. |
| Change History Unavailable | Perform appropriate synchronization. |
| Significant Message Accumulation | Organize progressive catch-up processing. |

A period of inactivity must not silently result
in the omission of messages requiring processing.

##### Recovery Requirements

Maintenance recovery must account for:

- Last valid synchronization references.
- Available remote change information.
- Pending maintenance operations.
- Previously verified processing.
- Current authorizations.
- Applicable rules and architecture versions.
- Resource availability.
- Cumulative operation limits.

Catch-up processing must not blindly repeat
previously completed operations.

When complete recovery cannot be established,
MAYOMABO must explicitly identify the remaining
uncertainties and limitations.

##### Deployment Dependency

Maintenance operation while the user's computer
is switched off depends on the selected
deployment mode.

The functional requirements do not imply
mandatory remote hosting or continuous
background infrastructure.

#### 4.9.24. Prevention of Undesirable Autonomous Behavior

Increasing autonomy requires appropriate control
of cumulative processing effects.

MAYOMABO must prevent autonomous behavior from
producing uncontrolled mailbox modifications.

| Risk | Applicable Protection |
| --- | --- |
| Excessive Archiving | Configurable quantitative limits. |
| Excessive Move-to-Trash Operations | Strict limits and preventive suspension. |
| Repetitive Reclassification | Classification cycle detection. |
| Excessive Category Creation | Structural modification controls. |
| Repeated Errors | Anomaly monitoring and suspension of affected rules. |
| Excessive Resource Consumption | Resource limits and budgets. |
| Contradictory Modifications | Conflict detection and safe abstention. |

N4 autonomy must never be interpreted as
unlimited operational freedom.

##### Cumulative Operation Limits

Applicable limits must account for cumulative
processing rather than isolated operations.

Depending on the configured policy, limits may
apply to:

- A specified account.
- An operation type.
- A maintenance policy.
- A processing period.
- A rule or rule set.
- A defined message population.
- Multiple related processing operations.

Artificial partitioning must not enable
circumvention of applicable limits.

##### Functional Circuit Breaker

MAYOMABO must provide mechanisms capable of
preventively suspending processing when
applicable protection thresholds are reached.

Consider the following fictional automatic
archiving configuration.

| Indicator | Value |
| --- | ---: |
| Authorized Daily Limit | 180 |
| Requested Archiving Operations | 205 |
| Operations Within the Quantitative Limit | 180 |
| Operations Exceeding the Limit | 25 |

The 25 operations exceeding the limit must
remain blocked or suspended.

The remaining 180 operations are not necessarily
authorized or admissible.

They must independently satisfy all other
applicable execution requirements.

The quantitative limit constitutes an additional
restriction rather than an execution authorization.

##### Circuit Breaker Recovery

Preventive suspension must identify:

- The affected processing scope.
- The triggering condition.
- Relevant operation counts.
- Applicable restrictions.
- Available recovery conditions.

Processing must not automatically resume solely
because a new maintenance trigger occurs.

Resumption must comply with the applicable
suspension policy, recovery conditions and
current authorizations.

#### 4.9.25. Periodic Maintenance Reports

Users must be capable of understanding MAYOMABO
activity without continuously monitoring the
application.

Periodic maintenance reports may include:

- Newly detected messages.
- Modified messages.
- Classification results.
- Archiving operations.
- Move-to-trash operations.
- Pending verification.
- Unresolved classifications.
- Technical anomalies.
- Rule and architecture recommendations.
- Resource consumption.
- External service costs.
- Suspended or blocked processing.

##### Illustrative Weekly Report

| Indicator | Value |
| --- | ---: |
| New Messages | 247 |
| Classified Messages | 231 |
| Archived Messages | 148 |
| Messages Requiring Verification | 16 |
| Messages Moved to Trash | 0 |
| Technical Anomalies | 0 |

Classification coverage:

    Coverage = 231 / 247
    Coverage = approximately 93.5%

Illustrative recommendations:

- Two new classification rules could be created.
- One existing rule should be reassessed.

These values are fictional.

They do not represent measured MAYOMABO
performance or actual mailbox modifications.

##### Reporting Boundaries

Classification coverage must remain distinct
from classification accuracy.

The absence of reported technical anomalies
does not independently establish that every
classification is semantically correct.

Report indicators must distinguish:

- Intended operations.
- Performed operations.
- Verified results.
- Pending operations.
- Blocked operations.
- Failed operations.
- Uncertain results.

Report frequency and content must remain
customizable.

Statistical aggregation and report generation
capabilities must reuse the mechanisms defined
within DOM-12.

#### 4.9.26. Maintenance Control Boundaries

Continuous maintenance must reuse the applicable
capabilities of other functional domains.

It must not constitute an independent execution
mechanism capable of bypassing their protections.

| Responsibility | Primary Domain |
| --- | --- |
| Mailbox Information Collection | DOM-02 |
| Organizational Diagnosis | DOM-03 |
| Architecture Definition | DOM-04 |
| Rule Definition and Validation | DOM-05 |
| Classification Production | DOM-06 |
| Simulation and Planning | DOM-07 |
| Remote Operation Execution | DOM-08 |
| Maintenance Orchestration | DOM-09 |
| Authorization and Supervision | DOM-10 |
| Traceability and Restoration | DOM-11 |
| Statistical Reporting | DOM-12 |

Maintenance orchestration must not independently
grant authorizations, validate incompatible
operations or modify fundamental protections.

Applicable simulation requirements remain
mandatory during automated maintenance.

A valid preauthorization policy may enable
automated simulation and validation.

It must not eliminate mandatory control stages.

#### 4.9.27. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of DOM-09.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-701 to FCT-713 | BSN-019, BSN-020, BSN-021, BSN-030, BSN-036, BSN-039, BSN-040, BSN-052 |
| FCT-714 to FCT-725 | BSN-016, BSN-017, BSN-020, BSN-021, BSN-039, BSN-040 |
| FCT-726 to FCT-737 | BSN-016, BSN-017, BSN-020, BSN-026, BSN-034 |
| FCT-738 to FCT-747 | BSN-007, BSN-008, BSN-010, BSN-016, BSN-018, BSN-020 |
| FCT-748 to FCT-759 | BSN-003, BSN-005, BSN-006, BSN-010, BSN-011, BSN-020, BSN-046, BSN-047 |
| FCT-760 to FCT-769 | BSN-004, BSN-014, BSN-015, BSN-016, BSN-018 |
| FCT-770 to FCT-781 | BSN-010, BSN-019, BSN-020, BSN-034, BSN-035, BSN-047, BSN-050 |
| FCT-782 to FCT-793 | BSN-004, BSN-015, BSN-021, BSN-027, BSN-034, BSN-038, BSN-042 |
| FCT-794 to FCT-804 | BSN-016, BSN-021, BSN-030, BSN-039 |
| FCT-805 to FCT-816 | BSN-020, BSN-021, BSN-026, BSN-031, BSN-034, BSN-042 |
| FCT-817 to FCT-830 | BSN-020, BSN-026, BSN-029, BSN-030, BSN-031, BSN-034, BSN-040 |
| FCT-831 to FCT-842 | BSN-027, BSN-033, BSN-034, BSN-044, BSN-045, BSN-047, BSN-049, BSN-050, BSN-054 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.9.28. Relationships with Other Functional Domains

Continuous maintenance interacts with all other
functional domains.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, connection status, provider capabilities and applicable authorizations. |
| DOM-02 | Provides inventory and differential synchronization capabilities. |
| DOM-03 | Provides organizational diagnoses and degradation analysis. |
| DOM-04 | Defines the reference classification architecture and organizational constraints. |
| DOM-05 | Provides validated rules and rule quality evaluation mechanisms. |
| DOM-06 | Provides classification, semantic analysis and correction mechanisms. |
| DOM-07 | Provides applicable simulation and planning capabilities. |
| DOM-08 | Executes authorized remote modifications and verifies their results. |
| DOM-10 | Controls authorizations, autonomy, validation and supervision. |
| DOM-11 | Preserves maintenance history, operation references and restoration information. |
| DOM-12 | Provides maintenance statistics, quality indicators and periodic reports. |
| DOM-13 | Supports exploration of maintenance results and associated information. |
| DOM-14 | Provides configuration and customization mechanisms. |
| DOM-15 | Establishes applicable security and confidentiality protections. |
| DOM-16 | Supports authorized portability of maintenance policies and related artifacts. |

These relationships must not result in unnecessary
duplication of feature definitions.

#### 4.9.29. Scope and Implementation Boundaries

The features identified within DOM-09 describe the
overall target scope of continuous maintenance.

They do not necessarily belong to the MVP.

The initial MVP must support on-demand maintenance
using compatible differential processing capabilities.

Scheduled, event-based and continuous autonomous
maintenance remain subject to subsequent roadmap
stages.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Default maintenance frequencies.
- Scheduling mechanisms.
- Event detection mechanisms.
- Background execution conditions.
- Differential synchronization mechanisms.
- Maintenance backlog representation.
- Follow-up evaluation mechanisms.
- Organizational degradation indicators.
- Degradation detection thresholds.
- Notification delivery mechanisms.
- Critical alert policies.
- Resource allocation mechanisms.
- External service budget enforcement.
- Cumulative operation limits.
- Functional circuit breaker thresholds.
- Suspension and recovery mechanisms.
- Periodic report generation mechanisms.

The applicable requirements and constraints are
defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific scheduling engine, background
service, event processing technology, notification
framework, artificial intelligence engine or
deployment architecture.

#### 4.9.30. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Maintenance Policy Configuration | FCT-701 to FCT-713 | 13 |
| Scheduling and Processing Triggers | FCT-714 to FCT-725 | 12 |
| Monitoring and Differential Synchronization | FCT-726 to FCT-737 | 12 |
| Classification of New Communications | FCT-738 to FCT-747 | 10 |
| Organizational Maintenance | FCT-748 to FCT-759 | 12 |
| Pending Action and Follow-Up Maintenance | FCT-760 to FCT-769 | 10 |
| Rule and Quality Monitoring | FCT-770 to FCT-781 | 12 |
| Notification Management | FCT-782 to FCT-793 | 12 |
| Resource and Budget Management | FCT-794 to FCT-804 | 11 |
| Recovery After Unavailability | FCT-805 to FCT-816 | 12 |
| Autonomous Behavior Control | FCT-817 to FCT-830 | 14 |
| Periodic Maintenance Reporting | FCT-831 to FCT-842 | 12 |
| **Total** | **FCT-701 to FCT-842** | **142** |

### 4.10. DOM-10 - Supervision and Authorizations

#### 4.10.1. Purpose

Supervision and authorizations constitute a transversal
functional domain responsible for preserving user control
over MAYOMABO.

This domain must enable users to determine:

- What MAYOMABO is permitted to do.
- Under which circumstances it may operate.
- Which operations require human intervention.
- Which operations are currently being performed.
- How existing authorizations may be modified or revoked.
- How ongoing processing may be suspended or stopped.

User control must remain effective independently of
the configured autonomy level.

#### 4.10.2. Authorization Level Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-843 | Fundamental Restriction Identification | Identify fundamental restrictions applicable to intended operations. |
| FCT-844 | Provider Permission Identification | Identify permissions effectively granted by the mailbox provider. |
| FCT-845 | Internal Authorization Identification | Identify permissions explicitly granted within MAYOMABO. |
| FCT-846 | Contextual Restriction Identification | Identify restrictions applicable to accounts, categories, rules and processing contexts. |
| FCT-847 | Execution Authorization Identification | Identify individual authorizations or applicable preauthorization policies. |
| FCT-848 | Cumulative Authorization Evaluation | Evaluate all applicable authorization levels before permitting an operation. |
| FCT-849 | Effective Permission Determination | Determine whether an intended operation is effectively authorized. |
| FCT-850 | Authorization Conflict Detection | Identify contradictory or incompatible authorization conditions. |
| FCT-851 | Restrictive Authorization Enforcement | Enforce applicable prohibitions and restrictions when permissions conflict. |
| FCT-852 | Missing Authorization Detection | Identify authorizations required but not currently available. |
| FCT-853 | Indeterminate Authorization Management | Prevent operations when mandatory authorization conditions cannot be established. |
| FCT-854 | Authorization Decision Explanation | Explain why an intended operation is authorized, prohibited or requires intervention. |

#### 4.10.3. Granular Permission Configuration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-855 | Account-Based Authorization | Define permissions independently for each mailbox account. |
| FCT-856 | Operation-Based Authorization | Define permissions according to operation type. |
| FCT-857 | Category-Based Authorization | Define restrictions applicable to specified categories. |
| FCT-858 | Data-Based Authorization | Define which information categories may be accessed or processed. |
| FCT-859 | Destination-Based Authorization | Define authorized destinations for information transmission. |
| FCT-860 | Rule-Based Authorization | Restrict processing to specified validated rules and applicable versions. |
| FCT-861 | Quantity-Based Authorization | Define quantitative limits applicable to authorized operations. |
| FCT-862 | Time-Based Authorization | Restrict permissions to specified periods. |
| FCT-863 | Risk-Based Authorization | Define additional authorization requirements according to operational risk. |
| FCT-864 | Autonomy-Based Restriction | Restrict permitted autonomy levels according to processing context. |
| FCT-865 | Purpose-Based Authorization | Restrict information access and processing to specified purposes. |
| FCT-866 | Processing-Based Authorization | Independently authorize access, analysis, retention, transmission, export and other processing activities. |
| FCT-867 | Combined Authorization Configuration | Combine multiple authorization dimensions within a single policy. |
| FCT-868 | Explicit Prohibition Configuration | Define operations and processing activities that must remain prohibited. |
| FCT-869 | Granular Permission Verification | Verify the consistency and applicability of configured granular permissions. |

#### 4.10.4. Autonomy Level Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-870 | Manual Autonomy Configuration | Configure processing under N1 autonomy. |
| FCT-871 | Assisted Autonomy Configuration | Configure processing under N2 autonomy. |
| FCT-872 | Semi-Autonomous Configuration | Configure processing under N3 autonomy. |
| FCT-873 | Autonomous Configuration | Configure processing under N4 autonomy. |
| FCT-874 | Account-Specific Autonomy Configuration | Define autonomy independently for each account. |
| FCT-875 | Operation-Specific Autonomy Configuration | Define autonomy independently for each operation type. |
| FCT-876 | Contextual Autonomy Configuration | Define autonomy according to categories, rules and processing contexts. |
| FCT-877 | Effective Autonomy Determination | Determine the autonomy level applicable to an intended operation. |
| FCT-878 | Human Intervention Requirement Identification | Identify circumstances requiring human validation or authorization. |
| FCT-879 | Autonomy Modification | Enable the user to modify configured autonomy levels. |
| FCT-880 | Autonomy Modification Impact Presentation | Present the consequences of intended autonomy changes. |
| FCT-881 | Default Automatic Write Restriction | Prevent automatic remote write authorizations from being granted by default to new accounts. |

#### 4.10.5. Authorization Lifecycle Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-882 | Authorization Creation | Define a new authorization within an explicitly identified scope. |
| FCT-883 | Individual Authorization | Authorize a specified individual operation. |
| FCT-884 | Collective Authorization | Authorize an identified group of operations. |
| FCT-885 | Plan-Based Authorization | Authorize an identified execution plan and its version. |
| FCT-886 | Temporary Authorization | Define an authorization valid during a specified period. |
| FCT-887 | Conditional Authorization | Define an authorization valid while specified conditions remain satisfied. |
| FCT-888 | Persistent Authorization | Define an authorization remaining valid until expiration, revocation or invalidation. |
| FCT-889 | Authorization Type Combination | Combine compatible authorization characteristics. |
| FCT-890 | Authorization Scope Definition | Precisely identify the operations and information covered by an authorization. |
| FCT-891 | Authorization Condition Definition | Define restrictions and conditions associated with an authorization. |
| FCT-892 | Authorization Validity Period Configuration | Define applicable temporal validity conditions. |
| FCT-893 | Authorization Activation | Activate an explicitly granted authorization after applicable verification. |
| FCT-894 | Authorization Modification | Modify an existing authorization through an explicit user decision. |
| FCT-895 | Authorization Renewal | Renew an authorization following applicable verification and user consent. |
| FCT-896 | Authorization Status Consultation | Consult the current status and effective scope of an authorization. |

#### 4.10.6. Validation Request Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-897 | Validation Request Creation | Create a request when an intended decision requires human intervention. |
| FCT-898 | Validation Request Centralization | Centralize pending validation requests within a dedicated functional space. |
| FCT-899 | Validation Request Qualification | Qualify requests according to operation type, urgency and risk. |
| FCT-900 | Proposal Inspection | Enable detailed inspection of intended operations. |
| FCT-901 | Proposal Consequence Presentation | Present foreseeable modifications and affected elements. |
| FCT-902 | Proposal Justification Presentation | Present the reasons supporting an intended decision. |
| FCT-903 | Proposal Risk Presentation | Present applicable risks, uncertainties and limitations. |
| FCT-904 | Restoration Possibility Presentation | Present relevant restoration possibilities and limitations. |
| FCT-905 | Proposal Validation | Enable the user to validate a proposed decision. |
| FCT-906 | Execution Authorization Granting | Enable the user to explicitly authorize admissible proposed operations. |
| FCT-907 | Proposal Refusal | Enable the user to reject a proposed decision or operation. |
| FCT-908 | Proposal Deferral | Enable the user to postpone a decision. |
| FCT-909 | Proposal Modification | Enable the user to modify a proposal subject to applicable reassessment requirements. |
| FCT-910 | Partial Proposal Authorization | Authorize only an explicitly identified portion of a proposal. |
| FCT-911 | Collective Proposal Processing | Process multiple selected validation requests while preserving applicable individual restrictions. |
| FCT-912 | Outdated Proposal Detection | Identify proposals whose supporting information or execution conditions have changed. |
| FCT-913 | Validation Request Status Tracking | Distinguish pending, validated, authorized, refused, deferred and invalidated requests as applicable. |

#### 4.10.7. Permission Consultation and Configuration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-914 | Centralized Permission Matrix | Present configured permissions within a centralized representation. |
| FCT-915 | Provider Permission Consultation | Display permissions granted by each mailbox provider. |
| FCT-916 | Internal Permission Consultation | Display permissions granted within MAYOMABO. |
| FCT-917 | Effective Permission Consultation | Display permissions remaining applicable after cumulative restrictions are evaluated. |
| FCT-918 | Permission Origin Identification | Identify the source of each applicable permission or restriction. |
| FCT-919 | Permission Scope Exploration | Enable inspection of authorization scopes and associated conditions. |
| FCT-920 | Permission Filtering | Filter permissions according to account, operation, status or other relevant dimensions. |
| FCT-921 | Permission Matrix Configuration | Enable modification of user-configurable permissions through the centralized representation. |
| FCT-922 | Permission Change Comparison | Compare existing and proposed permission configurations. |
| FCT-923 | Permission Extension Presentation | Explicitly present intended extensions of access or operational privileges. |
| FCT-924 | Effective Restriction Presentation | Explain restrictions preventing otherwise available operations. |
| FCT-925 | Permission Configuration Verification | Verify the consistency of the resulting permission configuration. |

#### 4.10.8. Centralized Supervision

| ID | Feature | Description |
| --- | --- | --- |
| FCT-926 | Global Supervision Center | Provide a centralized view of MAYOMABO activity and operational status. |
| FCT-927 | Connected Account Monitoring | Present the status of registered and connected mailbox accounts. |
| FCT-928 | Active Processing Monitoring | Identify currently active processing operations. |
| FCT-929 | Pending Processing Monitoring | Identify operations awaiting execution or required conditions. |
| FCT-930 | Pending Decision Monitoring | Identify decisions awaiting human intervention. |
| FCT-931 | Suspended Processing Monitoring | Identify suspended operations and their causes. |
| FCT-932 | Active Rule Monitoring | Present relevant information concerning active rules. |
| FCT-933 | Anomaly Monitoring | Centralize detected errors, warnings and significant anomalies. |
| FCT-934 | Critical Alert Monitoring | Identify situations requiring particular attention. |
| FCT-935 | Processing Progress Consultation | Present progress information for active operations. |
| FCT-936 | Processing Scope Consultation | Identify accounts, messages and other elements concerned by active processing. |
| FCT-937 | Processing Authorization Consultation | Identify authorizations supporting ongoing operations. |
| FCT-938 | Operational Limit Monitoring | Present relevant quantitative, temporal, resource and budget limits. |
| FCT-939 | Detailed Processing Inspection | Enable access to detailed information concerning selected operations. |
| FCT-940 | Supervision Intervention Controls | Provide applicable controls for inspecting, suspending, resuming or stopping processing. |

#### 4.10.9. Suspension and Emergency Stop

| ID | Feature | Description |
| --- | --- | --- |
| FCT-941 | Individual Processing Suspension | Suspend a specified processing operation. |
| FCT-942 | Operation-Type Suspension | Suspend processing associated with a specified operation type. |
| FCT-943 | Account-Level Suspension | Suspend processing associated with a specified mailbox account. |
| FCT-944 | Global Remote Write Suspension | Prevent initiation of new remote write operations across all applicable accounts. |
| FCT-945 | Global Processing Stop | Prevent initiation of new processing operations across the application. |
| FCT-946 | Emergency Stop Accessibility | Provide readily accessible emergency intervention controls. |
| FCT-947 | Suspension Scope Identification | Identify operations affected by an active suspension. |
| FCT-948 | Suspension Cause Identification | Identify the origin and reason for a suspension. |
| FCT-949 | Pending Operation Blocking | Prevent pending operations from starting within the suspended scope. |
| FCT-950 | In-Flight Operation Identification | Identify operations already submitted or initiated when suspension occurs. |
| FCT-951 | In-Flight Operation Reconciliation | Coordinate authorized verification of operations already in progress. |
| FCT-952 | Suspension State Preservation | Preserve applicable suspension conditions across interruptions and application restarts. |
| FCT-953 | Resumption Condition Verification | Verify applicable prerequisites before suspended processing may resume. |
| FCT-954 | Controlled Processing Resumption | Enable authorized resumption without bypassing applicable restrictions. |

#### 4.10.10. Authorization Revocation and Reassessment

| ID | Feature | Description |
| --- | --- | --- |
| FCT-955 | Manual Authorization Revocation | Enable the user to revoke an existing authorization. |
| FCT-956 | Collective Authorization Revocation | Revoke multiple explicitly selected authorizations. |
| FCT-957 | Authorization Expiration Detection | Identify authorizations whose validity periods have elapsed. |
| FCT-958 | Authorization Condition Reassessment | Verify whether applicable authorization conditions remain satisfied. |
| FCT-959 | Plan Modification Reassessment | Reevaluate authorizations affected by significant execution plan changes. |
| FCT-960 | Rule Modification Reassessment | Reevaluate authorizations affected by rule modifications. |
| FCT-961 | Context Modification Reassessment | Reevaluate authorizations affected by relevant contextual changes. |
| FCT-962 | Provider Permission Revocation Detection | Identify provider permissions that are no longer available. |
| FCT-963 | Authorization Limit Monitoring | Identify authorizations whose applicable quantitative or other limits have been reached. |
| FCT-964 | Authorization Invalidation | Prevent further use of authorizations that are no longer applicable. |
| FCT-965 | Affected Operation Identification | Identify pending and active operations affected by authorization changes. |
| FCT-966 | Unauthorized Operation Blocking | Prevent initiation of operations that have become unauthorized. |
| FCT-967 | Authorization Restoration Prevention | Prevent reconnection or unrelated configuration changes from automatically restoring revoked internal authorizations. |
| FCT-968 | Authorization Change Notification | Inform the user of significant authorization changes and their consequences. |

#### 4.10.11. Privilege Escalation Prevention

| ID | Feature | Description |
| --- | --- | --- |
| FCT-969 | Autonomous Privilege Escalation Prevention | Prevent MAYOMABO from independently granting itself additional privileges. |
| FCT-970 | Autonomous Autonomy Escalation Prevention | Prevent MAYOMABO from independently increasing its autonomy level. |
| FCT-971 | AI Privilege Escalation Prevention | Prevent artificial intelligence engines from modifying their own authorizations. |
| FCT-972 | Imported Rule Privilege Escalation Prevention | Prevent imported rules from independently granting permissions or increasing autonomy. |
| FCT-973 | Learning-Based Privilege Escalation Prevention | Prevent learning and adaptation mechanisms from independently extending privileges. |
| FCT-974 | Configuration-Based Privilege Escalation Prevention | Prevent profiles, configuration imports and restoration mechanisms from implicitly granting additional privileges. |
| FCT-975 | Autonomy Improvement Recommendation | Recommend an autonomy change when available evidence supports its consideration. |
| FCT-976 | Privilege Extension Justification | Present the reasons, scope and consequences of a proposed privilege extension. |
| FCT-977 | Explicit Privilege Extension Approval | Require an explicit user decision before granting additional privileges. |
| FCT-978 | Unauthorized Escalation Attempt Reporting | Identify and report detected attempts to bypass authorization or autonomy restrictions. |

#### 4.10.12. Authorization and Decision History

| ID | Feature | Description |
| --- | --- | --- |
| FCT-979 | Authorization History Consultation | Provide access to significant authorization lifecycle events. |
| FCT-980 | Authorization Origin Recording | Preserve the identifiable origin and author of an authorization. |
| FCT-981 | Authorization Scope Recording | Preserve the scope and restrictions associated with an authorization. |
| FCT-982 | Authorization Grant Recording | Preserve the date and applicable conditions of authorization granting. |
| FCT-983 | Authorization Modification Recording | Preserve significant authorization modifications. |
| FCT-984 | Authorization Revocation Recording | Preserve authorization revocation events and their applicable scope. |
| FCT-985 | Authorization Expiration Recording | Preserve significant authorization expiration events. |
| FCT-986 | Authorization Usage Association | Associate operations with the authorizations used to permit them. |
| FCT-987 | Validation Decision History | Provide access to significant user validation decisions. |
| FCT-988 | Authorization History Filtering | Enable exploration of authorization events according to relevant criteria. |
| FCT-989 | Authorization History Export | Export authorized authorization history information using compatible representations. |

#### 4.10.13. Profiles and Configuration Assistance

| ID | Feature | Description |
| --- | --- | --- |
| FCT-990 | Authorization Profile Consultation | Present available optional authorization profiles. |
| FCT-991 | Observation Profile | Provide a starting configuration focused on analysis and recommendations without remote writes. |
| FCT-992 | Cautious Profile | Provide a starting configuration focused on human validation of modifications. |
| FCT-993 | Balanced Profile | Provide a starting configuration focused on routine preauthorized processing. |
| FCT-994 | Automated Profile | Provide a starting configuration focused on extended autonomy within explicitly defined boundaries. |
| FCT-995 | Custom Profile | Enable detailed configuration of individual permissions and autonomy levels. |
| FCT-996 | Profile Configuration Preview | Present the permissions and restrictions proposed by a selected profile. |
| FCT-997 | Profile Comparison | Compare the functional consequences of different profiles. |
| FCT-998 | Profile Customization | Enable modification of a proposed profile configuration. |
| FCT-999 | Profile Application | Apply explicitly accepted profile settings without bypassing authorization requirements. |
| FCT-1000 | Profile Change Impact Presentation | Present significant differences between current and proposed profile configurations. |
| FCT-1001 | Guided Authorization Configuration | Assist users in configuring permissions according to their requirements and experience. |
| FCT-1002 | Authorization Configuration Explanation | Explain permission concepts, consequences and restrictions in understandable terms. |
| FCT-1003 | Configuration Anomaly Identification | Identify potentially inconsistent or excessively permissive authorization configurations. |

#### 4.10.14. Fundamental Functional Orientations

The following twelve orientations govern supervision
and authorization capabilities.

| ID | Orientation |
| --- | --- |
| SUP-O01 | Cumulative and hierarchical authorization controls. |
| SUP-O02 | Granular and combinable authorizations. |
| SUP-O03 | Configurable autonomy without automatic write authorization by default. |
| SUP-O04 | Individual, temporary, conditional and persistent authorizations. |
| SUP-O05 | Centralized proposal validation center. |
| SUP-O06 | Centralized permission matrix. |
| SUP-O07 | Global supervision center. |
| SUP-O08 | Suspension and emergency stop mechanisms. |
| SUP-O09 | Authorization revocation, expiration and reassessment. |
| SUP-O10 | Prohibition of self-granted privileges and autonomy. |
| SUP-O11 | Authorization and decision history. |
| SUP-O12 | Optional profiles and configuration assistance. |

#### 4.10.15. Cumulative Authorization Controls

Authorization granted by a mailbox provider does not
independently authorize MAYOMABO to exploit every
capability associated with that authorization.

Five complementary authorization control levels
are distinguished.

| Level | Control | Purpose |
| --- | --- | --- |
| 1 | Fundamental Restrictions | Enforce operations prohibited or restricted by MAYOMABO fundamental rules. |
| 2 | Provider Permissions | Verify operations technically permitted by the mailbox provider. |
| 3 | General User Authorizations | Verify permissions explicitly granted within MAYOMABO. |
| 4 | Contextual Policies | Apply restrictions specific to accounts, categories, rules and processing contexts. |
| 5 | Execution Authorization | Verify individual authorization or applicable preauthorization for the intended operation. |

All applicable controls must be satisfied.

A permission associated with one control level
must not override a restriction associated with
another applicable control level.

These levels describe authorization controls.

They do not replace the complete operational
admissibility requirements defined in the
[Business Rules](06-business-rules.md) document.

An authorized operation may remain inadmissible
because other mandatory prerequisites have not
been satisfied.

##### Authorization and Technical Capability

The following concepts must remain distinct:

- Technical capability.
- Provider permission.
- Internal authorization.
- Contextual restriction.
- Execution authorization.
- Operational admissibility.

Technical capability must never be interpreted
as authorization.

##### Authorization Conflict Management

Applicable restrictions must be evaluated
cumulatively.

When a mandatory authorization condition cannot
be established, the intended operation must
remain blocked.

An authorization must not override a fundamental
prohibition.

#### 4.10.16. Granular Authorization Dimensions

MAYOMABO must enable users to define permissions
with different degrees of precision.

| Dimension | Illustrative Restriction |
| --- | --- |
| Account | Authorize processing only for a personal account. |
| Operation | Authorize classification but prohibit archiving. |
| Category | Authorize archiving only for promotional communications. |
| Data | Authorize subject analysis but prohibit message body analysis. |
| Destination | Prohibit transmission to remote artificial intelligence engines. |
| Rule | Authorize only specified validated rules. |
| Quantity | Limit archiving to 100 messages per day. |
| Time | Authorize processing during a specified period. |
| Risk | Require human intervention for high-risk operations. |
| Autonomy | Require N2 autonomy for administrative documents. |

These dimensions may be combined.

The examples do not constitute actual authorizations
or mandatory default values.

##### Combined Authorization Example

An illustrative authorization may permit:

- Classification of newsletters.
- On a specified personal account.
- Using an identified validated rule.
- Without accessing message bodies.
- Without transmitting information externally.
- Within a defined daily operation limit.
- Under N3 autonomy.

An operation outside any applicable restriction
must not be considered covered by this authorization.

##### Information Processing Authorization

Authorization to access information must remain
distinct from authorization to:

- Analyze that information.
- Retain that information.
- Transmit that information.
- Export that information.
- Erase locally retained information.

The applicable requirements are further defined
within DOM-15 and the fundamental business rules.

#### 4.10.17. Autonomy Level Management

The four previously established autonomy levels
remain applicable throughout MAYOMABO.

| ID | Level | Description |
| --- | --- | --- |
| N1 | Manual | The user determines and initiates each operation. |
| N2 | Assisted | MAYOMABO produces proposals that require user validation. |
| N3 | Semi-Autonomous | MAYOMABO performs preauthorized processing and requests user intervention when necessary. |
| N4 | Autonomous | MAYOMABO determines and performs processing within explicitly authorized policies. |

Prohibition constitutes an independent restriction.

It must not be interpreted as an additional
autonomy level.

##### Autonomy and Authorization

Autonomy determines how decisions are made
and processing is initiated.

Authorization determines whether the associated
operations are permitted.

Increasing autonomy must not independently
grant additional permissions.

Reducing autonomy must not independently revoke
unrelated information access permissions.

##### Default Account Protection

Newly connected accounts must not receive
automatic remote write authorizations by default.

The user must explicitly grant the required
permissions before autonomous remote modifications
may occur.

Existing account policies must not automatically
extend to newly connected accounts.

#### 4.10.18. Authorization Types

MAYOMABO distinguishes six authorization types.

| ID | Type | Validity |
| --- | --- | --- |
| AUT-T01 | Individual | A specified operation. |
| AUT-T02 | Collective | An identified group of operations. |
| AUT-T03 | Plan-Based | An identified execution plan and its version. |
| AUT-T04 | Temporary | A specified period. |
| AUT-T05 | Conditional | While specified conditions remain satisfied. |
| AUT-T06 | Persistent | Until expiration, revocation or invalidation. |

These authorization characteristics may be combined.

For example, a persistent authorization may also
be restricted to:

- A specified account.
- An identified rule.
- A specified operation type.
- A daily quantitative limit.
- Defined processing conditions.

Persistent authorization must not be interpreted
as unlimited or irrevocable authorization.

##### Authorization Lifecycle

An authorization may undergo several lifecycle
events:

- Definition.
- Explicit granting.
- Activation.
- Modification.
- Reassessment.
- Expiration.
- Revocation.
- Invalidation.

These events must remain identifiable.

Authorization status must remain distinct from
the status of operations that previously used
that authorization.

Revocation must not erase the historical fact
that an operation was previously authorized.

#### 4.10.19. Centralized Validation Center

MAYOMABO must provide a functional space
centralizing decisions requiring human intervention.

##### Validation Request Information

A validation request must provide relevant
information concerning:

- The intended operation.
- Its purpose and justification.
- The affected account and elements.
- Foreseeable consequences.
- Applicable risks.
- Identified uncertainties.
- Restoration possibilities.
- Required permissions.
- Applicable simulation results.

##### Illustrative Validation Requests

| Proposal | Foreseeable Consequence | Illustrative Risk |
| --- | --- | --- |
| Classification of 42 Messages | Addition of 87 category associations. | Low |
| Archiving of 128 Newsletters | Removal from the inbox. | Moderate |
| Removal of 3 Legacy Categories | Modification of the remote organization. | High |
| Moving 12 Messages to Trash | Restoration limited by provider retention policies. | High |

These examples are fictional.

Their risk qualifications are illustrative and
must not be interpreted as universal risk
assignments.

##### Available User Decisions

| Decision | Consequence |
| --- | --- |
| Inspect | Examine the proposal and its supporting information. |
| Validate | Accept the proposed decision as appropriate. |
| Authorize | Explicitly permit the identified admissible operations. |
| Refuse | Reject the proposal or deny its execution. |
| Defer | Postpone the decision. |
| Modify | Adjust the proposed operations. |
| Partially Authorize | Authorize only a precisely identified portion of the proposal. |

Validation and execution authorization must
remain conceptually distinct.

A user interaction may combine both decisions
when its meaning and consequences are explicit.

##### Modified Proposals

Modification or partial authorization of a
proposal must not bypass applicable:

- Simulation requirements.
- Dependency verification.
- Risk assessment.
- Preservation requirements.
- Authorization reassessment.

A modified proposal may require a new simulation
or execution plan version.

#### 4.10.20. Centralized Permission Matrix

MAYOMABO must enable users to understand and
configure applicable permissions through a
centralized representation.

The permission matrix must distinguish:

- Configured permissions.
- Effective permissions.
- Provider restrictions.
- Internal restrictions.
- Contextual policies.
- Applicable autonomy levels.
- Fundamental prohibitions.

##### Illustrative General Permission Matrix

| Processing Type | General Configuration |
| --- | --- |
| Message Inventory | N4 |
| Audit and Diagnosis | N4 |
| Classification | N3 |
| Category Creation | N2 |
| Classification Association Removal | N2 |
| Archiving | N2 |
| Read Status Modification | Prohibited |
| Move to Trash | Prohibited |
| Native Provider Filter Modification | N2 |
| Permanent Message Deletion | Fundamentally Prohibited |

This configuration is fictional.

It does not represent actual permissions or
mandatory default settings.

The displayed autonomy levels must not be
interpreted as independently granted execution
authorizations.

Native provider filter modification remains
subject to provider capabilities and applicable
functional requirements.

##### Effective Permission Visibility

Users must be capable of identifying why a
configured permission does not result in an
effective authorization.

For example, an operation may be blocked because:

- A required provider permission is unavailable.
- An internal authorization has expired.
- A contextual restriction applies.
- A quantitative limit has been reached.
- Human validation remains necessary.
- A fundamental prohibition applies.

The centralized representation must not conceal
applicable restrictions.

#### 4.10.21. Global Supervision Center

MAYOMABO must provide a centralized view of
its operational status.

The supervision center must aggregate relevant
information originating from all functional
domains.

##### Illustrative Supervision Summary

| Indicator | Value |
| --- | ---: |
| Connected Accounts | 2 |
| Active Processing Operations | 3 |
| Pending Decisions | 14 |
| Critical Anomalies | 0 |
| Active Rules | 86 |
| Suspended Processing Operations | 1 |

##### Illustrative Processing Activity

| Processing Operation | Status |
| --- | --- |
| Personal Account Synchronization | 100% processing progress |
| New Message Classification | 68% processing progress |
| Weekly Audit | 24% processing progress |
| Automatic Archiving | Suspended because the daily limit has been reached. |

These values are fictional.

Processing progress must not independently be
interpreted as evidence of verified success.

##### Supervision Capabilities

Users must be capable of:

- Identifying active processing.
- Inspecting individual operations.
- Consulting applicable authorizations.
- Identifying pending decisions.
- Understanding suspension causes.
- Consulting relevant errors and anomalies.
- Monitoring operational limits.
- Intervening when necessary.

The supervision center must not constitute
an alternative execution mechanism capable of
bypassing domain-specific protections.

#### 4.10.22. Suspension and Emergency Stop

MAYOMABO must provide readily accessible
emergency intervention mechanisms.

Five intervention scopes are distinguished.

| Level | Scope | Action |
| --- | --- | --- |
| 1 | Individual Processing | Suspend a specified processing operation. |
| 2 | Operation Type | Suspend a specified type of operation. |
| 3 | Account | Suspend processing associated with a specified account. |
| 4 | Remote Writes | Suspend all applicable remote write operations. |
| 5 | Global Processing | Suspend all application processing within the applicable stop scope. |

These levels describe intervention scopes rather
than autonomy or authorization levels.

##### Emergency Stop Behavior

An emergency stop must prevent the initiation
of new operations within its applicable scope.

Operations already submitted to a mailbox
provider may not be immediately interruptible.

MAYOMABO must:

- Identify affected in-flight operations.
- Preserve relevant execution information.
- Reconcile uncertain outcomes when possible.
- Verify actual results when authorization permits.
- Report remaining uncertainties.

Necessary protection, traceability and shutdown
activities must remain possible when required
to safely establish the resulting state.

They must not be used to initiate unrelated
processing or unauthorized remote modifications.

##### Stop and Restoration Separation

Stopping processing must not automatically
trigger restoration of previously completed
operations.

Restoration constitutes a distinct operation
subject to applicable authorization, simulation
and verification requirements.

##### Controlled Resumption

Processing resumption must account for:

- Current suspension conditions.
- Current authorizations.
- Applicable protection restrictions.
- Execution plan validity.
- Relevant remote states.
- Pending and uncertain operations.
- Applicable resource and quantitative limits.

Application restart, reconnection or a new
maintenance trigger must not independently
bypass an active suspension.

#### 4.10.23. Authorization Revocation and Expiration

Authorizations must not be considered permanently
acquired.

The user must remain capable of revoking
authorizations.

| Event | Expected Consequence |
| --- | --- |
| Manual Revocation | Block initiation of newly unauthorized operations. |
| Temporal Expiration | Invalidate the expired authorization. |
| Significant Plan Modification | Reassess the applicable execution authorization. |
| Rule Modification | Verify whether the existing authorization covers the modified rule. |
| Quantitative Limit Reached | Suspend or block additional operations according to the applicable policy. |
| Provider Permission Revocation | Block affected accesses and operations. |
| Critical Anomaly | Preventively suspend affected processing according to applicable protections. |

Reaching an operational limit does not necessarily
revoke the underlying authorization.

The authorization may remain valid while further
operations are temporarily inadmissible.

##### Reconnection Boundaries

Restoring access to a mailbox account must not
automatically restore previously revoked internal
authorizations.

Provider permission restoration and internal
authorization restoration constitute distinct
events.

##### In-Flight Operations

Revocation or expiration must prevent initiation
of newly unauthorized operations.

Operations already submitted to the provider
may require subsequent reconciliation.

Such reconciliation must remain subject to
current information access and processing
authorizations.

MAYOMABO must not guarantee immediate cancellation
when provider capabilities do not support it.

#### 4.10.24. Protection Against Privilege Escalation

MAYOMABO must never independently grant itself
additional privileges.

This restriction applies to:

- Internal processing mechanisms.
- Artificial intelligence engines.
- Imported rules.
- Imported configurations.
- Learning mechanisms.
- Personalized adaptations.
- Maintenance policies.
- Authorization profiles.
- Restoration mechanisms.

##### Authorized Recommendation

MAYOMABO may observe that a classification rule
produces satisfactory results and recommend
considering an autonomy increase from N2 to N3.

The recommendation must explain:

- Supporting observations.
- Available evidence.
- Proposed autonomy changes.
- Affected operations.
- Applicable restrictions.
- Potential consequences.

The user must remain free to refuse the
recommendation.

##### Prohibited Behavior

MAYOMABO must not independently increase its
autonomy because it considers its results
sufficiently reliable.

Classification reliability, processing history
and previous user decisions must not independently
grant additional privileges.

A privilege extension requires an explicit
applicable authorization.

Fundamental prohibitions must remain effective
regardless of user-configurable privileges.

#### 4.10.25. Authorization and Decision History

MAYOMABO must preserve traceability of significant
authorization and validation events.

Each significant authorization event must identify,
as applicable:

- The authorization concerned.
- Its nature.
- Its scope.
- Its restrictions.
- Its origin.
- Its identifiable author.
- Its granting date.
- Its validity conditions.
- Its modifications.
- Its expiration or revocation.
- Operations that used the authorization.

Authorization history must distinguish historical
permissions from currently effective permissions.

##### Historical Authorization Example

An operation may have been authorized and
performed before the associated authorization
was revoked.

The history must preserve both facts:

- The authorization was applicable when the
  operation was performed.
- The authorization is no longer applicable
  to future operations.

Historical records must not independently restore
or reactivate permissions.

##### Traceability Boundaries

Authorization history must comply with applicable
confidentiality and retention requirements.

Authentication secrets and access tokens must
not be exposed through authorization history.

History preservation, consultation and export
must reuse the applicable traceability mechanisms
defined within DOM-11.

#### 4.10.26. Optional Authorization Profiles

Granular authorization configuration may become
complex for inexperienced users.

MAYOMABO must provide optional configuration
profiles.

| Profile | Philosophy |
| --- | --- |
| Observation | Analysis and recommendations without remote writes. |
| Cautious | Modifications subject to human validation. |
| Balanced | Automation of routine preauthorized operations. |
| Automated | Extended autonomy within explicitly defined boundaries. |
| Custom | Detailed configuration of individual permissions and autonomy levels. |

These profiles constitute configurable starting
points.

They must not impose a specific authorization
configuration.

##### Profile Application

Before applying a profile, MAYOMABO must present:

- Proposed permissions.
- Proposed restrictions.
- Proposed autonomy levels.
- Differences from the current configuration.
- Significant extensions of privileges.
- Relevant consequences and limitations.

Selecting a profile must not independently
grant additional permissions.

Applicable authorization requirements must
remain satisfied.

##### Profile Boundaries

An authorization profile must not:

- Override fundamental restrictions.
- Grant unavailable provider permissions.
- Bypass mandatory simulation requirements.
- Conceal effective permissions.
- Reactivate revoked authorizations.
- Automatically authorize remote writes on
  newly connected accounts.

The exact default permissions associated with
each predefined profile remain subject to
subsequent specification.

#### 4.10.27. Authorization Decision Boundaries

MAYOMABO must distinguish the following functional
concepts.

| Concept | Meaning |
| --- | --- |
| Capability | An operation is technically supported. |
| Permission | An applicable access or operation right has been granted. |
| Autonomy | A configured level of decision-making independence. |
| Validation | A proposed decision has been evaluated and accepted. |
| Authorization | An identified operation is permitted within applicable restrictions. |
| Admissibility | All mandatory execution prerequisites are satisfied. |
| Execution | An operation has been initiated or performed. |
| Verification | The actual operation result has been established. |

These concepts must not be treated as equivalent.

For example:

- A supported operation may be prohibited.
- A validated proposal may remain unauthorized.
- An authorized operation may remain inadmissible.
- An admissible operation may remain pending.
- A completed request may remain unverified.

##### Operational Admissibility

The complete admissibility model is defined in
the [Business Rules](06-business-rules.md) document.

Authorization evaluation must remain integrated
with applicable:

- Fundamental restrictions.
- External constraints.
- Protection requirements.
- Quantitative limits.
- Simulation and validation requirements.
- Operation dependencies.
- Operational guarantees.

The authorization domain must not independently
replace these requirements.

#### 4.10.28. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-10.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-843 to FCT-854 | BSN-023, BSN-024, BSN-025, BSN-026, BSN-027, BSN-030, BSN-041 |
| FCT-855 to FCT-869 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-030, BSN-039, BSN-040 |
| FCT-870 to FCT-881 | BSN-021, BSN-023, BSN-029, BSN-030, BSN-039, BSN-040 |
| FCT-882 to FCT-896 | BSN-023, BSN-026, BSN-029, BSN-030, BSN-033 |
| FCT-897 to FCT-913 | BSN-010, BSN-026, BSN-028, BSN-029, BSN-030, BSN-034, BSN-041 |
| FCT-914 to FCT-925 | BSN-023, BSN-024, BSN-025, BSN-027, BSN-030, BSN-038, BSN-039, BSN-041 |
| FCT-926 to FCT-940 | BSN-021, BSN-027, BSN-031, BSN-033, BSN-034, BSN-044, BSN-050 |
| FCT-941 to FCT-954 | BSN-026, BSN-030, BSN-031, BSN-034 |
| FCT-955 to FCT-968 | BSN-023, BSN-025, BSN-026, BSN-030, BSN-031, BSN-034 |
| FCT-969 to FCT-978 | BSN-022, BSN-023, BSN-025, BSN-026, BSN-029, BSN-030, BSN-040 |
| FCT-979 to FCT-989 | BSN-023, BSN-027, BSN-033, BSN-034, BSN-041, BSN-054 |
| FCT-990 to FCT-1003 | BSN-023, BSN-030, BSN-037, BSN-038, BSN-039, BSN-040, BSN-041, BSN-042 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.10.29. Relationships with Other Functional Domains

Supervision and authorizations constitute a
transversal functional domain interacting with
all other domains.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides provider permissions, account connection status and authentication information. |
| DOM-02 | Uses applicable authorizations for information collection and synchronization. |
| DOM-03 | Uses authorized information and processing scopes during audits. |
| DOM-04 | Uses applicable permissions for architecture modifications and deployment decisions. |
| DOM-05 | Uses rule validation, activation and execution authorizations. |
| DOM-06 | Uses classification authorizations, analysis restrictions and human validation mechanisms. |
| DOM-07 | Provides simulation results, execution plans and authorization reassessment conditions. |
| DOM-08 | Uses effective execution authorizations, suspension controls and operational restrictions. |
| DOM-09 | Uses autonomy policies, preauthorizations, cumulative limits and supervision mechanisms. |
| DOM-11 | Provides authorization history, decision traceability and restoration references. |
| DOM-12 | Provides supervision indicators and activity reports. |
| DOM-13 | Supports authorized exploration of operations, decisions and authorizations. |
| DOM-14 | Provides configuration mechanisms and customization assistance. |
| DOM-15 | Establishes security and confidentiality protections applicable to authorization mechanisms. |
| DOM-16 | Ensures that portability and integration mechanisms respect applicable authorizations. |

Authorization enforcement must remain consistent
throughout all functional domains.

Shared supervision and authorization mechanisms
must not be unnecessarily duplicated.

#### 4.10.30. Scope and Implementation Boundaries

The features identified within DOM-10 describe
the overall target scope of supervision and
authorizations.

They do not necessarily belong to the MVP.

The initial release must provide the supervision
and authorization capabilities required for
its supported operations.

Applicable fundamental protections must not be
deferred solely because advanced configuration
or supervision interfaces are scheduled for
later releases.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Authorization representation.
- Permission evaluation mechanisms.
- Contextual policy representation.
- Authorization condition evaluation.
- Authorization validity periods.
- Default authorization profile settings.
- Validation request representation.
- Sensitive operation confirmation mechanisms.
- Permission matrix presentation.
- Supervision interface organization.
- Emergency stop implementation.
- Suspension state persistence.
- In-flight operation reconciliation.
- Resumption conditions.
- Authorization history representation.
- Privilege escalation detection mechanisms.

The applicable requirements and constraints are
defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific authorization framework,
access control model, policy engine, interface
technology or execution architecture.

#### 4.10.31. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Authorization Level Management | FCT-843 to FCT-854 | 12 |
| Granular Permission Configuration | FCT-855 to FCT-869 | 15 |
| Autonomy Level Management | FCT-870 to FCT-881 | 12 |
| Authorization Lifecycle Management | FCT-882 to FCT-896 | 15 |
| Validation Request Management | FCT-897 to FCT-913 | 17 |
| Permission Consultation and Configuration | FCT-914 to FCT-925 | 12 |
| Centralized Supervision | FCT-926 to FCT-940 | 15 |
| Suspension and Emergency Stop | FCT-941 to FCT-954 | 14 |
| Authorization Revocation and Reassessment | FCT-955 to FCT-968 | 14 |
| Privilege Escalation Prevention | FCT-969 to FCT-978 | 10 |
| Authorization and Decision History | FCT-979 to FCT-989 | 11 |
| Profiles and Configuration Assistance | FCT-990 to FCT-1003 | 14 |
| **Total** | **FCT-843 to FCT-1003** | **161** |

### 4.11. DOM-11 - Traceability and Restoration

#### 4.11.1. Purpose

Traceability and restoration constitute fundamental
safety mechanisms within MAYOMABO.

Users must be able to delegate mailbox management
while retaining the ability to understand, verify
and, whenever technically possible, reverse the
application's interventions.

The principal objectives of this domain are:

- Recording significant events.
- Preserving decision and operation history.
- Identifying the origin and consequences of modifications.
- Preserving appropriate reference states.
- Evaluating restoration possibilities.
- Supporting selective and differential restoration.
- Managing restoration conflicts.
- Assisting users with independent backups.
- Protecting historical information integrity.
- Preserving information confidentiality.
- Providing centralized history and restoration capabilities.

Restoration capabilities must not be presented as
unconditional guarantees against information loss.

#### 4.11.2. Event Collection

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1004 | Connection Event Collection | Record significant account connection and authentication events. |
| FCT-1005 | Data Access Event Collection | Record significant information access events. |
| FCT-1006 | Data Processing Event Collection | Record significant information processing activities. |
| FCT-1007 | Classification Decision Collection | Record significant classification decisions and their outcomes. |
| FCT-1008 | Architecture Event Collection | Record significant classification architecture modifications. |
| FCT-1009 | Rule Event Collection | Record significant rule creation, modification and activation events. |
| FCT-1010 | Authorization Event Collection | Record significant authorization lifecycle events originating from DOM-10. |
| FCT-1011 | Mailbox Modification Collection | Record intended and performed remote mailbox modifications. |
| FCT-1012 | Error and Anomaly Collection | Record significant errors, discrepancies and anomalies. |
| FCT-1013 | Interruption Event Collection | Record significant suspension, interruption and resumption events. |
| FCT-1014 | Restoration Event Collection | Record restoration decisions, operations and results. |
| FCT-1015 | External Transmission Event Collection | Record significant external information transmission events. |
| FCT-1016 | Configuration Event Collection | Record significant configuration modifications. |
| FCT-1017 | Blocked Operation Collection | Record operations blocked by applicable protection mechanisms. |
| FCT-1018 | Failed Operation Collection | Record significant unsuccessful operation attempts. |

#### 4.11.3. Log Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1019 | Activity Log | Provide an understandable representation of MAYOMABO activity. |
| FCT-1020 | Decision Log | Provide information explaining significant processing decisions. |
| FCT-1021 | Audit and Security Log | Provide traceability of authorizations, sensitive accesses and security events. |
| FCT-1022 | Technical Log | Preserve information required for technical diagnosis. |
| FCT-1023 | Log Event Qualification | Qualify events according to their nature and significance. |
| FCT-1024 | Log Severity Management | Distinguish informational events, warnings, errors and critical anomalies. |
| FCT-1025 | Log Event Correlation | Associate related events originating from different processing stages. |
| FCT-1026 | Log Detail Configuration | Configure authorized diagnostic detail levels without disabling mandatory traceability. |
| FCT-1027 | Log View Selection | Present complementary views adapted to user and diagnostic requirements. |
| FCT-1028 | Log Account Isolation | Preserve separation between historical information associated with different accounts. |

#### 4.11.4. Decision and Operation Traceability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1029 | Operation Reference Assignment | Assign a stable reference to each significant operation. |
| FCT-1030 | Operation Timestamp Recording | Record relevant operation dates and times. |
| FCT-1031 | Operation Account Association | Associate operations with their affected accounts. |
| FCT-1032 | Operation Type Recording | Identify the nature of each recorded operation. |
| FCT-1033 | Operation Origin Recording | Identify the origin of an operation. |
| FCT-1034 | Operation Trigger Recording | Identify the event or decision that initiated processing. |
| FCT-1035 | Operation Actor Identification | Identify the user or processing mechanism responsible for an operation. |
| FCT-1036 | Autonomy Context Recording | Record the autonomy level applicable to an operation. |
| FCT-1037 | Rule Version Association | Associate decisions and operations with applicable rule versions. |
| FCT-1038 | Architecture Version Association | Associate operations with applicable architecture versions. |
| FCT-1039 | Authorization Reference Association | Associate operations with their applicable authorization references. |
| FCT-1040 | Simulation and Plan Association | Associate operations with applicable simulations and execution plan versions. |
| FCT-1041 | Decision Justification Recording | Preserve authorized information supporting significant decisions. |
| FCT-1042 | Operation Intent Preservation | Preserve intended modifications before consequential remote execution. |
| FCT-1043 | Effective Modification Recording | Record modifications actually performed. |
| FCT-1044 | Verification Result Recording | Preserve observed results and their verification qualifications. |
| FCT-1045 | Operation Dependency Traceability | Identify relationships between prerequisite and dependent operations. |
| FCT-1046 | Operation Lifecycle Reconstruction | Reconstruct the identifiable sequence from operation triggering to final verification. |

#### 4.11.5. Reference State Preservation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1047 | Individual Reference State Creation | Preserve relevant information concerning a specified message or element. |
| FCT-1048 | Collective Reference State Creation | Preserve relevant information concerning an identified group of messages. |
| FCT-1049 | Structural Reference State Creation | Preserve relevant category structures and organizational relationships. |
| FCT-1050 | Configuration Reference State Creation | Preserve relevant rule, preference and configuration states. |
| FCT-1051 | Global Reference State Creation | Preserve information required for a significant reorganization. |
| FCT-1052 | Reference State Identification | Assign stable references to preserved states. |
| FCT-1053 | Reference State Scope Recording | Identify the elements and information covered by a reference state. |
| FCT-1054 | Reference State Timestamp Recording | Record the date and time associated with a reference state. |
| FCT-1055 | Initial Association Preservation | Preserve initial classification associations required for verification and restoration. |
| FCT-1056 | Initial Status Preservation | Preserve relevant initial message statuses. |
| FCT-1057 | Reference State Dependency Recording | Identify operations and other artifacts depending on preserved reference states. |
| FCT-1058 | Reference State Completeness Verification | Verify whether preserved information is sufficient for its intended purpose. |
| FCT-1059 | Reference State Integrity Verification | Verify the integrity of preserved reference information whenever possible. |
| FCT-1060 | Reference State Data Minimization | Limit preserved information to what is necessary and authorized. |
| FCT-1061 | Reference State Availability Verification | Verify that required reference information remains accessible before dependent operations. |

#### 4.11.6. Restoration Scope Selection

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1062 | Individual Operation Restoration Selection | Select a specified modification for restoration. |
| FCT-1063 | Message-Based Restoration Selection | Select modifications associated with a specified message. |
| FCT-1064 | Collective Restoration Selection | Select modifications associated with an identified group of messages. |
| FCT-1065 | Batch Restoration Selection | Select operations associated with a migration batch. |
| FCT-1066 | Processing-Based Restoration Selection | Select effects associated with a maintenance or migration operation. |
| FCT-1067 | Structural Restoration Selection | Select previous organizational structures for potential restoration. |
| FCT-1068 | Configuration Restoration Selection | Select previous rule or configuration versions for potential restoration. |
| FCT-1069 | Partial Restoration Selection | Select only specified modifications within a larger operation. |
| FCT-1070 | Restoration Scope Modification | Adjust the selected restoration scope. |
| FCT-1071 | Restoration Exclusion Configuration | Exclude specified elements or modifications from restoration. |
| FCT-1072 | Restoration Eligibility Identification | Identify operations potentially eligible for restoration. |
| FCT-1073 | Restoration Limitation Presentation | Present known limitations affecting selected restoration operations. |

#### 4.11.7. Differential Restoration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1074 | Original Modification Identification | Identify modifications effectively performed by the original operation. |
| FCT-1075 | Current State Verification | Verify relevant current states before preparing restoration. |
| FCT-1076 | Inverse Operation Identification | Determine operations capable of reversing selected modifications. |
| FCT-1077 | Added Association Restoration | Prepare removal of associations introduced by the original operation. |
| FCT-1078 | Removed Association Restoration | Prepare restoration of associations removed by the original operation. |
| FCT-1079 | Message Status Restoration | Prepare restoration of statuses modified by the original operation. |
| FCT-1080 | Structural Modification Restoration | Prepare reversal of supported organizational modifications. |
| FCT-1081 | Configuration Version Restoration | Restore selected previous configuration versions subject to applicable validation. |
| FCT-1082 | Unrelated Modification Preservation | Preserve legitimate modifications unrelated to the selected restoration. |
| FCT-1083 | Redundant Restoration Prevention | Avoid inverse operations whose intended result is already satisfied. |
| FCT-1084 | Differential Restoration Plan Generation | Generate a plan limited to necessary and authorized inverse modifications. |
| FCT-1085 | Partial Restoration Preparation | Prepare safe restoration of independently restorable modifications. |
| FCT-1086 | Authorized Restoration Execution | Initiate admissible restoration operations through the applicable execution mechanisms. |
| FCT-1087 | Restoration Result Verification | Verify the actual results of restoration operations. |
| FCT-1088 | Original Operation History Preservation | Preserve original operation history after restoration. |

#### 4.11.8. Restoration Simulation and Planning

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1089 | Restoration Simulation Creation | Prepare a simulation of intended restoration operations. |
| FCT-1090 | Restoration Prerequisite Verification | Verify required reference information, capabilities and authorizations. |
| FCT-1091 | Restoration Dependency Identification | Identify dependencies between intended inverse operations. |
| FCT-1092 | Restoration Consequence Analysis | Evaluate foreseeable restoration consequences. |
| FCT-1093 | Restoration Risk Assessment | Evaluate risks associated with intended restoration operations. |
| FCT-1094 | Restoration Feasibility Assessment | Determine whether selected modifications can be reliably reversed. |
| FCT-1095 | Mandatory Restoration Simulation Enforcement | Require preliminary simulation for significant or sensitive restorations. |
| FCT-1096 | Restoration Plan Construction | Construct an identifiable plan of intended inverse operations. |
| FCT-1097 | Restoration Operation Ordering | Define an execution order respecting applicable dependencies. |
| FCT-1098 | Progressive Restoration Planning | Organize significant restorations into controlled processing groups. |
| FCT-1099 | Restoration Authorization Request | Request required authorizations for intended restoration operations. |
| FCT-1100 | Restoration Plan Validity Verification | Verify continued validity before restoration execution. |
| FCT-1101 | Restoration Result Comparison | Compare verified restoration results with intended outcomes. |

#### 4.11.9. Restoration Conflict Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1102 | Restoration Conflict Detection | Identify current states incompatible with intended inverse operations. |
| FCT-1103 | Concurrent Modification Identification | Identify relevant modifications performed after the original operation. |
| FCT-1104 | Contradictory Modification Detection | Identify subsequent modifications conflicting with restoration objectives. |
| FCT-1105 | Missing Category Detection | Identify unavailable categories required for restoration. |
| FCT-1106 | Category Recreation Assessment | Evaluate whether missing categories can be safely recreated. |
| FCT-1107 | Message Unavailability Detection | Identify messages that cannot currently be accessed or restored. |
| FCT-1108 | Insufficient Reference Information Detection | Identify missing information preventing reliable restoration. |
| FCT-1109 | Restoration Authorization Conflict Detection | Identify restoration operations no longer covered by applicable authorizations. |
| FCT-1110 | Restoration Conflict Presentation | Present conflicts and their foreseeable consequences. |
| FCT-1111 | Individual Conflict Resolution | Enable users to resolve specified restoration conflicts. |
| FCT-1112 | Conflict Resolution Policy Application | Apply compatible and previously authorized conflict resolution policies. |
| FCT-1113 | Independent Restoration Continuation | Continue unaffected restoration operations when safe partial execution remains possible. |
| FCT-1114 | Unresolved Restoration Conflict Abstention | Prevent inverse operations when conflicts cannot be reliably resolved. |
| FCT-1115 | Restoration Impossibility Reporting | Explicitly identify modifications that cannot be restored. |

#### 4.11.10. Independent Backup Assistance

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1116 | Backup Requirement Presentation | Inform users when independent backups are appropriate or required by an applicable policy. |
| FCT-1117 | Backup Preparation Assistance | Guide users through supported independent backup preparation procedures. |
| FCT-1118 | Provider Backup Capability Identification | Identify available provider-supported backup mechanisms. |
| FCT-1119 | Backup Reference Registration | Register information concerning an independently created backup. |
| FCT-1120 | Backup Presence Verification | Verify the presence of referenced backup artifacts whenever accessible. |
| FCT-1121 | Backup Age Verification | Determine the age of an identified backup. |
| FCT-1122 | Backup Scope Identification | Identify the declared or verifiable information covered by a backup. |
| FCT-1123 | Backup Integrity Verification | Perform supported integrity checks on accessible backup artifacts. |
| FCT-1124 | Backup Verification Limitation Presentation | Explain what backup checks establish and what remains unverified. |
| FCT-1125 | Backup Freshness Warning | Inform users when a backup may no longer represent relevant current information. |
| FCT-1126 | Backup and Restoration Distinction | Clearly distinguish independent backups from logical restoration records. |

#### 4.11.11. Historical Information Integrity Protection

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1127 | Historical Event Integrity Protection | Protect recorded events against unauthorized or silent modification. |
| FCT-1128 | Historical Correction Recording | Record corrections without silently replacing original events. |
| FCT-1129 | Original Event Preservation | Preserve original records when corrections are added. |
| FCT-1130 | Historical Alteration Detection | Detect unauthorized historical alterations whenever technically possible. |
| FCT-1131 | Logging Interruption Detection | Identify interruptions affecting required event recording. |
| FCT-1132 | Historical Gap Identification | Identify missing or incomplete historical information. |
| FCT-1133 | Mandatory Logging Availability Verification | Verify availability of required traceability mechanisms before dependent operations. |
| FCT-1134 | Mandatory Reference Availability Enforcement | Block operations when required restoration reference information cannot be preserved. |
| FCT-1135 | Sensitive Operation Traceability Enforcement | Prevent sensitive operations when mandatory traceability cannot be established. |
| FCT-1136 | Historical Information Access Control | Restrict access to sensitive historical information. |
| FCT-1137 | Historical Integrity Anomaly Reporting | Report detected integrity problems and their consequences. |
| FCT-1138 | Restoration Event Association | Associate restoration events with original operation references without erasing original history. |

#### 4.11.12. Confidentiality and Retention Policies

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1139 | Historical Data Minimization | Limit recorded information to necessary and authorized historical purposes. |
| FCT-1140 | Message Subject Logging Configuration | Configure limited retention of message subjects when authorized. |
| FCT-1141 | Message Body Logging Restriction | Prevent message body logging by default. |
| FCT-1142 | Attachment Content Logging Restriction | Prevent attachment content logging by default. |
| FCT-1143 | Authentication Secret Logging Prevention | Prevent passwords, access tokens and other authentication secrets from being recorded in logs. |
| FCT-1144 | External Processing Traceability Minimization | Record external processing without unnecessary duplication of transmitted content. |
| FCT-1145 | Historical Retention Policy Configuration | Define applicable historical information retention periods. |
| FCT-1146 | Reference State Retention Configuration | Define applicable reference state retention periods. |
| FCT-1147 | Retention Dependency Identification | Identify restoration and verification capabilities depending on retained information. |
| FCT-1148 | Historical Purge Consequence Presentation | Explain foreseeable consequences of deleting historical information. |
| FCT-1149 | Restoration Capability Loss Warning | Inform users of restoration possibilities that may be lost following a purge. |
| FCT-1150 | Authorized Historical Purge | Remove eligible historical information according to applicable retention and authorization requirements. |
| FCT-1151 | Authorized Reference State Purge | Remove eligible reference states according to applicable requirements. |
| FCT-1152 | Retention Policy Enforcement | Apply effective retention policies and applicable legal obligations. |
| FCT-1153 | Post-Purge Restoration Reassessment | Update restoration qualifications following removal of required information. |

#### 4.11.13. History Consultation, Search and Export

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1154 | Centralized History and Restoration Center | Provide centralized access to historical information and restoration capabilities. |
| FCT-1155 | Historical Event Consultation | Present recorded events within their authorized scope. |
| FCT-1156 | Operation Detail Consultation | Present detailed information concerning selected operations. |
| FCT-1157 | Decision History Consultation | Present significant decisions and their supporting information. |
| FCT-1158 | Historical Event Search | Enable authorized searches using shared DOM-13 capabilities. |
| FCT-1159 | Historical Event Filtering | Filter events according to account, period, type, status and other relevant criteria. |
| FCT-1160 | Related Event Exploration | Navigate between associated operations, decisions and historical references. |
| FCT-1161 | Restorable Operation Identification | Identify operations with potential restoration possibilities. |
| FCT-1162 | Restoration Qualification Consultation | Present current restoration feasibility and limitations. |
| FCT-1163 | Restoration History Consultation | Present previous restoration operations and their verified results. |
| FCT-1164 | Historical Information Export | Export selected authorized historical information through compatible mechanisms. |
| FCT-1165 | Reference Information Export | Export authorized reference information when supported and appropriate. |
| FCT-1166 | Restoration Initiation | Enable users to initiate the controlled restoration preparation process from selected historical events. |

#### 4.11.14. Fundamental Functional Orientations

The following twelve orientations govern traceability
and restoration capabilities.

| ID | Orientation |
| --- | --- |
| TRC-O01 | Traceability of significant interventions and events. |
| TRC-O02 | Activity, decision, audit and technical logs. |
| TRC-O03 | Precise identification of operation origins, contexts and results. |
| TRC-O04 | Proportionate preservation of reference states. |
| TRC-O05 | Multiple restoration levels supporting complete or selective restoration. |
| TRC-O06 | Preference for differential restoration. |
| TRC-O07 | Simulation and authorization of sensitive restorations. |
| TRC-O08 | Restoration conflict detection and management. |
| TRC-O09 | Separation between logical restoration and independent backups. |
| TRC-O10 | Historical information integrity protection. |
| TRC-O11 | Confidentiality and controlled historical information retention. |
| TRC-O12 | Centralized history and restoration center. |

#### 4.11.15. Significant Event Traceability

MAYOMABO distinguishes twelve principal event types.

| ID | Event Type |
| --- | --- |
| TRC-T01 | Connections and Authentications |
| TRC-T02 | Data Access and Processing |
| TRC-T03 | Classification Decisions |
| TRC-T04 | Architecture Modifications |
| TRC-T05 | Rule Creation and Modification |
| TRC-T06 | Authorizations and Revocations |
| TRC-T07 | Mailbox Modifications |
| TRC-T08 | Errors and Anomalies |
| TRC-T09 | Suspensions and Interruptions |
| TRC-T10 | Restoration Operations |
| TRC-T11 | External Data Transmissions |
| TRC-T12 | Configuration Modifications |

Traceability must account for:

- Manual operations.
- Assisted operations.
- Semi-autonomous operations.
- Autonomous operations.
- Unsuccessful attempts.
- Operations blocked by protection mechanisms.
- Operations with uncertain outcomes.

Event types constitute functional classifications.

They do not impose a specific event storage model.

##### Operation Outcome Distinction

Historical information must distinguish:

- Intended operations.
- Requested operations.
- Performed operations.
- Verified results.
- Failed operations.
- Blocked operations.
- Indeterminate outcomes.

The absence of a verified result must not be
interpreted as successful execution.

#### 4.11.16. Complementary Log Views

MAYOMABO distinguishes four complementary
functional log views.

| Log | Purpose | Illustrative Information |
| --- | --- | --- |
| Activity Log | Present understandable application activity. | 42 messages automatically classified. |
| Decision Log | Explain significant processing decisions. | Applied rule, satisfied conditions and selected category. |
| Audit and Security Log | Provide traceability of sensitive operations and security events. | Authorization changes, data accesses and security anomalies. |
| Technical Log | Support technical diagnosis and problem resolution. | Processing errors, technical events and diagnostic information. |

These views may expose different levels of detail
according to their purpose and applicable
authorizations.

They do not necessarily require four independent
storage systems.

##### Mandatory and Optional Logging

Users may configure optional diagnostic detail
levels.

Such configuration must not disable mandatory
traceability required by applicable protections.

Technical logs must not become an alternative
mechanism for retaining unauthorized information.

#### 4.11.17. Precise Operation Identification

Each significant operation must be associated
with sufficient information to understand its
origin, context and consequences.

##### Illustrative Operation Record

| Property | Value |
| --- | --- |
| Operation Reference | OP-00008421 |
| Date and Time | 2026-12-14 09:42:17 |
| Account | Personal Mailbox |
| Operation | Classification Association Addition |
| Origin | Daily Maintenance |
| Autonomy | N3 |
| Rule | R-024, Version 3 |
| Architecture | B+, Version 1.1 |
| Authorization | AUT-012 |
| Trigger | New Message |
| Added Association | Documents / Invoices |
| Verification | Verified |
| Restoration | Potentially possible after current state verification. |

Illustrative justification:

The applicable classification rule conditions
were satisfied.

This record is fictional.

Its reference values do not establish definitive
identifier formats or technical data structures.

##### Operation Lifecycle Traceability

MAYOMABO must support reconstruction of the
identifiable processing sequence:

1. Operation triggering.
2. Decision production.
3. Applicable validation.
4. Applicable authorization.
5. Preliminary intent recording.
6. Execution request.
7. Effective modification.
8. Result verification.
9. Final result recording.

These stages represent complementary traceability
responsibilities.

They do not impose an inflexible execution
sequence on every operation type.

#### 4.11.18. Reference State Preservation

Before performing modifications, MAYOMABO must
preserve the information required by applicable
verification and restoration guarantees.

Five reference state levels are distinguished.

| ID | Level | Scope |
| --- | --- | --- |
| REF-01 | Individual | A specified message or element. |
| REF-02 | Collective | An identified group of messages. |
| REF-03 | Structural | Category organization and relationships. |
| REF-04 | Configuration | Rules, preferences and settings. |
| REF-05 | Global | Information required for a significant reorganization. |

##### Proportionate Reference Information

A reference state does not necessarily require
a complete copy of the affected messages.

Restoring a classification may require only:

- Relevant message identifiers.
- Relevant category identifiers.
- Initial classification associations.
- Intended modifications.
- Effectively performed modifications.
- Applicable verification results.

Additional information may be necessary depending
on the operation and provider capabilities.

Reference information must remain proportionate
to its intended purpose.

##### Reference State Limitations

A reference state must not be presented as:

- A complete mailbox backup.
- A guarantee of message recovery.
- Evidence that all subsequent modifications
  can be reversed.
- Authorization to perform restoration.

When mandatory reference information cannot be
preserved, dependent operations must remain
blocked.

#### 4.11.19. Restoration Levels

MAYOMABO must enable users to precisely select
the modifications they intend to reverse.

Seven restoration levels are distinguished.

| Level | Restoration Scope | Purpose |
| --- | --- | --- |
| 1 | Individual Operation | Reverse a specified modification. |
| 2 | Message | Reverse selected modifications affecting a message. |
| 3 | Collective | Reverse selected modifications affecting multiple messages. |
| 4 | Batch | Reverse selected operations associated with a migration batch. |
| 5 | Processing Operation | Reverse selected effects of maintenance or migration. |
| 6 | Structural | Restore a previous organization whenever possible. |
| 7 | Configuration | Restore previous rule or configuration versions. |

These levels describe restoration scopes.

They do not independently establish restoration
feasibility or authorization.

##### Selective Restoration

Users must not be required to reverse an entire
processing operation when only specified
modifications require restoration.

Partial restoration must account for:

- Operation dependencies.
- Current mailbox states.
- Available reference information.
- Applicable authorizations.
- Preservation requirements.
- Restoration conflicts.

Partial restoration must not introduce
inconsistent or unauthorized states.

#### 4.11.20. Differential Restoration

Differential restoration must constitute the
preferred restoration method.

Restoration must not overwrite legitimate
modifications unrelated to the original
operation.

##### Illustrative Restoration Scenario

Initial message classification:

- Amazon.
- Purchases.

Modifications performed by MAYOMABO:

- Add Orders.
- Remove Amazon.

Resulting classification:

- Purchases.
- Orders.

Subsequent modification performed by the user:

- Add To Process.

Current classification:

- Purchases.
- Orders.
- To Process.

##### Restoration Method Comparison

| Method | Resulting Associations |
| --- | --- |
| Complete Initial State Replacement | Amazon, Purchases |
| Differential Restoration | Amazon, Purchases, To Process |

Complete replacement would remove the association
subsequently added by the user.

Differential restoration preserves that unrelated
modification.

##### Differential Restoration Requirements

MAYOMABO must:

- Identify modifications actually performed.
- Verify relevant current states.
- Determine appropriate inverse operations.
- Preserve unrelated modifications.
- Detect contradictory subsequent modifications.
- Verify applicable dependencies.
- Avoid unnecessary inverse operations.
- Apply only authorized restoration operations.
- Verify actual restoration results.

A historical inverse operation must not be
executed blindly when relevant current conditions
have changed.

#### 4.11.21. Restoration Simulation and Authorization

Restoration constitutes a modification operation.

It must remain subject to applicable execution
controls.

A restoration process may include:

1. Selection of modifications to reverse.
2. Verification of relevant current states.
3. Identification of inverse operations.
4. Detection of conflicts and dependencies.
5. Simulation of intended restoration.
6. Verification of applicable authorizations.
7. Execution and result verification.
8. Historical result recording.

Significant or sensitive restorations must undergo
mandatory preliminary simulation.

Simple restorations may use a proportionate
control process when applicable requirements
permit it.

##### Restoration Authorization

Authorization granted for an original operation
must not automatically authorize its restoration.

Restoration must comply with currently applicable:

- Provider permissions.
- Internal authorizations.
- Contextual restrictions.
- Execution authorizations.
- Preservation requirements.
- Simulation requirements.
- Operational limits.

An emergency stop, cancellation or failed
migration must not independently trigger
unauthorized restoration.

##### Shared Functional Responsibilities

Restoration must reuse:

- DOM-07 for simulation and planning.
- DOM-08 for authorized remote execution.
- DOM-10 for authorization and supervision.
- DOM-15 for security and confidentiality.

DOM-11 remains responsible for restoration
preparation, historical references and
restoration-specific decisions.

#### 4.11.22. Restoration Conflict Management

Restoration must account for modifications and
events occurring after the original operation.

| Situation | Expected Behavior |
| --- | --- |
| Inverse Operation Already Performed | Avoid unnecessary repetition. |
| Unrelated Association Added | Preserve the new association. |
| Contradictory User Modification | Identify and present the conflict. |
| Original Category Deleted | Evaluate safe recreation possibilities. |
| Message Inaccessible | Report the restoration limitation. |
| Authorization Revoked | Block affected restoration operations. |
| Message Permanently Deleted by Provider | Report that logical remote restoration is impossible. |
| Initial Information Insufficient | Prevent unreliable restoration. |

##### Conflict Resolution

Users must be capable of resolving restoration
conflicts individually.

Compatible and previously authorized conflict
resolution policies may also be applied.

Such policies must not override:

- Fundamental prohibitions.
- Current authorizations.
- Mandatory preservation requirements.
- Applicable provider limitations.

When a conflict cannot be reliably resolved,
MAYOMABO must favor abstention.

Independent restoration operations may continue
when safe partial restoration remains possible.

##### Restoration Feasibility

Restoration feasibility must account for the
reversibility qualifications defined within
DOM-07.

A previously restorable operation may become
partially restorable or non-restorable following:

- Reference information removal.
- Provider-side message deletion.
- Category removal.
- Authorization changes.
- Conflicting subsequent modifications.
- Changes to provider capabilities.

Restoration feasibility must therefore be
reassessed when necessary.

#### 4.11.23. Logical Restoration and Independent Backups

Logical restoration and independent backups
constitute distinct mechanisms.

| Characteristic | Logical Restoration | Independent Backup |
| --- | --- | --- |
| Purpose | Reverse modifications. | Preserve a copy of data. |
| Content | Recorded states and modifications. | Effectively backed-up information. |
| Storage Volume | Generally limited. | Potentially significant. |
| Provider Dependency | Frequently required. | Depends on backup format and recovery method. |
| Recovery of Permanently Deleted Messages | Not supported by logical restoration alone. | Potentially possible if the messages were successfully backed up. |

MAYOMABO must not present restoration journals
as complete mailbox backups.

##### Independent Backup Assistance

MAYOMABO may assist users with independent
backup preparation before significant
reorganizations.

Such assistance may include:

- Identifying supported backup mechanisms.
- Providing backup preparation guidance.
- Registering backup references.
- Verifying backup presence.
- Determining backup age.
- Identifying declared or verifiable backup scope.
- Performing supported integrity checks.
- Presenting backup verification limitations.

##### Backup Verification Boundaries

Backup presence does not establish backup
completeness.

Archive integrity does not independently establish
that every required message has been preserved.

Successful integrity verification does not
independently establish that the backup can be
fully restored.

MAYOMABO must distinguish:

- Declared backup information.
- Observed backup properties.
- Verified integrity information.
- Verified recovery capabilities.
- Unverified assumptions.

Independent backup assistance does not impose
the development of a complete backup engine.

#### 4.11.24. Historical Information Integrity

Historical information must constitute a
reliable source of operational evidence.

MAYOMABO must:

- Prevent unauthorized or silent modification
  of recorded events.
- Preserve original events when corrections
  are recorded.
- Identify significant logging interruptions.
- Identify historical information gaps.
- Detect alterations whenever technically possible.
- Restrict access to sensitive historical information.
- Block operations when mandatory traceability
  or restoration information cannot be preserved.

##### Historical Corrections

Correcting a historical record must not silently
replace the original event.

A correction must remain associated with the
original record and identify its origin and
purpose.

##### Restoration History Preservation

Restoring an operation must not erase the
historical record of that operation.

The original operation and its restoration
must remain distinguishable.

Restoration must generate its own applicable
traceability records.

##### Integrity and Authorized Retention

Historical integrity protection must not be
interpreted as an unconditional prohibition
against authorized information removal.

Applicable retention policies and legal
obligations remain effective.

The application must distinguish authorized
historical removal from unauthorized alteration.

#### 4.11.25. Confidentiality and Retention

Traceability must not become an additional
source of personal information exposure.

| Information | Retention Policy |
| --- | --- |
| Operation Identifiers | Retain according to the applicable policy. |
| Dates and Results | Retain according to the applicable policy. |
| Classification Modifications | Retain as necessary for authorized traceability and restoration. |
| Message Subjects | Limited and configurable retention when authorized. |
| Message Bodies | Not logged by default. |
| Attachment Contents | Not logged by default. |
| Passwords and Access Tokens | Never logged. |
| Data Transmitted to AI Engines | Record relevant processing information without systematic content duplication. |

##### Retention Configuration

Users must be capable of configuring appropriate
retention periods for:

- Activity history.
- Decision history.
- Audit and security history.
- Technical diagnostic information.
- Restoration reference states.

Retention configuration must remain subject to
applicable confidentiality requirements and
legal obligations.

##### Historical Information Purge

Before purging historical information or reference
states, MAYOMABO must identify foreseeable
consequences whenever possible.

These consequences may include:

- Loss of operation detail.
- Reduced historical reconstruction capabilities.
- Loss of verification references.
- Reduced restoration feasibility.
- Complete loss of specific restoration possibilities.

Users must receive appropriate information
before consequential user-initiated purges.

Automatic retention policies must disclose their
foreseeable consequences when configured.

After authorized removal, restoration qualifications
must reflect the information that remains available.

Historical removal must not independently modify
the remote mailbox.

#### 4.11.26. Centralized History and Restoration Center

MAYOMABO must provide a centralized functional
space for consulting historical information and
preparing restoration operations.

Users must be capable of:

- Consulting significant historical events.
- Inspecting individual operations.
- Understanding decision origins.
- Exploring associated authorizations.
- Identifying applicable rules and architecture versions.
- Consulting verification results.
- Searching and filtering authorized historical information.
- Identifying potentially restorable operations.
- Inspecting restoration limitations.
- Initiating restoration preparation.
- Exporting authorized historical information.

##### Illustrative History Summary

| Indicator | Value |
| --- | ---: |
| Significant Events Today | 6 |
| Events With Potential Restoration Possibilities | 4 |

These values are fictional.

Potential restoration availability must not be
presented as verified restoration feasibility.

Current states, dependencies and authorizations
must be evaluated before restoration execution.

##### Historical Information Access

History consultation and export must remain
subject to applicable information access and
transmission authorizations.

The history center must not provide access to
information that the user is not authorized
to consult.

#### 4.11.27. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-11.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1004 to FCT-1018 | BSN-027, BSN-033, BSN-034 |
| FCT-1019 to FCT-1028 | BSN-022, BSN-027, BSN-033, BSN-034, BSN-038, BSN-041 |
| FCT-1029 to FCT-1046 | BSN-027, BSN-032, BSN-033, BSN-034, BSN-041 |
| FCT-1047 to FCT-1061 | BSN-009, BSN-022, BSN-026, BSN-032, BSN-034 |
| FCT-1062 to FCT-1073 | BSN-009, BSN-029, BSN-030, BSN-032, BSN-039 |
| FCT-1074 to FCT-1088 | BSN-009, BSN-026, BSN-032, BSN-034, BSN-035 |
| FCT-1089 to FCT-1101 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-032, BSN-034 |
| FCT-1102 to FCT-1115 | BSN-009, BSN-026, BSN-029, BSN-032, BSN-034 |
| FCT-1116 to FCT-1126 | BSN-026, BSN-028, BSN-032, BSN-034, BSN-042 |
| FCT-1127 to FCT-1138 | BSN-022, BSN-026, BSN-027, BSN-032, BSN-033, BSN-034 |
| FCT-1139 to FCT-1153 | BSN-022, BSN-024, BSN-025, BSN-027, BSN-028, BSN-030, BSN-032 |
| FCT-1154 to FCT-1166 | BSN-027, BSN-032, BSN-033, BSN-034, BSN-038, BSN-041, BSN-054 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.11.28. Relationships with Other Functional Domains

Traceability and restoration constitute a
transversal functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides connection and authentication events. |
| DOM-02 | Provides inventory information and relevant mailbox reference states. |
| DOM-03 | Provides audit results, diagnoses and associated historical information. |
| DOM-04 | Provides architecture versions and structural modification events. |
| DOM-05 | Provides rule versions, decisions and rule modification history. |
| DOM-06 | Provides classification decisions, qualifications and corrections. |
| DOM-07 | Provides simulation, planning and reversibility assessment capabilities. |
| DOM-08 | Provides operation execution, verification and differential modification capabilities. |
| DOM-09 | Provides maintenance events and autonomous processing history. |
| DOM-10 | Provides authorization, validation and supervision events. |
| DOM-12 | Provides historical indicators and statistical reporting capabilities. |
| DOM-13 | Provides shared search and exploration capabilities. |
| DOM-14 | Provides configuration and retention policy management mechanisms. |
| DOM-15 | Establishes applicable security, confidentiality and integrity protections. |
| DOM-16 | Provides authorized historical information export and portability mechanisms. |

Other functional domains must reuse shared
traceability mechanisms.

They remain responsible for producing the
domain-specific information required to explain
their decisions and operations.

#### 4.11.29. Scope and Implementation Boundaries

The features identified within DOM-11 describe
the overall target scope of traceability and
restoration.

They do not necessarily belong to the MVP.

The initial release must provide the traceability,
reference state preservation and restoration
capabilities required by its supported operations.

Applicable fundamental protections must not be
deferred solely because advanced historical
exploration or restoration interfaces are
scheduled for later releases.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Event representation.
- Operation identifier representation.
- Event correlation mechanisms.
- Log storage architecture.
- Historical integrity protection mechanisms.
- Reference state representation.
- Reference state storage optimization.
- Default retention periods.
- Historical correction mechanisms.
- Restoration feasibility assessment.
- Differential restoration algorithms.
- Restoration conflict resolution mechanisms.
- Provider-specific restoration capabilities.
- Independent backup assistance procedures.
- Backup integrity verification mechanisms.
- Historical information export formats.
- Historical purge mechanisms.

The applicable requirements and constraints are
defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific logging framework, database
technology, event storage architecture,
cryptographic integrity mechanism, backup format
or restoration implementation.

#### 4.11.30. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Event Collection | FCT-1004 to FCT-1018 | 15 |
| Log Management | FCT-1019 to FCT-1028 | 10 |
| Decision and Operation Traceability | FCT-1029 to FCT-1046 | 18 |
| Reference State Preservation | FCT-1047 to FCT-1061 | 15 |
| Restoration Scope Selection | FCT-1062 to FCT-1073 | 12 |
| Differential Restoration | FCT-1074 to FCT-1088 | 15 |
| Restoration Simulation and Planning | FCT-1089 to FCT-1101 | 13 |
| Restoration Conflict Management | FCT-1102 to FCT-1115 | 14 |
| Independent Backup Assistance | FCT-1116 to FCT-1126 | 11 |
| Historical Information Integrity Protection | FCT-1127 to FCT-1138 | 12 |
| Confidentiality and Retention Policies | FCT-1139 to FCT-1153 | 15 |
| History Consultation, Search and Export | FCT-1154 to FCT-1166 | 13 |
| **Total** | **FCT-1004 to FCT-1166** | **163** |

### 4.12. DOM-12 - Statistics and Reporting

#### 4.12.1. Purpose

Statistics and reporting enable users to understand
their mailboxes, evaluate organizational effectiveness
and assess the benefits provided by MAYOMABO.

This domain must provide meaningful information
supporting informed decisions rather than merely
producing graphical representations.

Its principal objectives are:

- Measuring mailbox characteristics.
- Providing customizable dashboards.
- Supporting multidimensional statistical analysis.
- Identifying sources of mailbox accumulation.
- Comparing organizational states.
- Monitoring long-term organizational evolution.
- Evaluating classification quality.
- Assessing the benefits provided by MAYOMABO.
- Monitoring resource consumption and costs.
- Generating customizable reports.
- Supporting progressive statistical exploration.
- Ensuring statistical reliability and transparency.

Statistical results must remain interpretable,
verifiable whenever possible and proportionate
to the available information.

#### 4.12.2. Indicator Collection and Calculation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1167 | Message Volume Measurement | Determine the number of messages within a specified scope. |
| FCT-1168 | Conversation Volume Measurement | Determine the number of identifiable conversations. |
| FCT-1169 | Attachment Volume Measurement | Determine the number of identifiable attachments. |
| FCT-1170 | Mailbox Storage Measurement | Determine occupied mailbox storage whenever reliable information is available. |
| FCT-1171 | Category Volume Measurement | Determine the number of organizational categories. |
| FCT-1172 | Association Volume Measurement | Determine the number of classification associations. |
| FCT-1173 | Message Status Measurement | Determine message counts according to accessible statuses. |
| FCT-1174 | Unclassified Message Measurement | Determine the number of messages lacking applicable usable classifications. |
| FCT-1175 | Communication Frequency Measurement | Determine communication frequencies within specified populations and periods. |
| FCT-1176 | Processing Activity Measurement | Determine the volume of recorded MAYOMABO operations. |
| FCT-1177 | Indicator Scope Configuration | Define the accounts, elements and periods covered by an indicator. |
| FCT-1178 | Indicator Calculation | Calculate indicators using defined and reproducible methods. |
| FCT-1179 | Indicator Refresh | Update indicators when relevant information becomes available. |
| FCT-1180 | Differential Indicator Update | Update affected indicators without unnecessary complete recalculation. |
| FCT-1181 | Indicator Family Extension | Support additional indicator families without unnecessary restructuring of existing statistical capabilities. |

#### 4.12.3. Dashboards

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1182 | General Mailbox Dashboard | Provide a synthetic overview of mailbox characteristics. |
| FCT-1183 | Account-Specific Dashboard | Present indicators associated with a specified mailbox account. |
| FCT-1184 | Consolidated Dashboard | Present compatible indicators across multiple authorized accounts. |
| FCT-1185 | Organizational Dashboard | Present indicators describing mailbox organization. |
| FCT-1186 | Classification Quality Dashboard | Present available classification quality indicators. |
| FCT-1187 | Processing Activity Dashboard | Present indicators describing MAYOMABO activity. |
| FCT-1188 | Resource Consumption Dashboard | Present available resource and cost indicators. |
| FCT-1189 | Dashboard Indicator Selection | Enable users to select displayed indicators. |
| FCT-1190 | Dashboard Layout Customization | Enable users to customize dashboard organization. |
| FCT-1191 | Dashboard Visualization Selection | Select appropriate supported representations for statistical information. |
| FCT-1192 | Dashboard Period Selection | Select the temporal scope of displayed indicators. |
| FCT-1193 | Dashboard Filtering | Restrict displayed information according to applicable criteria. |
| FCT-1194 | Dashboard Refresh | Refresh dashboard information using available updated indicators. |
| FCT-1195 | Dashboard Configuration Preservation | Preserve user-defined dashboard configurations. |

#### 4.12.4. Multidimensional Statistics

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1196 | Dimension-Based Distribution | Determine message distributions across classification dimensions. |
| FCT-1197 | Category-Based Distribution | Determine message distributions across selected categories. |
| FCT-1198 | Hierarchical Statistical Aggregation | Aggregate compatible indicators across hierarchical category structures. |
| FCT-1199 | Unique Message Counting | Count distinct messages within a specified statistical population. |
| FCT-1200 | Classification Association Counting | Count individual classification associations. |
| FCT-1201 | Category Overlap Measurement | Identify messages belonging to multiple selected categories. |
| FCT-1202 | Hierarchical Double-Counting Prevention | Prevent unintended duplicate message counting during hierarchical aggregation. |
| FCT-1203 | Cross-Dimensional Analysis | Combine compatible criteria originating from multiple classification dimensions. |
| FCT-1204 | Custom Dimension Analysis | Produce statistics using user-defined classification dimensions. |
| FCT-1205 | Unclassified Population Analysis | Identify messages lacking classifications within specified dimensions. |
| FCT-1206 | Multidimensional Distribution Comparison | Compare compatible distributions across dimensions or populations. |
| FCT-1207 | Architecture-Aware Aggregation | Account for applicable architecture versions and category relationships. |
| FCT-1208 | Statistical Counting Method Presentation | Identify whether an indicator represents unique messages, associations or other elements. |

#### 4.12.5. Accumulation Source Analysis

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1209 | Sender Volume Analysis | Determine communication volumes associated with identifiable senders. |
| FCT-1210 | Domain Volume Analysis | Determine communication volumes associated with identifiable sender domains. |
| FCT-1211 | Communication Type Analysis | Determine distributions across identifiable communication types. |
| FCT-1212 | Reception Frequency Analysis | Analyze message reception frequencies. |
| FCT-1213 | Recurring Communication Identification | Identify recurring communication patterns. |
| FCT-1214 | Accumulation Source Ranking | Identify major contributors to mailbox accumulation. |
| FCT-1215 | Communication Concentration Measurement | Determine the proportion of communications associated with selected sources. |
| FCT-1216 | Subscription Accumulation Analysis | Identify accumulation associated with recognizable subscription-based communications. |
| FCT-1217 | Category Accumulation Analysis | Identify organizational categories exhibiting significant accumulation. |
| FCT-1218 | Accumulation Trend Analysis | Monitor changes in accumulation sources over time. |
| FCT-1219 | Accumulation Improvement Opportunity Identification | Identify statistical observations that may justify organizational or rule reassessment. |
| FCT-1220 | Accumulation Interpretation Limitation | Prevent communication volume alone from establishing that a source is undesirable. |

#### 4.12.6. Before-and-After Comparisons

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1221 | Comparison Reference Selection | Select compatible initial and subsequent reference states. |
| FCT-1222 | Mailbox Volume Comparison | Compare message volumes across selected reference states. |
| FCT-1223 | Inbox Volume Comparison | Compare inbox membership counts. |
| FCT-1224 | Classification Coverage Comparison | Compare compatible classification coverage indicators. |
| FCT-1225 | Unclassified Population Comparison | Compare populations lacking usable classifications. |
| FCT-1226 | Organizational Structure Comparison | Compare category counts and organizational characteristics. |
| FCT-1227 | Message Preservation Comparison | Compare relevant message preservation information. |
| FCT-1228 | Absolute Variation Calculation | Calculate absolute differences between compatible indicators. |
| FCT-1229 | Relative Variation Calculation | Calculate relative differences when mathematically meaningful. |
| FCT-1230 | Comparison Scope Verification | Verify whether selected statistical populations are sufficiently comparable. |
| FCT-1231 | Population Change Identification | Identify relevant arrivals, removals and other population changes. |
| FCT-1232 | External Modification Consideration | Account for identifiable modifications performed independently of MAYOMABO. |
| FCT-1233 | Benefit Attribution Assessment | Distinguish attributable effects from changes whose causes cannot be established. |
| FCT-1234 | Comparison Limitation Presentation | Explain differences and limitations affecting comparison reliability. |

#### 4.12.7. Longitudinal Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1235 | Historical Indicator Preservation | Preserve selected indicators according to applicable retention policies. |
| FCT-1236 | Historical Statistical Consultation | Provide access to previously recorded indicators. |
| FCT-1237 | Time Series Construction | Construct chronological series from compatible statistical observations. |
| FCT-1238 | Reception Trend Monitoring | Monitor changes in message reception over time. |
| FCT-1239 | Inbox Evolution Monitoring | Monitor changes in inbox volume over time. |
| FCT-1240 | Classification Coverage Evolution | Monitor changes in classification coverage. |
| FCT-1241 | Organizational Structure Evolution | Monitor changes in organizational characteristics. |
| FCT-1242 | Quality Indicator Evolution | Monitor changes in available classification quality indicators. |
| FCT-1243 | Processing Activity Evolution | Monitor changes in MAYOMABO activity over time. |
| FCT-1244 | Significant Variation Identification | Identify significant changes in selected indicators. |
| FCT-1245 | Historical Event Association | Associate statistical observations with relevant recorded events from DOM-11. |
| FCT-1246 | Longitudinal Period Selection | Select observation periods and compatible temporal aggregation levels. |
| FCT-1247 | Historical Comparability Verification | Identify changes in scope, methodology or available information affecting longitudinal comparisons. |

#### 4.12.8. Classification Quality Evaluation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1248 | Classification Coverage Calculation | Determine the proportion of messages receiving usable classifications. |
| FCT-1249 | Classification Accuracy Calculation | Determine observed correctness among classifications evaluated against a reliable reference. |
| FCT-1250 | Classification Precision Calculation | Determine the proportion of proposed associations that are correct within an evaluated scope. |
| FCT-1251 | Classification Recall Calculation | Determine the proportion of expected associations effectively identified within an evaluated scope. |
| FCT-1252 | Classification Abstention Rate Calculation | Determine the proportion of messages for which processing resulted in abstention. |
| FCT-1253 | Classification Correction Rate Calculation | Determine the frequency of identifiable user corrections. |
| FCT-1254 | Classification Conflict Rate Calculation | Determine the frequency of incompatible classification results. |
| FCT-1255 | Technical Error Rate Calculation | Determine the frequency of processing operations encountering technical failures. |
| FCT-1256 | Classification Reliability Distribution | Present available reliability qualifications across classification results. |
| FCT-1257 | Evaluation Population Identification | Identify the classifications and reference information used during quality evaluation. |
| FCT-1258 | Evaluation Coverage Calculation | Determine the proportion of relevant classifications actually evaluated. |
| FCT-1259 | Unevaluated Classification Identification | Distinguish evaluated classifications from classifications whose correctness remains unverified. |
| FCT-1260 | Quality Indicator Comparison | Compare quality indicators across compatible processing methods or versions. |
| FCT-1261 | Quality Regression Identification | Identify observed deterioration in compatible quality measurements. |
| FCT-1262 | Quality Indicator Limitation Presentation | Explain sampling limitations, reference quality and other factors affecting quality measurements. |
| FCT-1263 | Unsupported Accuracy Claim Prevention | Prevent coverage, reliability or absence of corrections from being presented as verified accuracy. |

#### 4.12.9. Benefit Evaluation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1264 | Measured Benefit Identification | Identify benefits supported by directly observed information. |
| FCT-1265 | Automated Operation Volume Measurement | Determine the number of relevant automated operations performed. |
| FCT-1266 | Organizational Improvement Measurement | Measure observable changes in compatible organizational indicators. |
| FCT-1267 | Manual Workload Estimation | Estimate the manual effort potentially associated with selected operations. |
| FCT-1268 | Manual Operation Duration Configuration | Define assumptions concerning the duration of equivalent manual operations. |
| FCT-1269 | Gross Time Saving Estimation | Estimate potentially avoided manual processing time. |
| FCT-1270 | Verification Effort Consideration | Account for time spent reviewing automated processing results. |
| FCT-1271 | Correction Effort Consideration | Account for identifiable effort required to correct processing results. |
| FCT-1272 | Net Time Saving Estimation | Estimate net time savings using explicitly identified assumptions and costs. |
| FCT-1273 | User Satisfaction Recording | Record optional user-declared satisfaction information. |
| FCT-1274 | Perceived Workload Recording | Record optional user-declared changes in perceived mailbox management workload. |
| FCT-1275 | Benefit Assumption Presentation | Present assumptions underlying estimated benefits. |
| FCT-1276 | Benefit Qualification | Distinguish measured, estimated and user-declared benefits. |
| FCT-1277 | Unsupported Benefit Attribution Prevention | Prevent unsupported attribution of organizational improvements to MAYOMABO. |

#### 4.12.10. Resource and Cost Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1278 | Processor Consumption Measurement | Measure available processor usage indicators. |
| FCT-1279 | Processing Duration Measurement | Measure processing durations within defined scopes. |
| FCT-1280 | Memory Consumption Measurement | Measure available average and maximum memory consumption. |
| FCT-1281 | Hardware Accelerator Consumption Measurement | Measure available GPU or other accelerator usage indicators. |
| FCT-1282 | Video Memory Consumption Measurement | Measure available video memory consumption indicators. |
| FCT-1283 | Local Storage Consumption Measurement | Determine storage occupied by relevant local information. |
| FCT-1284 | Network Consumption Measurement | Measure transferred data volumes whenever supported. |
| FCT-1285 | Provider Request Measurement | Determine the number of identifiable provider requests. |
| FCT-1286 | Provider Limitation Monitoring | Record measurable provider rate limitations and related events. |
| FCT-1287 | AI Processing Volume Measurement | Determine the number of identifiable artificial intelligence processing operations. |
| FCT-1288 | AI Token Consumption Measurement | Measure token consumption whenever supported and available. |
| FCT-1289 | External Service Cost Measurement | Record available actual external service costs. |
| FCT-1290 | External Service Cost Estimation | Estimate costs using explicitly identified pricing information and assumptions. |
| FCT-1291 | Resource Consumption Aggregation | Aggregate compatible resource indicators across selected operations and periods. |
| FCT-1292 | Resource and Cost Qualification | Distinguish measured, estimated and unavailable resource or cost information. |

#### 4.12.11. Report Generation and Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1293 | General Mailbox Report | Generate reports describing overall mailbox characteristics. |
| FCT-1294 | Audit and Diagnosis Report | Generate reports based on audit observations and diagnoses. |
| FCT-1295 | Simulation and Scenario Report | Generate reports describing simulations and scenario comparisons. |
| FCT-1296 | Migration and Reorganization Report | Generate reports describing migration operations and verified results. |
| FCT-1297 | Periodic Maintenance Report | Generate reports describing maintenance activity. |
| FCT-1298 | Classification Quality Report | Generate reports describing available classification quality measurements. |
| FCT-1299 | Activity and Security Report | Generate authorized reports concerning application activity and security events. |
| FCT-1300 | Resource and Cost Report | Generate reports describing resource consumption and costs. |
| FCT-1301 | Benefit and Evolution Report | Generate reports describing organizational evolution and evaluated benefits. |
| FCT-1302 | Custom Report Creation | Define reports using user-selected information and indicators. |
| FCT-1303 | Report Scope Configuration | Define the accounts, populations and periods covered by a report. |
| FCT-1304 | Report Content Configuration | Select indicators, representations and explanatory information included in a report. |
| FCT-1305 | On-Demand Report Generation | Generate reports following an explicit user request. |
| FCT-1306 | Periodic Report Generation | Generate reports according to configured schedules and available execution conditions. |
| FCT-1307 | Report Configuration Preservation | Preserve reusable report configurations. |
| FCT-1308 | Report History Preservation | Preserve generated reports according to applicable retention policies. |
| FCT-1309 | Report Consultation | Provide access to authorized generated reports. |
| FCT-1310 | Report Comparison | Compare reports containing sufficiently compatible information. |
| FCT-1311 | Report Export | Export authorized reports using supported representations. |
| FCT-1312 | Report Retention Management | Apply configured report retention and authorized removal policies. |

#### 4.12.12. Statistical Data Exploration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1313 | Indicator Detail Exploration | Enable inspection of information underlying a statistical indicator. |
| FCT-1314 | Category Drill-Down | Explore statistical populations through category relationships. |
| FCT-1315 | Dimension Drill-Down | Explore statistical populations through classification dimensions. |
| FCT-1316 | Correspondent Drill-Down | Explore statistical populations according to identifiable correspondents. |
| FCT-1317 | Temporal Drill-Down | Explore statistical populations using narrower time periods. |
| FCT-1318 | Processing Activity Drill-Down | Explore operations contributing to activity indicators. |
| FCT-1319 | Statistical Population Filtering | Refine statistical populations using compatible criteria. |
| FCT-1320 | Statistical Population Inspection | Consult authorized elements contributing to a statistical result. |
| FCT-1321 | Statistical Exploration Context Preservation | Preserve the scope and filters applied during progressive exploration. |
| FCT-1322 | Statistical Search Integration | Reuse DOM-13 search capabilities to explore underlying information. |
| FCT-1323 | Statistical Exploration Authorization Enforcement | Restrict underlying information access according to applicable authorizations. |

#### 4.12.13. Indicator Qualification and Reliability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1324 | Indicator Definition Presentation | Provide understandable definitions of statistical indicators. |
| FCT-1325 | Indicator Scope Presentation | Identify the accounts and elements covered by an indicator. |
| FCT-1326 | Indicator Period Presentation | Identify the temporal interval associated with an indicator. |
| FCT-1327 | Indicator Refresh Date Presentation | Identify when indicator information was last updated. |
| FCT-1328 | Indicator Source Identification | Identify information sources used during indicator calculation. |
| FCT-1329 | Calculation Method Presentation | Explain the method used to calculate an indicator. |
| FCT-1330 | Indicator Data Coverage Presentation | Identify missing, excluded or inaccessible information affecting an indicator. |
| FCT-1331 | Indicator Result Qualification | Distinguish measured, estimated, extrapolated and declared results. |
| FCT-1332 | Indicator Limitation Presentation | Explain limitations affecting statistical interpretation. |
| FCT-1333 | Unavailable Indicator Management | Explicitly identify indicators whose values cannot be established. |
| FCT-1334 | Stale Indicator Identification | Identify indicators based on potentially outdated information. |
| FCT-1335 | Invalid Calculation Prevention | Prevent unsupported or mathematically undefined statistical calculations. |
| FCT-1336 | Statistical Method Version Identification | Identify calculation method versions when relevant to result interpretation. |
| FCT-1337 | Statistical Consistency Verification | Verify applicable consistency relationships between statistical results. |
| FCT-1338 | Statistical Misrepresentation Prevention | Prevent misleading counting, unsupported extrapolation and artificial improvement of reported results. |

#### 4.12.14. Fundamental Functional Orientations

The following twelve orientations govern statistics
and reporting capabilities.

| ID | Orientation |
| --- | --- |
| STA-O01 | Multiple complementary and extensible indicator families. |
| STA-O02 | Customizable dashboards. |
| STA-O03 | Multidimensional analysis without unintended double counting. |
| STA-O04 | Identification of mailbox accumulation sources. |
| STA-O05 | Before-and-after comparisons using comparable reference information. |
| STA-O06 | Longitudinal monitoring of mailbox organization. |
| STA-O07 | Rigorous classification quality measurement. |
| STA-O08 | Transparent evaluation of measured and estimated benefits. |
| STA-O09 | Resource and cost monitoring. |
| STA-O10 | Customizable, periodic and exportable reports. |
| STA-O11 | Progressive exploration of statistical information. |
| STA-O12 | Transparency of calculation methods, information sources and limitations. |

#### 4.12.15. Statistical Indicator Families

MAYOMABO distinguishes eight principal indicator
families.

| ID | Family | Principal Information |
| --- | --- | --- |
| STA-T01 | Volume | Messages, conversations, attachments and occupied storage. |
| STA-T02 | Organization | Message distributions, categories, associations and unclassified messages. |
| STA-T03 | Communications | Senders, domains, communication frequencies and communication types. |
| STA-T04 | Temporal Evolution | Message reception, accumulation and evolution over time. |
| STA-T05 | Quality | Errors, corrections, uncertainties and classification coverage. |
| STA-T06 | Activity | Manual and automated operations performed by MAYOMABO. |
| STA-T07 | Resources | Processing durations, computing resource consumption and costs. |
| STA-T08 | Benefits | Organizational improvements and reduced management workload. |

These families must remain extensible.

Introducing additional indicators must not require
unnecessary restructuring of existing statistical
capabilities.

##### Indicator Availability

Indicator availability depends on:

- Available inventory information.
- Applicable information access authorizations.
- Provider capabilities.
- Recorded operation history.
- Available evaluation references.
- Supported measurement mechanisms.

An unavailable indicator must not be assigned
an arbitrary numerical value.

#### 4.12.16. General Mailbox Dashboard

Users must have access to a synthetic overview
of their mailbox characteristics.

##### Illustrative Dashboard

| Indicator | Value |
| --- | ---: |
| Total Messages | 25,480 |
| Inbox Messages | 2,140 |
| Unread Messages | 384 |
| Categories | 65 |
| Unclassified Messages | 620 |
| Pending Actions | 18 |
| Classification Coverage | Approximately 97.6% |

These values are fictional.

The coverage value assumes that the 620
unclassified messages represent the entire
population lacking usable classifications
within the selected scope.

##### Dashboard Customization

Users must be capable of selecting indicators
according to their requirements.

Dashboard customization may include:

- Displayed indicators.
- Selected accounts.
- Statistical periods.
- Applied filters.
- Supported visualization types.
- Indicator organization.

A beginner and an advanced user may require
different levels of statistical detail.

Dashboard configuration must not modify the
underlying meaning of an indicator.

##### Visualization Boundaries

Statistical visualizations must remain appropriate
to the information represented.

They must not introduce misleading scales,
unsupported comparisons or ambiguous counting.

Accessible alternatives must be provided according
to applicable non-functional requirements.

The functional requirements do not impose
specific chart types or visualization libraries.

#### 4.12.17. Multidimensional Statistical Analysis

MAYOMABO must exploit the classification
dimensions defined within DOM-04.

A message may belong to multiple categories.

Consequently, the number of classification
associations may exceed the number of unique
messages.

##### Illustrative Thematic Distribution

Consider a fictional population of 10,000 messages.

| Category | Associations |
| --- | ---: |
| Purchases and Consumption | 3,200 |
| Digital | 2,400 |
| Administration | 1,800 |
| Education and Career | 1,400 |
| Finance and Insurance | 1,200 |
| Other Topics | 2,000 |
| **Total Associations** | **12,000** |

The 12,000 associations do not represent
12,000 distinct messages.

They represent an aggregate number of category
memberships within a population of 10,000
messages.

##### Counting Distinctions

MAYOMABO must distinguish:

- Unique messages.
- Classification associations.
- Direct category memberships.
- Hierarchically aggregated memberships.
- Overlapping category populations.

A message belonging to multiple child categories
must not be counted repeatedly when calculating
the number of unique messages associated with
their common parent.

##### Hierarchical Aggregation Example

| Category | Message Count |
| --- | ---: |
| Category A | 100 |
| Category B | 80 |
| Messages Belonging to Both Categories | 30 |

The combined unique message population is:

    Unique Messages = 100 + 80 - 30
    Unique Messages = 150

The combined association count is:

    Associations = 100 + 80
    Associations = 180

Both results may be valid.

They represent different statistical concepts.

The applicable counting method must be explicitly
identified.

#### 4.12.18. Accumulation Source Analysis

MAYOMABO must enable users to understand the
sources contributing to mailbox accumulation.

Analysis may include:

- Message volumes by sender.
- Message volumes by domain.
- Reception frequencies.
- Recurring communication patterns.
- Subscription-based communications.
- Category accumulation.
- Communication concentration.
- Evolution of accumulation sources.

##### Illustrative Communication Concentration

| Indicator | Value |
| --- | ---: |
| Messages Received During the Selected Period | 1,000 |
| Messages From the Five Main Senders | 629 |
| Messages From Other Senders | 371 |
| Concentration of the Five Main Senders | 62.9% |

These values are fictional.

Communication concentration may help identify
opportunities for:

- Rule creation.
- Rule reassessment.
- Organizational improvements.
- Review of recurring communications.
- Review of potentially irrelevant subscriptions.

##### Interpretation Boundaries

A high communication volume must not independently
establish that a sender is undesirable.

Frequent communications may be important,
necessary or explicitly requested by the user.

Statistical observations must remain distinct
from semantic conclusions and processing
recommendations.

Accumulation analysis must not independently
authorize archiving, classification changes
or other mailbox modifications.

#### 4.12.19. Before-and-After Comparisons

Users must be capable of evaluating the effects
of reorganizations and maintenance policies.

##### Illustrative Reorganization Comparison

| Indicator | Before | After | Relative Variation |
| --- | ---: | ---: | ---: |
| Inbox Messages | 7,720 | 2,140 | -72.3% |
| Unclassified Messages | 7,581 | 620 | -91.8% |
| Custom Categories | 76 | 65 | -14.5% |
| Total Messages | 25,000 | 25,000 | 0.0% |

These values are fictional and assume sufficiently
comparable reference populations.

They do not represent actual measured MAYOMABO
performance.

##### Comparison Requirements

Comparisons must account for relevant differences
in:

- Selected accounts.
- Statistical populations.
- Observation periods.
- Available information.
- Classification architectures.
- Calculation methods.
- Newly received messages.
- Messages becoming inaccessible.
- External mailbox modifications.

##### Message Preservation

An unchanged total message count does not
independently establish that every original
message has been preserved.

Message preservation conclusions must rely on
appropriate reference information and applicable
verification mechanisms.

##### Benefit Attribution

MAYOMABO must not automatically attribute every
observed improvement to its own interventions.

Changes may originate from:

- User actions.
- Native provider filters.
- Other authorized applications.
- Changes in communication patterns.
- Provider-side processing.

When causal attribution cannot be established,
the application must present the observed
variation without unsupported attribution.

#### 4.12.20. Longitudinal Monitoring

MAYOMABO must enable users to observe organizational
trends over extended periods.

Longitudinal monitoring may include:

- Reception volume evolution.
- Inbox accumulation evolution.
- Classification coverage evolution.
- Category usage evolution.
- Classification quality evolution.
- Processing activity evolution.
- Resource consumption evolution.
- Benefit indicator evolution.

##### Historical Event Association

Significant statistical changes may be associated
with relevant events recorded within DOM-11.

Examples include:

- Completion of a migration.
- Modification of a classification architecture.
- Activation of a rule version.
- Modification of a maintenance policy.
- Suspension of automated processing.

Temporal association must not independently
establish causation.

##### Historical Comparability

Historical comparisons must account for changes
in:

- Indicator definitions.
- Calculation methods.
- Statistical populations.
- Architecture versions.
- Rule versions.
- Information availability.
- Observation frequency.

Missing historical observations must not be
silently represented as zero.

Interpolation or extrapolation, when supported,
must remain explicitly distinguishable from
observed values.

#### 4.12.21. Classification Quality Measurement

Classification quality must be evaluated using
complementary indicators.

| Indicator | Meaning |
| --- | --- |
| Coverage | Proportion of messages receiving usable classifications. |
| Accuracy | Proportion of correct classifications among those evaluated against a reliable reference. |
| Precision | Proportion of proposed associations that are correct within the evaluated scope. |
| Recall | Proportion of expected associations effectively identified within the evaluated scope. |
| Abstention Rate | Proportion of messages for which processing resulted in abstention. |
| Correction Rate | Frequency of identifiable user corrections. |
| Conflict Rate | Frequency of incompatible classification results. |
| Technical Error Rate | Frequency of processing operations encountering technical failures. |

Classification reliability must remain distinct
from observed classification correctness.

A reliability qualification may express the
strength of available evidence supporting a
classification.

It does not independently establish correctness.

##### Illustrative Quality Evaluation

| Indicator | Count |
| --- | ---: |
| Analyzed Messages | 1,000 |
| Classified Messages | 960 |
| Evaluated Classifications | 100 |
| Correct Evaluated Classifications | 92 |
| Incorrect Evaluated Classifications | 8 |
| Unevaluated Classifications | 860 |

In this fictional example, each classified
message corresponds to one classification
decision being considered for evaluation.

Illustrative coverage:

    Coverage = 960 / 1,000
    Coverage = 96%

Illustrative observed accuracy:

    Observed Accuracy = 92 / 100
    Observed Accuracy = 92%

The correctness of the remaining 860
classifications has not been evaluated.

The observed accuracy must not automatically
be generalized to the entire population.

##### Precision and Recall Example

Consider an independently evaluated set of
classification associations.

| Indicator | Count |
| --- | ---: |
| Correctly Proposed Associations | 90 |
| Incorrectly Proposed Associations | 10 |
| Expected Associations Not Identified | 30 |

Illustrative precision:

    Precision = 90 / (90 + 10)
    Precision = 90%

Illustrative recall:

    Recall = 90 / (90 + 30)
    Recall = 75%

Precision and recall describe different
classification quality characteristics.

Increasing coverage or recall must not justify
uncontrolled deterioration of precision.

##### Evaluation Boundaries

The absence of user corrections must not be
interpreted as confirmation of classification
correctness.

A classification may remain uncorrected because:

- The user has not reviewed it.
- The user has not noticed an error.
- The user has not had sufficient time.
- The user does not consider correction necessary.

Evaluation must account for:

- Reference information reliability.
- Evaluation scope.
- Sample selection.
- Sample size.
- Classification method versions.
- Applicable architecture versions.
- Uncertain reference classifications.

Quality measurements must not independently
authorize increased autonomy or additional
operational privileges.

Detailed quality targets and evaluation
requirements are defined in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

#### 4.12.22. Benefit Evaluation

MAYOMABO must enable users to evaluate its
practical usefulness.

Three benefit types are distinguished.

| Type | Description | Examples |
| --- | --- | --- |
| Measured | Benefits supported by directly observed information. | Verified operations, reduced unclassified population. |
| Estimated | Benefits calculated using identified assumptions. | Potential manual processing time saved. |
| Declared | Benefits reported by the user. | Satisfaction, perceived management workload reduction. |

These benefit types must remain distinguishable.

##### Illustrative Time Saving Estimation

| Parameter | Value |
| --- | ---: |
| Automated Operations | 2,000 |
| Estimated Manual Duration per Operation | 20 seconds |
| Verification Time | 10 minutes |

Estimated gross time saving:

    Gross Saving = 2,000 x 20 seconds
    Gross Saving = 40,000 seconds
    Gross Saving = 11 hours, 6 minutes, 40 seconds

Estimated net time saving:

    Net Saving = 40,000 - 600 seconds
    Net Saving = 39,400 seconds
    Net Saving = 10 hours, 56 minutes, 40 seconds

Rounded estimated net saving:

    Approximately 10 hours and 57 minutes

This example assumes that the automated
operations would otherwise have been performed
manually.

It also assumes that verification represents
the only additional management effort within
the selected calculation scope.

Actual time savings have not been measured.

##### Net Benefit Requirements

Benefit estimation should account for relevant
identifiable costs, including:

- User validation effort.
- Verification effort.
- Correction effort.
- Configuration effort.
- Maintenance effort.

Estimated benefits must not be presented as
measured results.

Negative or negligible benefits must remain
reportable.

MAYOMABO must not artificially improve reported
statistics to promote its own usefulness.

#### 4.12.23. Resource Consumption and Cost Statistics

Users must be capable of evaluating available
resource consumption and cost information.

| Resource | Potential Indicators |
| --- | --- |
| Processor | Usage and processing time. |
| Memory | Average and maximum consumption. |
| GPU | Usage and allocated video memory. |
| Storage | Inventory, log and local data storage volumes. |
| Network | Measurable transferred data volumes. |
| Providers | Request counts and encountered limitations. |
| Artificial Intelligence | Analysis counts, token consumption, durations and costs. |

##### Resource Measurement Boundaries

Resource indicators depend on supported
measurement mechanisms.

Unavailable measurements must remain explicitly
identified.

For example, unavailable energy consumption
information must not be interpreted as zero
energy consumption.

##### Cost Qualification

MAYOMABO must distinguish:

- Actual recorded costs.
- Estimated costs.
- Unavailable cost information.

Cost estimates must identify relevant assumptions,
pricing references and calculation scopes.

Resource and cost indicators must not be
interpreted as independent authorizations
to consume additional resources or use
external services.

Applicable limits remain governed by DOM-09,
DOM-10, DOM-14 and the relevant fundamental
requirements.

#### 4.12.24. Report Types

MAYOMABO distinguishes ten report types.

| ID | Report Type |
| --- | --- |
| RPT-01 | General Mailbox Status |
| RPT-02 | Audit and Diagnosis |
| RPT-03 | Simulation and Scenario Comparison |
| RPT-04 | Migration and Reorganization |
| RPT-05 | Periodic Maintenance |
| RPT-06 | Classification Quality |
| RPT-07 | Activity and Security |
| RPT-08 | Resources and Costs |
| RPT-09 | Benefits and Evolution |
| RPT-10 | Custom Report |

##### Report Configuration

Users must be capable of defining:

- Report type.
- Applicable accounts.
- Statistical populations.
- Observation periods.
- Included indicators.
- Included explanatory information.
- Supported representations.
- Generation frequency.
- Applicable retention conditions.

Reports may be generated on demand or
periodically.

Periodic generation remains subject to
available execution conditions and applicable
authorizations.

##### Report Preservation and Comparison

Generated reports may be preserved according
to applicable retention policies.

A preserved report must remain distinguishable
from a newly generated report using updated
information.

Report comparison must account for differences
in scope, calculation methods and available
information.

##### Report Export

Reports must support authorized export through
the applicable portability mechanisms defined
within DOM-16.

Potential export formats include:

- PDF.
- CSV.
- JSON.
- XLSX.

These formats remain candidates.

Their identification does not constitute a
definitive technical decision or require
support for every listed format in the MVP.

Report export must respect applicable
confidentiality and information transmission
requirements.

#### 4.12.25. Progressive Statistical Exploration

Statistical indicators must not constitute
isolated information.

Users must be capable of exploring the
information underlying an indicator whenever
applicable authorizations permit it.

##### Illustrative Drill-Down

| Exploration Level | Population |
| --- | ---: |
| Complete Mailbox | 25,480 messages |
| Category: Digital | 2,400 messages |
| Subcategory: Computing and Hardware | 850 messages |
| Sender Filter: Amazon | 142 messages |

The user may subsequently inspect the
authorized messages corresponding to the
selected population.

These values are fictional.

##### Exploration Capabilities

Progressive statistical exploration may combine:

- Classification dimensions.
- Categories and subcategories.
- Correspondents.
- Communication types.
- Message statuses.
- Temporal criteria.
- Processing results.

Applied filters and statistical scopes must
remain identifiable throughout exploration.

##### Authorization Boundaries

Access to an aggregated indicator must not
independently authorize access to every
underlying element.

Statistical exploration must respect applicable
information access and confidentiality
restrictions.

Search and exploration mechanisms must reuse
the capabilities defined within DOM-13.

#### 4.12.26. Statistical Reliability and Transparency

Each statistical indicator must be accompanied
by sufficient information to support correct
interpretation.

| Information | Purpose |
| --- | --- |
| Definition | Explain what the indicator represents. |
| Scope | Identify the accounts and elements concerned. |
| Period | Identify the observation interval. |
| Refresh Date | Identify information freshness. |
| Source | Identify the origin of underlying information. |
| Calculation Method | Explain how the result is obtained. |
| Data Coverage | Identify missing or excluded information. |
| Result Nature | Distinguish measurement, estimation, extrapolation and declaration. |
| Limitations | Prevent unsupported interpretations. |

##### Unavailable Information

MAYOMABO must distinguish:

- A measured value of zero.
- An unavailable value.
- An incomplete measurement.
- An undefined calculation.
- An outdated measurement.

For example:

| Indicator | Result | Interpretation |
| --- | --- | --- |
| Messages Moved to Trash | 0 | No such operations were identified within the measured scope. |
| Energy Consumption | Unavailable | No reliable energy measurement is available. |
| Classification Accuracy | Not Evaluated | No suitable correctness evaluation has been performed. |
| Relative Variation | Undefined | The selected calculation cannot produce a meaningful result. |

An unavailable value must never be replaced
with zero solely to simplify statistical
representation.

##### Calculation Reliability

Statistical calculations must account for:

- Applicable counting units.
- Compatible populations.
- Valid denominators.
- Missing information.
- Duplicate elements.
- Relevant calculation method versions.
- Appropriate numerical precision.

Undefined calculations must remain explicitly
identified.

##### Statistical Integrity

MAYOMABO must not:

- Conceal unfavorable results.
- Artificially inflate reported benefits.
- Present estimates as measured facts.
- Present coverage as verified accuracy.
- Generalize evaluation results without sufficient evidence.
- Attribute unrelated improvements to its own operations.
- Conceal relevant statistical limitations.

Statistical information must remain consistent
with the transparency and quality requirements
defined in the
[Business Rules](06-business-rules.md)
document.

#### 4.12.27. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-12.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1167 to FCT-1181 | BSN-044, BSN-045, BSN-047, BSN-050 |
| FCT-1182 to FCT-1195 | BSN-038, BSN-039, BSN-042, BSN-044, BSN-045, BSN-050 |
| FCT-1196 to FCT-1208 | BSN-008, BSN-036, BSN-044, BSN-045, BSN-047 |
| FCT-1209 to FCT-1220 | BSN-003, BSN-019, BSN-020, BSN-045, BSN-046, BSN-047 |
| FCT-1221 to FCT-1234 | BSN-026, BSN-034, BSN-047, BSN-048, BSN-049 |
| FCT-1235 to FCT-1247 | BSN-020, BSN-033, BSN-047, BSN-048, BSN-050 |
| FCT-1248 to FCT-1263 | BSN-010, BSN-034, BSN-035, BSN-041, BSN-047, BSN-049 |
| FCT-1264 to FCT-1277 | BSN-016, BSN-017, BSN-020, BSN-049, BSN-050 |
| FCT-1278 to FCT-1292 | BSN-021, BSN-027, BSN-030, BSN-039, BSN-049 |
| FCT-1293 to FCT-1312 | BSN-027, BSN-033, BSN-034, BSN-044, BSN-048, BSN-049, BSN-050, BSN-054 |
| FCT-1313 to FCT-1323 | BSN-012, BSN-013, BSN-014, BSN-024, BSN-044, BSN-045 |
| FCT-1324 to FCT-1338 | BSN-027, BSN-034, BSN-041, BSN-044, BSN-047, BSN-048, BSN-049 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.12.28. Relationships with Other Functional Domains

Statistics and reporting constitute a transversal
functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information and applicable provider capabilities. |
| DOM-02 | Provides inventory information, mailbox populations and synchronization references. |
| DOM-03 | Provides audit observations, diagnoses and organizational analysis results. |
| DOM-04 | Provides classification dimensions, category relationships and architecture versions. |
| DOM-05 | Provides rule evaluation information and rule quality observations. |
| DOM-06 | Provides classification results, uncertainty qualifications, corrections and evaluation information. |
| DOM-07 | Provides simulation results and scenario comparison information. |
| DOM-08 | Provides migration activity, operation results and verification information. |
| DOM-09 | Provides maintenance activity, degradation observations and resource consumption information. |
| DOM-10 | Provides authorization, supervision and intervention information. |
| DOM-11 | Provides historical events, reference states and operation traceability. |
| DOM-13 | Provides shared search and progressive exploration capabilities. |
| DOM-14 | Provides dashboard, report and statistical configuration mechanisms. |
| DOM-15 | Establishes applicable confidentiality, integrity and information access protections. |
| DOM-16 | Provides authorized report export and portability mechanisms. |

DOM-12 must reuse information produced by other
functional domains.

It must not unnecessarily duplicate inventory,
classification, execution or historical
information collection mechanisms.

Statistical aggregation must remain distinct
from the production of domain-specific
operational decisions.

#### 4.12.29. Scope and Implementation Boundaries

The features identified within DOM-12 describe
the overall target scope of statistics and
reporting.

They do not necessarily belong to the MVP.

The initial release must provide the statistical
indicators and reporting capabilities necessary
to understand the mailbox and evaluate its
supported reorganization operations.

Advanced customization, consolidated multi-account
statistics and extended quality evaluation
capabilities remain subject to applicable
roadmap priorities.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Definitive indicator calculation specifications.
- Statistical population representation.
- Indicator aggregation mechanisms.
- Statistical refresh frequencies.
- Historical indicator storage.
- Default dashboard configurations.
- Dashboard visualization mechanisms.
- Multidimensional aggregation mechanisms.
- Quality evaluation methodologies.
- Evaluation sampling strategies.
- Benefit estimation assumptions.
- Resource measurement mechanisms.
- External service cost calculation.
- Report generation mechanisms.
- Supported report export formats.
- Statistical exploration mechanisms.
- Default statistical retention periods.
- Report retention policies.

The applicable requirements and constraints are
defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific visualization library,
statistical engine, analytical database,
reporting framework, export library or
technical data representation.

#### 4.12.30. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Indicator Collection and Calculation | FCT-1167 to FCT-1181 | 15 |
| Dashboards | FCT-1182 to FCT-1195 | 14 |
| Multidimensional Statistics | FCT-1196 to FCT-1208 | 13 |
| Accumulation Source Analysis | FCT-1209 to FCT-1220 | 12 |
| Before-and-After Comparisons | FCT-1221 to FCT-1234 | 14 |
| Longitudinal Monitoring | FCT-1235 to FCT-1247 | 13 |
| Classification Quality Evaluation | FCT-1248 to FCT-1263 | 16 |
| Benefit Evaluation | FCT-1264 to FCT-1277 | 14 |
| Resource and Cost Monitoring | FCT-1278 to FCT-1292 | 15 |
| Report Generation and Management | FCT-1293 to FCT-1312 | 20 |
| Statistical Data Exploration | FCT-1313 to FCT-1323 | 11 |
| Indicator Qualification and Reliability | FCT-1324 to FCT-1338 | 15 |
| **Total** | **FCT-1167 to FCT-1338** | **172** |

### 4.13. DOM-13 - Search and Exploration

#### 4.13.1. Purpose

Search and exploration enable users to exploit the
structured knowledge progressively acquired by
MAYOMABO.

These capabilities must extend beyond classification
and mailbox reorganization.

Users must be able to retrieve messages, documents,
information and historical events while exploring
their mailboxes through complementary perspectives.

The principal objectives of this domain are:

- Providing complementary search methods.
- Supporting advanced multi-criteria searches.
- Interpreting natural language requests.
- Searching across multiple element types.
- Searching authorized attachment information.
- Supporting multidimensional exploration.
- Providing saved searches and dynamic views.
- Supporting configurable result ordering.
- Enabling contextual and relational navigation.
- Combining local and remote information sources.
- Maintaining appropriate search indexes.
- Preserving mailbox information during searches.
- Reusing search results across functional domains.
- Communicating search coverage and limitations.

Search and exploration must remain subject to
applicable information access, confidentiality
and processing authorizations.

#### 4.13.2. Search Modes and Engines

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1339 | Textual Search | Search authorized information using words and expressions. |
| FCT-1340 | Structured Search | Search elements according to explicitly defined criteria. |
| FCT-1341 | Semantic Search | Identify potentially relevant elements according to their meaning. |
| FCT-1342 | Hybrid Search | Combine compatible textual, structured and semantic search methods. |
| FCT-1343 | Natural Language Search | Interpret freely formulated user search requests. |
| FCT-1344 | Similarity Search | Identify elements sharing relevant characteristics with reference elements. |
| FCT-1345 | Search Mode Selection | Enable users to select an appropriate search mode. |
| FCT-1346 | Search Mode Combination | Combine compatible search modes within a single search. |
| FCT-1347 | Search Capability Identification | Identify search capabilities available within the current environment. |
| FCT-1348 | Search Engine Selection | Select compatible and authorized search mechanisms. |
| FCT-1349 | AI-Independent Search | Preserve textual and structured search capabilities without artificial intelligence. |
| FCT-1350 | Search Mode Limitation Presentation | Explain unavailable or restricted search capabilities. |

#### 4.13.3. Multi-Criteria Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1351 | Sender Search | Search messages according to identifiable senders. |
| FCT-1352 | Recipient Search | Search messages according to accessible recipient information. |
| FCT-1353 | Domain Search | Search messages according to identifiable correspondent domains. |
| FCT-1354 | Subject Search | Search authorized message subject information. |
| FCT-1355 | Message Content Search | Search message body information when explicitly authorized. |
| FCT-1356 | Date-Based Search | Search elements according to relevant dates. |
| FCT-1357 | Period-Based Search | Search elements within specified temporal intervals. |
| FCT-1358 | Category-Based Search | Search messages according to classification associations. |
| FCT-1359 | Dimension-Based Search | Search elements according to classification dimensions. |
| FCT-1360 | Message Status Search | Search messages according to accessible message statuses. |
| FCT-1361 | Attachment Presence Search | Search messages according to attachment presence. |
| FCT-1362 | Size-Based Search | Search elements according to available size information. |
| FCT-1363 | Account-Based Search | Restrict searches to specified authorized accounts. |
| FCT-1364 | Conjunctive Search Conditions | Combine search conditions using logical AND operations. |
| FCT-1365 | Disjunctive Search Conditions | Combine search conditions using logical OR operations. |
| FCT-1366 | Negative Search Conditions | Exclude elements using logical NOT operations. |
| FCT-1367 | Nested Search Conditions | Support nested groups of compatible search conditions. |
| FCT-1368 | Search Criteria Modification | Enable modification of existing search criteria. |
| FCT-1369 | Search Criteria Reset | Enable removal of configured search criteria. |
| FCT-1370 | Search Criteria Validation | Identify invalid, incompatible or unsupported search conditions. |

#### 4.13.4. Natural Language Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1371 | Natural Language Request Input | Accept freely formulated search requests. |
| FCT-1372 | Search Intent Interpretation | Identify the information potentially requested by the user. |
| FCT-1373 | Search Criteria Extraction | Extract identifiable search criteria from natural language requests. |
| FCT-1374 | Temporal Expression Interpretation | Interpret relative and explicit temporal expressions. |
| FCT-1375 | Contextual Expression Interpretation | Interpret contextual references using authorized information. |
| FCT-1376 | Search Interpretation Presentation | Present the application's interpretation of a natural language request. |
| FCT-1377 | Search Interpretation Correction | Enable users to correct interpreted search criteria. |
| FCT-1378 | Search Ambiguity Detection | Identify significant ambiguities affecting search interpretation. |
| FCT-1379 | Search Clarification Request | Request clarification when ambiguity prevents reliable interpretation. |
| FCT-1380 | Alternative Search Interpretation Presentation | Present plausible alternative interpretations when appropriate. |
| FCT-1381 | Natural Language Search Translation | Translate interpreted requests into compatible search conditions. |
| FCT-1382 | Unsupported Search Intent Identification | Identify requests that cannot be reliably translated into supported searches. |
| FCT-1383 | Natural Language Search Authorization Enforcement | Restrict interpreted searches to authorized information and processing mechanisms. |

#### 4.13.5. Cross-Domain Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1384 | Message Search | Retrieve messages matching specified criteria. |
| FCT-1385 | Conversation Search | Retrieve identifiable conversations matching specified criteria. |
| FCT-1386 | Attachment Search | Retrieve attachment references matching authorized search criteria. |
| FCT-1387 | Correspondent Search | Retrieve identifiable correspondents matching specified criteria. |
| FCT-1388 | Category Search | Retrieve organizational categories matching specified criteria. |
| FCT-1389 | Architecture Search | Retrieve classification architectures and accessible versions. |
| FCT-1390 | Rule Search | Retrieve rules and accessible rule versions. |
| FCT-1391 | Classification Search | Retrieve classification decisions and associated information. |
| FCT-1392 | Operation and Event Search | Retrieve authorized operations and historical events. |
| FCT-1393 | Simulation and Plan Search | Retrieve accessible simulations and execution plans. |
| FCT-1394 | Report Search | Retrieve accessible reports. |
| FCT-1395 | Authorization Search | Retrieve authorized information concerning permissions and authorization history. |
| FCT-1396 | Global Search | Search across multiple supported element types. |
| FCT-1397 | Search Element Type Selection | Restrict searches to specified element types. |
| FCT-1398 | Search Result Type Identification | Identify the nature of each returned element. |
| FCT-1399 | Cross-Domain Search Authorization Enforcement | Apply information access restrictions independently to each searchable element type. |

#### 4.13.6. Attachment Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1400 | Attachment Presence Identification | Identify messages containing attachments. |
| FCT-1401 | Attachment Count Search | Search messages according to identifiable attachment counts. |
| FCT-1402 | Attachment Name Search | Search authorized attachment names. |
| FCT-1403 | Attachment Extension Search | Search attachments according to identifiable file extensions. |
| FCT-1404 | Attachment Format Search | Search attachments according to identifiable document formats. |
| FCT-1405 | Attachment Size Search | Search attachments according to available size information. |
| FCT-1406 | Attachment Text Extraction | Extract searchable text from supported and authorized documents. |
| FCT-1407 | Attachment Text Search | Search authorized text extracted from compatible attachments. |
| FCT-1408 | Attachment Semantic Search | Search supported attachment information according to its meaning. |
| FCT-1409 | Optical Character Recognition Search | Search text recognized within supported and authorized image-based documents. |
| FCT-1410 | Attachment Search Depth Selection | Select an appropriate authorized attachment search depth. |
| FCT-1411 | Attachment Format Compatibility Identification | Identify attachment formats supported by available analysis mechanisms. |
| FCT-1412 | Attachment Analysis Failure Identification | Identify attachments whose analysis could not be completed. |
| FCT-1413 | Attachment Search Coverage Presentation | Identify attachments excluded from content-based searches. |
| FCT-1414 | Attachment Search Authorization Enforcement | Verify applicable access and processing authorizations before attachment analysis. |
| FCT-1415 | Attachment Execution Prevention | Prevent attachment execution during search and analysis. |
| FCT-1416 | Attachment External Resource Protection | Prevent unauthorized external resource loading during attachment processing. |

#### 4.13.7. Multidimensional Exploration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1417 | Category Exploration | Explore messages associated with selected categories. |
| FCT-1418 | Hierarchical Exploration | Navigate through applicable category hierarchies. |
| FCT-1419 | Thematic Exploration | Explore messages according to thematic classifications. |
| FCT-1420 | Functional Exploration | Explore messages according to functional classifications. |
| FCT-1421 | Operational Exploration | Explore messages according to operational classifications. |
| FCT-1422 | Contextual Exploration | Explore messages according to identifiable contextual classifications. |
| FCT-1423 | Temporal Exploration | Explore elements according to relevant periods. |
| FCT-1424 | Custom Dimension Exploration | Explore elements using user-defined classification dimensions. |
| FCT-1425 | Cross-Dimensional Filtering | Combine exploration criteria across multiple dimensions. |
| FCT-1426 | Exploration Population Refinement | Progressively restrict the explored population. |
| FCT-1427 | Exploration Context Preservation | Preserve applicable criteria during progressive exploration. |
| FCT-1428 | Exploration Summary Presentation | Present relevant statistics describing the current exploration population. |
| FCT-1429 | Overlapping Population Identification | Identify overlapping categories and populations during exploration. |
| FCT-1430 | Statistical Exploration Integration | Reuse applicable statistical information and drill-down capabilities from DOM-12. |

#### 4.13.8. Saved Searches and Dynamic Views

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1431 | Search Preservation | Preserve reusable search criteria. |
| FCT-1432 | Saved Search Naming | Assign identifiable names to saved searches. |
| FCT-1433 | Saved Search Consultation | Provide access to previously saved searches. |
| FCT-1434 | Saved Search Execution | Execute a previously saved search using current applicable information. |
| FCT-1435 | Saved Search Modification | Modify preserved search criteria. |
| FCT-1436 | Saved Search Duplication | Create a reusable copy of an existing saved search. |
| FCT-1437 | Saved Search Removal | Remove a saved search without modifying matching mailbox elements. |
| FCT-1438 | Relative Temporal Criteria Preservation | Preserve reusable temporal criteria whose effective periods evolve over time. |
| FCT-1439 | Dynamic View Creation | Create a view representing elements matching preserved criteria. |
| FCT-1440 | Dynamic View Configuration | Configure the criteria and presentation of a dynamic view. |
| FCT-1441 | Dynamic View Refresh | Update dynamic view results according to available current information. |
| FCT-1442 | Dynamic View Consultation | Provide access to elements matching dynamic view criteria. |
| FCT-1443 | Dynamic View Modification | Modify an existing dynamic view. |
| FCT-1444 | Dynamic View Removal | Remove a dynamic view without modifying its previously matching elements. |
| FCT-1445 | Dynamic View Freshness Presentation | Identify the reference state or refresh date of a dynamic view. |
| FCT-1446 | Remote Category and Dynamic View Distinction | Distinguish remotely persisted associations from dynamically calculated memberships. |

#### 4.13.9. Result Ordering and Relevance

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1447 | Chronological Result Ordering | Order results according to relevant dates. |
| FCT-1448 | Relevance-Based Result Ordering | Order results according to their estimated correspondence with search criteria. |
| FCT-1449 | Alphabetical Result Ordering | Order results according to applicable textual properties. |
| FCT-1450 | Importance-Based Result Ordering | Order results according to available configured importance criteria. |
| FCT-1451 | Reliability-Based Result Ordering | Order results according to available reliability qualifications. |
| FCT-1452 | Size-Based Result Ordering | Order results according to available size information. |
| FCT-1453 | Custom Result Ordering | Combine multiple compatible ordering criteria. |
| FCT-1454 | Ordering Direction Selection | Select ascending or descending ordering where applicable. |
| FCT-1455 | Result Relevance Evaluation | Evaluate correspondence between returned elements and applicable search criteria. |
| FCT-1456 | Result Relevance Explanation | Present available information explaining result relevance. |
| FCT-1457 | Relevance and Classification Reliability Distinction | Distinguish search relevance from classification reliability and correctness. |
| FCT-1458 | Ordering Limitation Presentation | Identify unavailable information affecting result ordering. |

#### 4.13.10. Contextual and Relational Navigation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1459 | Related Conversation Navigation | Navigate from a message to its identifiable conversation. |
| FCT-1460 | Related Correspondent Navigation | Explore communications associated with identifiable correspondents. |
| FCT-1461 | Related Category Navigation | Explore categories associated with selected elements. |
| FCT-1462 | Related Attachment Navigation | Explore accessible attachments associated with selected messages. |
| FCT-1463 | Related Classification Navigation | Explore classification decisions associated with selected messages. |
| FCT-1464 | Related Rule Navigation | Explore identifiable rules associated with classification decisions. |
| FCT-1465 | Related Operation Navigation | Explore historical operations associated with selected elements. |
| FCT-1466 | Similar Element Exploration | Explore elements presenting relevant similarities. |
| FCT-1467 | Contextual Relationship Identification | Identify relationships supported by available authorized information. |
| FCT-1468 | Inferred Relationship Qualification | Distinguish inferred relationships from established relationships. |
| FCT-1469 | Relationship Justification Presentation | Present available evidence supporting identified relationships. |
| FCT-1470 | Relational Navigation Context Preservation | Preserve relevant navigation context during relational exploration. |
| FCT-1471 | Relational Access Authorization Enforcement | Verify applicable information access restrictions during relational navigation. |

#### 4.13.11. Local and Remote Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1472 | Local Inventory Search | Search information available within authorized local inventories. |
| FCT-1473 | Remote Mailbox Search | Search information through supported mailbox provider capabilities. |
| FCT-1474 | Hybrid Information Source Search | Combine compatible local and remote search results. |
| FCT-1475 | Offline Search | Search locally available information without a remote connection. |
| FCT-1476 | Search Source Selection | Enable selection of compatible information sources. |
| FCT-1477 | Search Source Availability Verification | Determine whether intended information sources are accessible. |
| FCT-1478 | Search Source Capability Verification | Identify criteria supported by available information sources. |
| FCT-1479 | Provider Search Translation | Translate compatible search criteria into supported provider search mechanisms. |
| FCT-1480 | Cross-Source Result Reconciliation | Reconcile compatible results originating from different sources. |
| FCT-1481 | Duplicate Search Result Prevention | Prevent unintended duplication of identical elements across information sources. |
| FCT-1482 | Local and Remote Divergence Identification | Identify relevant discrepancies between local and remote information. |
| FCT-1483 | Search Result Source Identification | Identify the information sources contributing to search results. |
| FCT-1484 | Local Search Freshness Presentation | Identify the reference date of locally searched information. |
| FCT-1485 | Remote Search Limitation Presentation | Explain provider restrictions, connection failures and unsupported criteria. |

#### 4.13.12. Indexing and Information Refresh

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1486 | Selective Information Indexing | Index only information covered by applicable authorizations. |
| FCT-1487 | Search Index Creation | Create appropriate indexes for supported search capabilities. |
| FCT-1488 | Incremental Index Refresh | Preferentially update indexes using newly available or modified information. |
| FCT-1489 | Obsolete Index Entry Removal | Remove index entries that no longer correspond to eligible information. |
| FCT-1490 | Index Coverage Evaluation | Determine the scope of information represented by an index. |
| FCT-1491 | Index Freshness Evaluation | Determine whether indexed information remains sufficiently current. |
| FCT-1492 | Index Inconsistency Detection | Identify discrepancies affecting search index reliability. |
| FCT-1493 | Index Reconstruction | Reconstruct an index when necessary and authorized. |
| FCT-1494 | Index Removal | Enable authorized removal of search indexes. |
| FCT-1495 | Index Authorization Reassessment | Reassess indexed information following relevant authorization changes. |
| FCT-1496 | Derived Information Protection | Apply confidentiality restrictions to indexed and derived information. |
| FCT-1497 | Semantic Representation Protection | Protect semantic representations according to applicable information processing requirements. |
| FCT-1498 | Index Storage Monitoring | Monitor storage occupied by search indexes. |
| FCT-1499 | Index Resource Limitation | Respect applicable resource and storage limits during indexing. |
| FCT-1500 | Index Status Presentation | Present relevant index availability, completeness and freshness information. |

#### 4.13.13. Information Preservation During Searches

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1501 | Read-Only Search Execution | Perform searches without unintended remote mailbox modifications. |
| FCT-1502 | Message Read Status Preservation | Preserve message read status during searches and read-only exploration. |
| FCT-1503 | Classification Association Preservation | Preserve existing classification associations during searches. |
| FCT-1504 | Category Structure Preservation | Preserve remote organizational structures during exploration. |
| FCT-1505 | Message Content Preservation | Prevent unintended message content modifications during search activities. |
| FCT-1506 | Attachment Content Preservation | Prevent unintended attachment modifications during searches. |
| FCT-1507 | Safe HTML Consultation | Apply appropriate protections when consulting HTML message content. |
| FCT-1508 | Unauthorized External Resource Loading Prevention | Prevent unauthorized loading of external resources during consultation. |
| FCT-1509 | Active Content Execution Prevention | Prevent untrusted message and attachment content from being executed. |
| FCT-1510 | Search Data Transmission Control | Apply applicable authorizations to information transmitted by search mechanisms. |
| FCT-1511 | Search and Modification Separation | Keep information retrieval distinct from mailbox modification operations. |
| FCT-1512 | Unintended Search Side Effect Prevention | Prevent search mechanisms from introducing unauthorized remote side effects. |

#### 4.13.14. Search Result Reuse

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1513 | Search Result Selection | Enable selection of individual or multiple search results. |
| FCT-1514 | Search Population Definition | Define a processing scope using selected search results. |
| FCT-1515 | Targeted Audit Preparation | Reuse selected search results as an audit scope. |
| FCT-1516 | Targeted Classification Preparation | Reuse selected search results as a classification scope. |
| FCT-1517 | Targeted Simulation Preparation | Reuse selected search results as a simulation scope. |
| FCT-1518 | Rule Creation Assistance | Reuse relevant search criteria when preparing classification or processing rules. |
| FCT-1519 | Search Result Export Preparation | Prepare authorized exports of selected search results. |
| FCT-1520 | Targeted Reorganization Preparation | Reuse selected search results when preparing reorganization operations. |
| FCT-1521 | Search Population Reference Preservation | Preserve identifiable search scope information for subsequent processing. |
| FCT-1522 | Search Population Validity Reassessment | Reassess search-derived processing populations when relevant conditions change. |
| FCT-1523 | Search Result Processing Authorization Enforcement | Apply domain-specific protections before subsequent processing. |
| FCT-1524 | Search Result and Execution Separation | Prevent search result selection from independently authorizing execution. |

#### 4.13.15. Result Qualification and Coverage

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1525 | Search Scope Presentation | Identify accounts, element types and information sources covered by a search. |
| FCT-1526 | Search Criteria Presentation | Identify criteria effectively applied during search execution. |
| FCT-1527 | Search Coverage Presentation | Identify the information population effectively explored. |
| FCT-1528 | Incomplete Inventory Warning | Inform users when incomplete inventory information limits search coverage. |
| FCT-1529 | Outdated Information Warning | Inform users when searched information may be obsolete. |
| FCT-1530 | Excluded Information Identification | Identify relevant information excluded from the search scope. |
| FCT-1531 | Authorization Limitation Presentation | Explain how insufficient authorizations restrict search coverage. |
| FCT-1532 | Unsupported Criteria Presentation | Identify search criteria that could not be applied. |
| FCT-1533 | Semantic Match Qualification | Distinguish potential semantic matches from established exact matches. |
| FCT-1534 | Search Uncertainty Presentation | Present relevant uncertainties affecting search results. |
| FCT-1535 | Partial Search Result Identification | Identify results originating from partially completed searches. |
| FCT-1536 | Search Failure Identification | Distinguish technical search failures from successful searches without matches. |
| FCT-1537 | Empty Search Result Presentation | Explain that no matching elements were found within the effectively explored scope. |
| FCT-1538 | Search Result Completeness Qualification | Qualify search completeness according to available information and processing conditions. |
| FCT-1539 | Unsupported Absence Conclusion Prevention | Prevent absence of search results from being presented as proof that the requested information does not exist. |

#### 4.13.16. Fundamental Functional Orientations

The following fourteen orientations govern search
and exploration capabilities.

| ID | Orientation |
| --- | --- |
| SRC-O01 | Multiple complementary search modes. |
| SRC-O02 | Advanced multi-criteria search. |
| SRC-O03 | Natural language search with verifiable interpretation. |
| SRC-O04 | Cross-domain search across multiple element types. |
| SRC-O05 | Attachment search using multiple authorized analysis depths. |
| SRC-O06 | Multidimensional exploration. |
| SRC-O07 | Saved searches and dynamic views. |
| SRC-O08 | Customizable result ordering. |
| SRC-O09 | Contextual and relational navigation. |
| SRC-O10 | Local, remote and hybrid search. |
| SRC-O11 | Selective and refreshable indexing. |
| SRC-O12 | Non-intrusive search without unintended remote modifications. |
| SRC-O13 | Search result reuse by other functional domains. |
| SRC-O14 | Transparency concerning search coverage, relevance and limitations. |

#### 4.13.17. Complementary Search Modes

MAYOMABO distinguishes six principal search modes.

| ID | Mode | Description |
| --- | --- | --- |
| SRC-M01 | Textual | Search using words or expressions. |
| SRC-M02 | Structured | Search using explicitly defined criteria. |
| SRC-M03 | Semantic | Search according to the meaning of information. |
| SRC-M04 | Hybrid | Combine complementary search methods. |
| SRC-M05 | Natural Language | Interpret freely formulated search requests. |
| SRC-M06 | Similarity | Identify elements sharing relevant characteristics. |

These modes may be combined whenever compatible.

##### Search Mode Independence

Textual and structured search must remain usable
without artificial intelligence.

Artificial intelligence may provide additional
search capabilities but must not constitute
a mandatory dependency for fundamental search
operations.

##### Search Mode and Information Source Distinction

Search modes describe how information is searched.

Information sources describe where the searched
information originates.

For example, a structured search may operate
against:

- A local inventory.
- A remote mailbox.
- A combination of both sources.

Hybrid search methods and hybrid information
sources constitute distinct functional concepts.

#### 4.13.18. Advanced Multi-Criteria Search

Users must be capable of constructing advanced
searches without requiring knowledge of a
technical query language.

Search criteria may include:

- Sender.
- Recipient.
- Correspondent domain.
- Message subject.
- Authorized message content.
- Date or period.
- Category.
- Classification dimension.
- Message status.
- Attachment presence.
- Attachment characteristics.
- Message size.
- Account.

##### Illustrative Search

| Criterion | Value |
| --- | --- |
| Sender Domain | amazon.fr |
| Subject | Invoice |
| Start Date | 2026-01-01 |
| End Date | 2026-12-31 |
| Attachment Presence | Required |

This example represents a fictional search
configuration.

It does not constitute a real mailbox query.

##### Logical Search Conditions

Search conditions must support:

- Logical AND.
- Logical OR.
- Logical NOT.
- Exclusions.
- Nested condition groups.

An illustrative logical expression is:

    Sender Domain = amazon.fr
    AND
    (
        Subject Contains "Invoice"
        OR
        Category = Invoices
    )
    AND
    Attachment Present = True

This expression describes functional search
semantics rather than a definitive query syntax.

##### Missing Information

Missing or inaccessible information must not
automatically be interpreted as evidence that
a condition is false.

Search results must account for unavailable
information and unsupported criteria.

Applicable condition evaluation principles
must remain consistent with the fundamental
business rules.

#### 4.13.19. Natural Language Search

Users must be capable of expressing search
requests without manually constructing every
search condition.

##### Illustrative Requests

| User Request | Potential Interpretation |
| --- | --- |
| Find my computer hardware invoices from this year. | Document type, computing topic and current year. |
| Which organizations am I still waiting to respond to? | Pending actions, correspondents and communication context. |
| Find correspondence concerning my application to a company. | Identified organization and application context. |
| Find messages similar to this newsletter. | Similarity search using a reference message. |

These examples represent possible interpretations.

They do not establish that the requested
information exists or can be reliably retrieved.

##### Verifiable Interpretation

MAYOMABO must enable users to inspect and
correct interpreted search criteria.

The application must identify significant
ambiguities affecting search interpretation.

An ambiguous request must not be silently
translated into an excessively restrictive
search.

When necessary, MAYOMABO may:

- Request clarification.
- Present alternative interpretations.
- Identify uncertain criteria.
- Present a broader search with explicit limitations.

##### Authorization Boundaries

Natural language requests must not independently
authorize:

- Additional information access.
- Message body analysis.
- Attachment analysis.
- External information transmission.
- Remote mailbox modifications.

Interpreting a request must remain distinct
from authorizing the processing required
to satisfy it.

#### 4.13.20. Searchable Element Types

Search capabilities must extend beyond electronic
messages.

Twelve principal searchable element types
are distinguished.

| ID | Element Type |
| --- | --- |
| SRC-T01 | Messages |
| SRC-T02 | Conversations |
| SRC-T03 | Attachments |
| SRC-T04 | Correspondents |
| SRC-T05 | Categories |
| SRC-T06 | Architectures |
| SRC-T07 | Rules |
| SRC-T08 | Classifications |
| SRC-T09 | Operations and Events |
| SRC-T10 | Simulations and Plans |
| SRC-T11 | Reports |
| SRC-T12 | Authorizations |

A global search may cover multiple element
types simultaneously.

##### Cross-Domain Responsibilities

Each functional domain remains responsible for
the information it produces and manages.

DOM-13 provides shared search and exploration
capabilities.

It must not unnecessarily duplicate domain-specific
information storage or management mechanisms.

##### Searchable Information Restrictions

The existence of a searchable element does not
independently authorize access to all information
associated with that element.

Search results must remain restricted to
authorized information.

Authentication secrets must never become
searchable application content.

#### 4.13.21. Attachment Search Depths

MAYOMABO distinguishes four attachment search
depths.

| ID | Depth | Information Used |
| --- | --- | --- |
| SRC-P01 | Structural | Attachment presence and count. |
| SRC-P02 | Descriptive | Names, extensions, formats and sizes. |
| SRC-P03 | Textual | Text extracted from compatible documents. |
| SRC-P04 | Enriched | Semantic analysis, optical character recognition and other compatible analyses. |

These depths describe the information exploited
during attachment searches.

They do not independently grant access or
processing authorizations.

##### Attachment Analysis Requirements

SRC-P03 and SRC-P04 require appropriate
authorizations.

Applicable requirements may include:

- Attachment content access authorization.
- Attachment analysis authorization.
- Local retention authorization.
- External transmission authorization.
- Resource consumption restrictions.

Authorization to inspect attachment metadata
must not automatically authorize attachment
content analysis.

##### Compatibility and Coverage

Attachment content search depends on:

- Available attachment information.
- Supported document formats.
- Available analysis mechanisms.
- Document accessibility.
- Applicable authorizations.
- Resource availability.

Unsupported, inaccessible or unanalyzed
attachments must remain identifiable as
limitations affecting search coverage.

##### Safe Attachment Processing

Searching attachments must not cause:

- Attachment execution.
- Macro execution.
- Unauthorized external resource loading.
- Unauthorized external transmission.
- Unintended mailbox modifications.

Extracted and derived information must remain
subject to applicable confidentiality and
retention requirements.

#### 4.13.22. Multidimensional Exploration

Users must be capable of exploring their
mailboxes without necessarily formulating
an initial search request.

Exploration may combine:

- Thematic dimensions.
- Functional dimensions.
- Operational dimensions.
- Contextual dimensions.
- Temporal criteria.
- User-defined dimensions.

##### Illustrative Exploration

Selected category: Digital.

| Indicator | Value |
| --- | ---: |
| Unique Messages | 2,400 |
| Unread Messages | 184 |
| Messages With Attachments | 312 |
| Distinct Correspondents | 86 |
| Pending Actions | 12 |

Illustrative functional distribution:

| Functional Category | Associations |
| --- | ---: |
| Documents | 480 |
| Transactions | 620 |
| Notifications | 890 |
| Promotions | 310 |
| Newsletters | 240 |

These values are fictional.

Functional categories may overlap.

Their association counts must not automatically
be interpreted as distinct message counts.

##### Progressive Exploration

Users may progressively refine the selected
population by combining additional criteria.

For example:

    Digital
        AND Documents
        AND Received During the Current Year
        AND Attachment Present

The resulting population may subsequently
be explored using additional criteria.

Applicable statistical indicators must reuse
the calculation and qualification mechanisms
defined within DOM-12.

#### 4.13.23. Saved Searches and Dynamic Views

Frequently used searches must be reusable.

##### Illustrative Saved Searches

| Saved Search | Criteria |
| --- | --- |
| Current Year Invoices | Documents / Invoices and current year. |
| Pending Applications | Education and Career and awaiting response. |
| Recent Administrative Documents | Administration, Documents and last 30 days. |
| Messages Requiring Review | Uncertain classifications. |
| Recent Automated Activity | Automated operations and last 7 days. |

These searches are illustrative.

They do not impose predefined user preferences.

##### Relative Search Criteria

Saved searches may contain relative criteria
whose effective values evolve over time.

For example, a search using the last 30 days
must be capable of calculating the relevant
period when executed again.

The effective search scope must remain
identifiable.

##### Dynamic View Definition

A dynamic view represents a population of
elements matching preserved criteria.

Its membership may evolve as the underlying
information changes.

A dynamic view does not necessarily require
the creation of a remote category or the
modification of remote message associations.

##### Remote Category and Dynamic View Comparison

| Characteristic | Remote Category | Dynamic View |
| --- | --- | --- |
| Membership | Persisted remote associations. | Calculated according to preserved criteria. |
| Membership Update | May require remote modification. | May be calculated without remote modification. |
| Provider Dependency | Depends on provider organization capabilities. | May operate using authorized local information. |
| Removal | May affect remote organizational information. | Removes the view definition without inherently modifying matching messages. |

##### Illustrative Membership

Remote category:

- Message A.
- Message B.
- Message C.

Dynamic view:

- Message A.
- Message C.
- Message D.

The two populations may differ because they
represent different organizational concepts.

##### Dynamic View Boundaries

Creating, modifying or removing a dynamic
view must not independently:

- Create a remote category.
- Add remote classification associations.
- Remove remote classification associations.
- Move messages.
- Modify message statuses.

Dynamic views may reduce the need to create
additional remote categories.

Their use must remain optional.

#### 4.13.24. Search Result Ordering and Relevance

Users must be capable of selecting how search
results are ordered.

| Ordering Mode | Description |
| --- | --- |
| Chronological | Ascending or descending date order. |
| Relevance | Estimated correspondence with search criteria. |
| Alphabetical | Ordering according to applicable textual properties. |
| Importance | Ordering according to configured importance criteria. |
| Reliability | Ordering according to available result qualifications. |
| Size | Ordering according to message or attachment size. |
| Custom | Combination of compatible ordering criteria. |

Available ordering modes may depend on the
searched element type and accessible information.

##### Relevance and Classification Quality

Search relevance must remain distinct from:

- Classification reliability.
- Classification correctness.
- Message importance.
- Operational priority.

A message may be highly relevant to a search
while having been incorrectly classified.

Similarly, a correctly classified message
may have little relevance to a particular
search request.

##### Result Qualification

Search relevance assessments must not be
presented as verified facts when they rely
on uncertain interpretations.

Unavailable ordering information must not
be silently assigned arbitrary values.

The definitive relevance algorithms remain
subject to subsequent specification.

#### 4.13.25. Contextual and Relational Navigation

MAYOMABO must enable users to navigate between
elements presenting identifiable relationships.

##### Illustrative Navigation Around an Invoice

A selected invoice may provide access to:

- The associated conversation.
- Communications with the supplier.
- Related orders.
- Associated attachments.
- Similar documents.
- Classification decisions.
- Rules contributing to its classification.
- Historical modifications affecting the message.

These relationships may originate from different
functional domains.

##### Relationship Qualification

MAYOMABO must distinguish:

- Explicitly established relationships.
- Relationships supported by available evidence.
- Inferred or potential relationships.
- Relationships that cannot be established.

For example, two messages belonging to the
same provider conversation may have an
explicitly established relationship.

Two documents containing similar information
may have only an inferred relationship.

Similarity must not independently establish
that two elements concern the same transaction
or event.

##### Relational Navigation Boundaries

Navigation must remain subject to applicable
information access authorizations.

Access to one element must not automatically
grant access to every related element.

#### 4.13.26. Local, Remote and Hybrid Search

MAYOMABO must support complementary information
sources.

| Source | Advantages | Limitations |
| --- | --- | --- |
| Local Inventory | Responsiveness and control over retained information. | May be incomplete or outdated. |
| Remote Mailbox | Access to information currently available through the provider. | Depends on connectivity, permissions and provider capabilities. |
| Hybrid Sources | Complementary exploitation of local and remote information. | Requires discrepancy and duplicate management. |

##### Local Search

Local search may remain available without
an internet connection.

Its capabilities depend on:

- Locally available information.
- Inventory completeness.
- Information freshness.
- Applicable authorizations.
- Available local search mechanisms.

Offline search must not be presented as a
complete search of the current remote mailbox
unless that completeness can be established.

##### Remote Search

Remote search must use supported and authorized
provider capabilities.

Provider search restrictions must remain
identifiable.

Unsupported criteria must not be silently
discarded.

##### Hybrid Search

Hybrid search may combine local and remote
information.

MAYOMABO must account for:

- Duplicate representations.
- Information freshness differences.
- Missing local information.
- Missing remote information.
- Conflicting information.
- Provider-specific identifiers.

The origin of search results must remain
identifiable.

Local and remote representations of the same
message must not be counted as independent
messages merely because they originate from
different sources.

#### 4.13.27. Indexing and Information Refresh

MAYOMABO may use search indexes to avoid
repeatedly examining the entire information
population.

##### Indexing Principles

Indexing mechanisms must:

- Index only authorized information.
- Preferentially update new or modified information.
- Identify incomplete indexes.
- Identify obsolete indexes.
- Support authorized index reconstruction.
- Support authorized index removal.
- Protect indexed and derived information.
- Respect applicable resource limits.
- Respect applicable storage limits.

##### Derived Information

Search indexes may contain information derived
from original mailbox elements.

Such information may include:

- Extracted text.
- Normalized search terms.
- Searchable metadata.
- Semantic representations.
- Relationships between elements.

Derived information must not automatically
be considered non-sensitive.

Semantic representations must remain subject
to applicable confidentiality, retention and
information processing restrictions.

##### Authorization Changes

When relevant authorizations change, MAYOMABO
must reassess affected search indexes.

Previously indexed information must not remain
accessible solely because it was collected
before an authorization was revoked.

Applicable retention and removal requirements
must remain effective.

##### Indexing Implementation Boundaries

The functional requirements do not impose:

- A specific search engine.
- A specific indexing library.
- A vector database.
- A particular semantic representation.
- A specific indexing architecture.

The selected mechanisms must remain compatible
with applicable performance, security and
resource requirements.

#### 4.13.28. Non-Intrusive Search and Exploration

Search and exploration must not unintentionally
modify the mailbox.

| Action | Expected Behavior |
| --- | --- |
| Search an Unread Message | Preserve its read status. |
| Consult Message Metadata | Preserve existing classifications. |
| Search an Attachment | Prevent execution of its content. |
| Explore a Category | Preserve existing associations. |
| Consult an HTML Message | Prevent unauthorized external resource loading. |
| Perform Semantic Search | Respect information transmission authorizations. |

##### Search and Modification Separation

Information retrieval must remain distinct
from operations that modify:

- Message statuses.
- Classification associations.
- Category structures.
- Remote message locations.
- Message content.
- Attachments.

A subsequent modification must use the
applicable functional execution mechanisms.

##### Provider Side Effects

Provider-specific search and consultation
mechanisms may exhibit different behaviors.

MAYOMABO must identify and prevent unintended
remote side effects whenever possible.

A mechanism that cannot preserve applicable
fundamental protections must not be used
as an unrestricted read-only search mechanism.

#### 4.13.29. Search Result Reuse

Search results may constitute the starting
point of other functional operations.

##### Illustrative Search Population

Search criteria:

- Communication type: Newsletter.
- Reception date: Before 2025.

Illustrative result:

- 1,240 matching messages.

This population may subsequently be used
to prepare:

| Operation | Responsible Domain |
| --- | --- |
| Targeted Audit | DOM-03 |
| Rule Creation | DOM-05 |
| Classification | DOM-06 |
| Simulation | DOM-07 |
| Reorganization | DOM-08 |
| Export | DOM-16 |

The example does not constitute authorization
to perform any of these operations.

##### Processing Scope Preservation

When search results are reused as a processing
scope, MAYOMABO must preserve sufficient
information to identify the intended population.

The application must distinguish:

- A preserved search definition.
- A search result population obtained at a given time.
- A dynamically refreshed population.
- A population selected for a subsequent operation.

These concepts must not be treated as
automatically equivalent.

##### Population Changes

A search population may evolve between initial
search execution and subsequent processing.

Relevant changes must be considered when
evaluating:

- Simulation validity.
- Execution plan validity.
- Authorization scope.
- Quantitative limits.
- Operation dependencies.

A dynamically refreshed search must not
silently extend an authorization granted
for a previously identified population.

##### Execution Boundaries

Search results must not independently authorize
subsequent operations.

All applicable simulation, validation,
authorization and execution requirements
must remain effective.

#### 4.13.30. Search Transparency and Completeness

MAYOMABO must enable users to understand
the scope and limitations of search results.

| Situation | Expected Behavior |
| --- | --- |
| No Matching Results | Indicate that no matches were found within the explored scope. |
| Incomplete Inventory | Identify limitations affecting search coverage. |
| Outdated Information | Present the relevant information reference date. |
| Unanalyzed Attachments | Identify their exclusion from content-based searches. |
| Insufficient Authorizations | Identify restrictions affecting the search. |
| Uncertain Semantic Matches | Present results as potential matches. |
| Technical Failure | Distinguish search failure from absence of matching results. |
| Partially Completed Search | Identify the incomplete nature of returned results. |

##### Search Coverage Information

Relevant search information may include:

- Searched accounts.
- Searched element types.
- Information sources.
- Applied criteria.
- Excluded information.
- Inventory coverage.
- Index coverage.
- Information freshness.
- Unsupported search conditions.
- Processing errors.
- Relevant uncertainties.

##### Empty Results

An empty search result must not automatically
be interpreted as proof that the requested
information does not exist.

It may indicate that:

- No matching information exists within the explored scope.
- Relevant information was inaccessible.
- Search criteria were excessively restrictive.
- The inventory was incomplete.
- Search indexes were outdated.
- Attachment contents were not analyzed.
- A search mechanism failed.

MAYOMABO must communicate the established
result without producing unsupported
conclusions.

##### Completeness and Relevance

Search completeness and search relevance
constitute distinct characteristics.

A search may return highly relevant results
without covering the entire potentially
relevant information population.

Conversely, an exhaustive structured search
may return elements that are only weakly
relevant to the user's underlying objective.

The application must preserve these distinctions.

#### 4.13.31. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-13.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1339 to FCT-1350 | BSN-012, BSN-013, BSN-014, BSN-038, BSN-039 |
| FCT-1351 to FCT-1370 | BSN-012, BSN-013, BSN-014, BSN-015, BSN-039 |
| FCT-1371 to FCT-1383 | BSN-012, BSN-013, BSN-038, BSN-041, BSN-042 |
| FCT-1384 to FCT-1399 | BSN-012, BSN-013, BSN-014, BSN-027, BSN-033 |
| FCT-1400 to FCT-1416 | BSN-013, BSN-022, BSN-024, BSN-025, BSN-026 |
| FCT-1417 to FCT-1430 | BSN-008, BSN-012, BSN-014, BSN-044, BSN-045 |
| FCT-1431 to FCT-1446 | BSN-008, BSN-012, BSN-015, BSN-016, BSN-020, BSN-036 |
| FCT-1447 to FCT-1458 | BSN-002, BSN-012, BSN-015, BSN-039, BSN-041 |
| FCT-1459 to FCT-1471 | BSN-012, BSN-013, BSN-014, BSN-033, BSN-041 |
| FCT-1472 to FCT-1485 | BSN-012, BSN-013, BSN-022, BSN-051, BSN-055 |
| FCT-1486 to FCT-1500 | BSN-012, BSN-016, BSN-022, BSN-024, BSN-025 |
| FCT-1501 to FCT-1512 | BSN-022, BSN-024, BSN-025, BSN-026, BSN-030 |
| FCT-1513 to FCT-1524 | BSN-007, BSN-016, BSN-019, BSN-028, BSN-029, BSN-030 |
| FCT-1525 to FCT-1539 | BSN-012, BSN-013, BSN-027, BSN-034, BSN-041 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.13.32. Relationships with Other Functional Domains

Search and exploration constitute a transversal
functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, provider capabilities and connection status. |
| DOM-02 | Provides inventory information, synchronization references and information availability qualifications. |
| DOM-03 | Provides audit results and accepts search-derived audit populations. |
| DOM-04 | Provides classification architectures, dimensions and category relationships. |
| DOM-05 | Provides searchable rules and accepts search criteria as rule preparation inputs. |
| DOM-06 | Provides classification decisions, reliability qualifications and contextual information. |
| DOM-07 | Provides searchable simulations and accepts search-derived simulation scopes. |
| DOM-08 | Accepts authorized search-derived reorganization scopes. |
| DOM-09 | Provides maintenance events and searchable processing information. |
| DOM-10 | Provides applicable authorizations and supervision restrictions. |
| DOM-11 | Provides historical events, operation references and traceability information. |
| DOM-12 | Provides statistical indicators and complementary drill-down capabilities. |
| DOM-14 | Provides search, exploration and indexing configuration mechanisms. |
| DOM-15 | Establishes applicable confidentiality, information access and safe processing protections. |
| DOM-16 | Provides authorized export and portability capabilities for search-related information. |

DOM-13 must reuse information produced by other
functional domains.

Search mechanisms must not independently
replace domain-specific decision, authorization
or execution mechanisms.

#### 4.13.33. Scope and Implementation Boundaries

The features identified within DOM-13 describe
the overall target scope of search and
exploration.

They do not necessarily belong to the MVP.

The initial release must provide usable
textual and structured search capabilities
based on authorized information.

Advanced semantic search, natural language
interpretation, similarity search and enriched
attachment analysis remain subject to applicable
roadmap priorities.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Search criteria representation.
- Search condition evaluation mechanisms.
- Textual search algorithms.
- Semantic search algorithms.
- Similarity evaluation mechanisms.
- Natural language interpretation mechanisms.
- Relevance evaluation algorithms.
- Result ordering mechanisms.
- Search index representation.
- Index refresh mechanisms.
- Index reconstruction procedures.
- Supported attachment formats.
- Document text extraction mechanisms.
- Optical character recognition mechanisms.
- Semantic representation storage.
- Dynamic view representation.
- Dynamic view refresh policies.
- Local and remote result reconciliation.
- Provider-specific search capabilities.
- Search performance targets.
- Search result presentation mechanisms.

The applicable requirements and constraints are
defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific search engine, indexing
library, vector database, query language,
artificial intelligence engine or technical
search architecture.

#### 4.13.34. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Search Modes and Engines | FCT-1339 to FCT-1350 | 12 |
| Multi-Criteria Search | FCT-1351 to FCT-1370 | 20 |
| Natural Language Search | FCT-1371 to FCT-1383 | 13 |
| Cross-Domain Search | FCT-1384 to FCT-1399 | 16 |
| Attachment Search | FCT-1400 to FCT-1416 | 17 |
| Multidimensional Exploration | FCT-1417 to FCT-1430 | 14 |
| Saved Searches and Dynamic Views | FCT-1431 to FCT-1446 | 16 |
| Result Ordering and Relevance | FCT-1447 to FCT-1458 | 12 |
| Contextual and Relational Navigation | FCT-1459 to FCT-1471 | 13 |
| Local and Remote Search | FCT-1472 to FCT-1485 | 14 |
| Indexing and Information Refresh | FCT-1486 to FCT-1500 | 15 |
| Information Preservation During Searches | FCT-1501 to FCT-1512 | 12 |
| Search Result Reuse | FCT-1513 to FCT-1524 | 12 |
| Result Qualification and Coverage | FCT-1525 to FCT-1539 | 15 |
| **Total** | **FCT-1339 to FCT-1539** | **201** |

### 4.14. DOM-14 - Configuration and Customization

#### 4.14.1. Purpose

MAYOMABO must adapt to its users rather than impose
a predefined working methodology.

Configuration and customization must accommodate
both users seeking an immediately usable application
and advanced users requiring detailed control over
its behavior.

The principal objectives of this domain are:

- Providing multiple configuration presentation levels.
- Organizing settings by functional domain.
- Supporting multiple configuration scopes.
- Providing controlled inheritance and overrides.
- Supporting optional configuration profiles.
- Assisting users during initial configuration.
- Enabling interface customization.
- Supporting accessibility and ergonomic adaptation.
- Supporting internationalization and localization.
- Enabling functional behavior customization.
- Validating configuration consistency.
- Supporting configuration versioning and restoration.
- Providing selective configuration reset.
- Supporting configuration import and export.
- Providing optional configuration recommendations.

Configuration flexibility must never compromise
fundamental protections or user sovereignty.

#### 4.14.2. Configuration Presentation Levels

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1540 | Essential Configuration Presentation | Present common settings using accessible terminology and configuration assistance. |
| FCT-1541 | Advanced Configuration Presentation | Provide detailed access to processing preferences, behaviors and policies. |
| FCT-1542 | Expert Configuration Presentation | Provide access to specialized settings and available diagnostic capabilities. |
| FCT-1543 | Configuration Presentation Level Selection | Enable users to select their preferred configuration presentation level. |
| FCT-1544 | Configuration Presentation Level Switching | Enable switching between presentation levels without resetting existing settings. |
| FCT-1545 | Hidden Setting Preservation | Preserve configured settings that are not displayed within the selected presentation level. |
| FCT-1546 | Configuration Presentation Preference Preservation | Preserve the selected configuration presentation preference. |
| FCT-1547 | Essential Setting Accessibility | Keep essential settings accessible independently of the selected presentation level. |
| FCT-1548 | Progressive Configuration Disclosure | Present configuration complexity progressively according to user preferences. |
| FCT-1549 | Presentation and Authorization Separation | Prevent presentation level changes from modifying operational permissions or autonomy. |

#### 4.14.3. Setting Organization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1550 | General and Environment Settings | Manage general application and environment preferences. |
| FCT-1551 | Account and Connection Settings | Manage account-specific and connection preferences. |
| FCT-1552 | Inventory and Synchronization Settings | Manage inventory and synchronization preferences. |
| FCT-1553 | Audit and Diagnosis Settings | Manage audit and diagnosis preferences. |
| FCT-1554 | Classification Architecture Settings | Manage applicable classification architecture preferences. |
| FCT-1555 | Rule and Automation Settings | Manage rule processing and automation preferences. |
| FCT-1556 | Artificial Intelligence Settings | Manage authorized artificial intelligence processing preferences. |
| FCT-1557 | Simulation and Migration Settings | Manage simulation and migration preferences. |
| FCT-1558 | Continuous Maintenance Settings | Manage maintenance policies and preferences. |
| FCT-1559 | Supervision and Authorization Settings | Provide access to applicable supervision and authorization configuration mechanisms. |
| FCT-1560 | Traceability and Restoration Settings | Manage history, reference state and restoration preferences. |
| FCT-1561 | Statistics and Reporting Settings | Manage statistical and reporting preferences. |
| FCT-1562 | Search and Indexing Settings | Manage search and indexing preferences. |
| FCT-1563 | Interface and Accessibility Settings | Manage interface and accessibility preferences. |
| FCT-1564 | Notification Settings | Manage notification preferences. |
| FCT-1565 | Resource and Performance Settings | Manage resource consumption and performance preferences. |
| FCT-1566 | Security and Confidentiality Settings | Provide access to applicable security and confidentiality settings. |
| FCT-1567 | Portability and Interoperability Settings | Manage applicable portability and interoperability preferences. |
| FCT-1568 | Setting Family Navigation | Enable navigation between configuration families. |
| FCT-1569 | Setting Family Extension | Support additional setting families without unnecessary restructuring. |

#### 4.14.4. Configuration Scopes

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1570 | Global Configuration | Define application-wide preferences. |
| FCT-1571 | Account-Specific Configuration | Define preferences applicable to a specified account. |
| FCT-1572 | Architecture-Specific Configuration | Define preferences applicable to a specified classification architecture. |
| FCT-1573 | Processing-Specific Configuration | Define preferences applicable to a specified processing activity. |
| FCT-1574 | Rule-Specific Configuration | Define supported preferences applicable to a specified rule. |
| FCT-1575 | Operation-Specific Configuration | Define supported preferences applicable to a particular operation. |
| FCT-1576 | Configuration Scope Selection | Enable selection of an applicable configuration scope. |
| FCT-1577 | Setting Scope Compatibility Verification | Determine whether a setting supports configuration within a selected scope. |
| FCT-1578 | Configuration Scope Presentation | Identify the scope affected by a configuration value. |
| FCT-1579 | Configuration Scope Isolation | Prevent scope-specific changes from unintentionally affecting unrelated scopes. |

#### 4.14.5. Setting Inheritance and Overrides

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1580 | Setting Inheritance | Enable compatible settings to inherit values from applicable broader scopes. |
| FCT-1581 | Setting Override | Enable authorized scope-specific overrides of inherited preferences. |
| FCT-1582 | Setting Override Removal | Remove an override and restore applicable inheritance behavior. |
| FCT-1583 | Effective Setting Resolution | Determine the effective value of a setting. |
| FCT-1584 | Setting Origin Identification | Identify the configuration scope from which an effective value originates. |
| FCT-1585 | Inherited Setting Identification | Distinguish inherited settings from explicitly configured settings. |
| FCT-1586 | Setting Restriction Presentation | Identify restrictions affecting the applicability of a setting. |
| FCT-1587 | Configuration Inheritance Conflict Detection | Identify incompatible or ambiguous inheritance relationships. |
| FCT-1588 | Configuration Inheritance Reassessment | Reassess effective settings following relevant configuration changes. |
| FCT-1589 | Configuration Change Propagation | Apply validated changes to affected inheriting scopes. |
| FCT-1590 | Configuration Inheritance Protection | Prevent inheritance and overrides from bypassing applicable restrictions. |

#### 4.14.6. Configuration Profile Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1591 | Configuration Profile Consultation | Present available configuration profiles and their purposes. |
| FCT-1592 | Configuration Profile Creation | Create reusable groups of configuration preferences. |
| FCT-1593 | Configuration Profile Naming | Assign identifiable names to configuration profiles. |
| FCT-1594 | Configuration Profile Modification | Modify supported preferences within a profile. |
| FCT-1595 | Configuration Profile Duplication | Create a reusable copy of an existing profile. |
| FCT-1596 | Configuration Profile Comparison | Compare relevant preferences across profiles. |
| FCT-1597 | Configuration Profile Scope Selection | Select an applicable scope for profile application. |
| FCT-1598 | Configuration Profile Application Preview | Present configuration changes resulting from profile application. |
| FCT-1599 | Configuration Profile Application | Apply validated and authorized profile preferences. |
| FCT-1600 | Configuration Profile Reuse | Reuse existing profiles within compatible scopes. |
| FCT-1601 | Configuration Profile Removal | Remove an optional profile without unintended changes to unrelated settings. |
| FCT-1602 | Configuration Profile Customization | Enable adaptation of predefined profiles to individual requirements. |
| FCT-1603 | Configuration Profile Authorization Separation | Prevent profile application from independently granting new permissions. |

#### 4.14.7. Initial Configuration Assistance

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1604 | Initial Configuration Guidance | Provide progressive assistance during initial application configuration. |
| FCT-1605 | User Objective Identification | Assist users in identifying their mailbox management objectives. |
| FCT-1606 | Initial Account Configuration Assistance | Guide users through supported mailbox account configuration. |
| FCT-1607 | Initial Confidentiality Configuration Assistance | Assist users in defining confidentiality preferences. |
| FCT-1608 | Initial Feature Selection | Assist users in selecting desired available capabilities. |
| FCT-1609 | Initial Autonomy Configuration Assistance | Assist users in selecting appropriate autonomy preferences. |
| FCT-1610 | Initial Configuration Summary | Present resulting settings before configuration completion. |
| FCT-1611 | Initial Authorization Summary | Present applicable authorizations independently of selected preferences. |
| FCT-1612 | Initial Configuration Confirmation | Enable confirmation of the proposed initial configuration. |
| FCT-1613 | Initial Configuration Interruption | Enable interruption of the initial configuration process. |
| FCT-1614 | Initial Configuration Resumption | Resume a previously interrupted configuration process. |
| FCT-1615 | Optional Configuration Step Skipping | Enable omission of nonessential configuration steps. |
| FCT-1616 | Initial Configuration Reassessment | Enable subsequent review and modification of initial configuration choices. |

#### 4.14.8. Interface Customization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1617 | Interface Theme Selection | Enable selection of supported light, dark or system-based appearance preferences. |
| FCT-1618 | Accent Color Customization | Enable customization of supported interface accent colors. |
| FCT-1619 | Category Color Customization | Enable customization of category colors. |
| FCT-1620 | Interface Density Selection | Enable selection of supported display density preferences. |
| FCT-1621 | Navigation Customization | Enable customization of supported navigation arrangements. |
| FCT-1622 | Shortcut Customization | Enable customization of supported application shortcuts. |
| FCT-1623 | Dashboard Customization | Reuse applicable dashboard configuration capabilities from DOM-12. |
| FCT-1624 | List Column Customization | Enable selection and arrangement of supported list columns. |
| FCT-1625 | List Ordering Customization | Enable customization of default list ordering. |
| FCT-1626 | List Filter Customization | Enable customization of supported default list filters. |
| FCT-1627 | Chart Presentation Customization | Enable selection of compatible statistical representations. |
| FCT-1628 | Startup Page Selection | Enable selection of the application space displayed at startup. |
| FCT-1629 | Favorite Search Management | Enable management of preferred searches. |
| FCT-1630 | Favorite Category Management | Enable management of preferred categories. |
| FCT-1631 | Favorite Report Management | Enable management of preferred reports. |
| FCT-1632 | Favorite Processing Activity Management | Enable management of preferred processing activities. |
| FCT-1633 | Interface Preference Preservation | Preserve user-defined interface preferences. |
| FCT-1634 | Interface Customization Accessibility Verification | Ensure customization remains compatible with applicable accessibility requirements. |

#### 4.14.9. Accessibility and Ergonomics

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1635 | Text Size Adaptation | Support accessible text size adjustment. |
| FCT-1636 | Interface Magnification | Support interface magnification without unnecessary loss of functionality. |
| FCT-1637 | Contrast Adaptation | Support appropriate contrast and readability preferences. |
| FCT-1638 | Color-Independent Information Presentation | Provide meaningful information independently of color perception. |
| FCT-1639 | Keyboard Navigation | Enable keyboard access to essential application capabilities. |
| FCT-1640 | Accessible Focus Presentation | Provide identifiable focus during keyboard navigation. |
| FCT-1641 | Accessible Interaction Targets | Provide appropriately sized interactive elements. |
| FCT-1642 | Progressive Information Presentation | Reduce unnecessary information overload through progressive disclosure. |
| FCT-1643 | Accessible Terminology Presentation | Use understandable terminology appropriate to the presented information. |
| FCT-1644 | Animation Reduction | Enable reduction or disabling of nonessential animations. |
| FCT-1645 | Assistive Technology Compatibility | Support applicable assistive technologies, including screen readers. |
| FCT-1646 | Complex Interaction Alternatives | Provide alternatives to interactions requiring complex gestures. |
| FCT-1647 | Drag-and-Drop Alternatives | Provide alternatives to essential drag-and-drop interactions. |
| FCT-1648 | Accessible Notification Presentation | Adapt notification presentation to applicable accessibility preferences. |
| FCT-1649 | Accessible Statistical Presentation | Provide accessible alternatives to graphical statistical representations. |
| FCT-1650 | Accessibility Preference Preservation | Preserve user-defined accessibility preferences. |
| FCT-1651 | Essential Capability Accessibility | Preserve access to essential capabilities across supported presentation modes. |

#### 4.14.10. Internationalization and Localization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1652 | Interface Language Selection | Enable selection of a supported interface language. |
| FCT-1653 | Date Format Configuration | Enable selection of supported regional date formats. |
| FCT-1654 | Time Format Configuration | Enable selection of supported regional time formats. |
| FCT-1655 | Time Zone Configuration | Enable selection of applicable time zone preferences. |
| FCT-1656 | Numerical Format Configuration | Support regional numerical formatting preferences. |
| FCT-1657 | Measurement Unit Configuration | Support applicable measurement unit preferences. |
| FCT-1658 | Currency Presentation Configuration | Support applicable currency presentation preferences. |
| FCT-1659 | First Day of Week Configuration | Enable selection of the first day of the week. |
| FCT-1660 | Message Language Independence | Preserve the distinction between interface language and message language. |
| FCT-1661 | Explanation Language Configuration | Enable selection of a supported language for generated explanations. |
| FCT-1662 | Localization Preference Preservation | Preserve user-defined linguistic and regional preferences. |
| FCT-1663 | User-Defined Name Preservation | Preserve user-defined category names when interface language changes. |
| FCT-1664 | Localization Capability Presentation | Identify available languages and relevant localization limitations. |

#### 4.14.11. Functional Behavior Customization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1665 | Startup Behavior Configuration | Configure supported application startup behaviors. |
| FCT-1666 | Synchronization Behavior Configuration | Configure supported manual, periodic or event-based synchronization preferences. |
| FCT-1667 | Processing Priority Configuration | Configure applicable processing priorities. |
| FCT-1668 | Processing Concurrency Configuration | Configure supported limits on concurrent processing. |
| FCT-1669 | Processing Launch Condition Configuration | Configure supported conditions governing processing initiation. |
| FCT-1670 | Notification Frequency Configuration | Configure supported notification frequencies. |
| FCT-1671 | Notification Grouping Configuration | Configure grouping of compatible notifications. |
| FCT-1672 | Notification Channel Configuration | Configure supported and authorized notification channels. |
| FCT-1673 | Confirmation Detail Configuration | Configure the presentation detail of validation and confirmation requests. |
| FCT-1674 | AI Engine Preference Configuration | Configure preferences among compatible and authorized AI engines. |
| FCT-1675 | AI Analysis Strategy Configuration | Configure supported artificial intelligence analysis strategies. |
| FCT-1676 | Search Source Preference Configuration | Configure preferred compatible search information sources. |
| FCT-1677 | Default Search Ordering Configuration | Configure default search result ordering preferences. |
| FCT-1678 | Report Frequency Configuration | Configure supported report generation frequencies. |
| FCT-1679 | Report Content Configuration | Configure default report content preferences. |
| FCT-1680 | Report Presentation Configuration | Configure supported report presentation preferences. |
| FCT-1681 | Resource Budget Configuration | Configure applicable resource and external service budgets. |
| FCT-1682 | Resource Consumption Limit Configuration | Configure applicable resource consumption limits. |
| FCT-1683 | Resource Usage Period Configuration | Configure periods during which specified processing may occur. |
| FCT-1684 | Functional Preference Protection | Prevent convenience preferences from disabling mandatory confirmations or fundamental protections. |

#### 4.14.12. Configuration Validation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1685 | Setting Value Validation | Verify that proposed setting values satisfy applicable constraints. |
| FCT-1686 | Invalid Setting Rejection | Reject invalid values and explain the applicable limitations. |
| FCT-1687 | Configuration Compatibility Verification | Verify compatibility between related settings. |
| FCT-1688 | Configuration Conflict Detection | Identify incompatible configuration preferences. |
| FCT-1689 | Configuration Capability Verification | Determine whether configured capabilities are available. |
| FCT-1690 | Configuration Authorization Verification | Verify authorizations required to activate configured behaviors. |
| FCT-1691 | Unauthorized Configuration Activation Prevention | Prevent activation of behaviors lacking required authorization. |
| FCT-1692 | Sensitive Configuration Change Identification | Identify changes requiring additional protection or validation. |
| FCT-1693 | Configuration Change Consequence Presentation | Present foreseeable consequences of significant configuration changes. |
| FCT-1694 | Configuration Change Validation | Obtain applicable validations before sensitive changes become effective. |
| FCT-1695 | Active Processing Impact Evaluation | Evaluate the consequences of configuration changes for ongoing processing. |
| FCT-1696 | Active Processing Configuration Reassessment | Determine whether affected processing must continue, pause or be reevaluated. |
| FCT-1697 | Saved Configuration Identification | Identify configuration values that have been saved. |
| FCT-1698 | Pending Configuration Identification | Identify saved configuration changes awaiting application. |
| FCT-1699 | Effective Configuration Identification | Identify configuration values effectively used by the application. |
| FCT-1700 | Configuration Application Status Presentation | Present the application status of relevant configuration changes. |
| FCT-1701 | Configuration Application Failure Presentation | Identify configuration changes that could not become effective. |

#### 4.14.13. Configuration Versioning and Restoration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1702 | Configuration Version Creation | Preserve identifiable versions of significant configuration states. |
| FCT-1703 | Configuration Change History | Record significant configuration modifications. |
| FCT-1704 | Configuration Version Identification | Identify preserved configuration versions. |
| FCT-1705 | Historical Configuration Consultation | Provide access to authorized historical configuration information. |
| FCT-1706 | Configuration Version Comparison | Compare compatible historical configuration versions. |
| FCT-1707 | Configuration Difference Presentation | Present settings added, removed or modified between versions. |
| FCT-1708 | Configuration Restoration Scope Selection | Select configuration values to restore from an earlier version. |
| FCT-1709 | Configuration Restoration Preview | Present foreseeable consequences of restoring selected settings. |
| FCT-1710 | Configuration Restoration Validation | Verify compatibility and applicability of proposed restored settings. |
| FCT-1711 | Configuration Restoration Authorization Verification | Verify authorizations required by restored behaviors. |
| FCT-1712 | Selective Configuration Restoration | Restore validated and authorized configuration values. |
| FCT-1713 | Configuration Restoration History | Record significant configuration restoration activities. |
| FCT-1714 | Revoked Authorization Restoration Prevention | Prevent configuration restoration from automatically reactivating revoked authorizations. |
| FCT-1715 | Configuration and Mailbox Restoration Separation | Prevent configuration restoration from independently reversing previous mailbox modifications. |

#### 4.14.14. Selective Configuration Reset

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1716 | Individual Setting Reset | Restore the applicable default behavior of an individual setting. |
| FCT-1717 | Setting Family Reset | Reset a selected family of settings. |
| FCT-1718 | Account Configuration Reset | Reset supported configuration preferences for a specified account. |
| FCT-1719 | Interface Configuration Reset | Reset supported interface customization preferences. |
| FCT-1720 | Configuration Profile Reset | Reset applicable preferences within a configuration profile. |
| FCT-1721 | Global Configuration Reset | Reset applicable global application preferences. |
| FCT-1722 | Configuration Reset Scope Presentation | Identify settings affected by a proposed reset. |
| FCT-1723 | Configuration Reset Consequence Presentation | Present foreseeable consequences of significant configuration resets. |
| FCT-1724 | Configuration Reset Validation | Obtain applicable confirmation before significant resets. |
| FCT-1725 | Configuration Reset History | Record significant configuration reset activities. |
| FCT-1726 | Configuration Reset and Data Erasure Separation | Prevent configuration reset from implicitly erasing local data or history. |
| FCT-1727 | Configuration Reset and Mailbox Modification Separation | Prevent configuration reset from implicitly modifying remote mailbox information. |

#### 4.14.15. Configuration Import and Export

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1728 | Configuration Export Scope Selection | Select configuration preferences eligible for export. |
| FCT-1729 | Configuration Export | Export authorized configuration preferences using supported portability mechanisms. |
| FCT-1730 | Configuration Profile Export | Export reusable configuration profiles. |
| FCT-1731 | Configuration Import | Import configuration information using supported portability mechanisms. |
| FCT-1732 | Configuration Profile Import | Import compatible reusable configuration profiles. |
| FCT-1733 | Imported Configuration Validation | Verify imported configuration structure and applicable values. |
| FCT-1734 | Imported Configuration Compatibility Verification | Identify version, environment and capability incompatibilities. |
| FCT-1735 | Imported Configuration Conflict Detection | Identify conflicts between imported and existing settings. |
| FCT-1736 | Imported Configuration Application Preview | Present configuration changes resulting from a proposed import. |
| FCT-1737 | Selective Imported Configuration Application | Apply selected compatible and authorized imported settings. |
| FCT-1738 | Cross-Account Configuration Reuse | Reuse compatible preferences across authorized account scopes. |
| FCT-1739 | Cross-Installation Configuration Reuse | Reuse compatible preferences across application installations. |
| FCT-1740 | Configuration Export Secret Exclusion | Exclude authentication secrets from ordinary configuration exports. |
| FCT-1741 | Imported Configuration Authorization Separation | Prevent imported preferences from independently granting permissions or activating unauthorized behaviors. |

#### 4.14.16. Configuration Assistance and Recommendations

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1742 | Configuration Improvement Opportunity Identification | Identify potential improvements supported by available configuration and activity information. |
| FCT-1743 | Resource Configuration Recommendation | Recommend compatible adjustments addressing observed resource consumption. |
| FCT-1744 | Notification Configuration Recommendation | Recommend adjustments addressing observed notification overload. |
| FCT-1745 | AI Budget Configuration Recommendation | Recommend compatible processing adjustments addressing external AI budget constraints. |
| FCT-1746 | Synchronization Configuration Recommendation | Recommend adjustments addressing observed synchronization inefficiencies. |
| FCT-1747 | Supervision Configuration Recommendation | Recommend review of repetitive validation requirements without granting additional authorization. |
| FCT-1748 | Indexing Configuration Recommendation | Recommend review of indexing scope and resource consumption. |
| FCT-1749 | Configuration Recommendation Justification | Present available observations supporting a recommendation. |
| FCT-1750 | Configuration Recommendation Consequence Presentation | Present foreseeable consequences of applying a recommendation. |
| FCT-1751 | Configuration Recommendation Acceptance | Enable explicit acceptance of a proposed configuration change. |
| FCT-1752 | Configuration Recommendation Rejection | Enable rejection of a proposed configuration change. |
| FCT-1753 | Configuration Recommendation Disabling | Enable disabling of optional configuration recommendations. |
| FCT-1754 | Recommended Configuration Change Validation | Apply relevant validation and authorization requirements before accepted recommendations become effective. |
| FCT-1755 | Autonomous Preference Modification Prevention | Prevent recommendations from silently modifying explicit user preferences. |

#### 4.14.17. Fundamental Functional Orientations

The following fifteen orientations govern
configuration and customization capabilities.

| ID | Orientation |
| --- | --- |
| CFG-O01 | Multiple configuration presentation levels. |
| CFG-O02 | Extensible organization of settings by functional domain. |
| CFG-O03 | Multiple configuration scopes. |
| CFG-O04 | Controlled setting inheritance and overrides. |
| CFG-O05 | Optional and customizable configuration profiles. |
| CFG-O06 | Initial configuration assistance. |
| CFG-O07 | Graphical interface customization. |
| CFG-O08 | Accessibility and ergonomic adaptation. |
| CFG-O09 | Internationalization and localization. |
| CFG-O10 | Functional behavior customization. |
| CFG-O11 | Configuration consistency verification. |
| CFG-O12 | Configuration history, versioning and restoration. |
| CFG-O13 | Selective configuration reset. |
| CFG-O14 | Configuration import and export. |
| CFG-O15 | Assistance and recommendations without autonomous preference modification. |

#### 4.14.18. Configuration Presentation Levels

MAYOMABO distinguishes three configuration
presentation levels.

| ID | Level | Description |
| --- | --- | --- |
| CFG-N01 | Essential | Common settings, accessible terminology and configuration assistance. |
| CFG-N02 | Advanced | Detailed configuration of processing, behaviors, policies and preferences. |
| CFG-N03 | Expert | Specialized settings, complex configurations and available diagnostic capabilities. |

These levels represent different presentations
of the same underlying configuration.

They do not represent independent configurations.

##### Presentation Level Independence

Changing the configuration presentation level
must not:

- Reset existing settings.
- Disable previously configured advanced settings.
- Modify operational authorizations.
- Increase or decrease operational autonomy.
- Remove applicable security restrictions.

For example, switching from Expert to Essential
must preserve advanced preferences previously
configured by the user.

##### Presentation and Autonomy Distinction

Configuration presentation levels must remain
distinct from operational autonomy levels.

| Concept | Purpose |
| --- | --- |
| CFG-N01 to CFG-N03 | Determine how configuration settings are presented. |
| N1 to N4 | Determine the preferred degree of operational autonomy. |
| Authorization | Determine whether a particular operation is permitted. |

An Expert presentation level must not imply
greater operational privileges.

An Essential presentation level must not
automatically imply manual operation.

#### 4.14.19. Setting Families

MAYOMABO organizes its settings into eighteen
principal families.

| ID | Setting Family |
| --- | --- |
| CFG-T01 | General and Environment |
| CFG-T02 | Accounts and Connections |
| CFG-T03 | Inventory and Synchronization |
| CFG-T04 | Audit and Diagnosis |
| CFG-T05 | Classification Architecture |
| CFG-T06 | Rules and Automation |
| CFG-T07 | Artificial Intelligence |
| CFG-T08 | Simulation and Migration |
| CFG-T09 | Continuous Maintenance |
| CFG-T10 | Supervision and Authorizations |
| CFG-T11 | Traceability and Restoration |
| CFG-T12 | Statistics and Reporting |
| CFG-T13 | Search and Indexing |
| CFG-T14 | Interface and Accessibility |
| CFG-T15 | Notifications |
| CFG-T16 | Resources and Performance |
| CFG-T17 | Security and Confidentiality |
| CFG-T18 | Portability and Interoperability |

This organization must remain extensible.

Additional capabilities may introduce new
settings or setting families.

##### Domain Responsibilities

DOM-14 provides shared configuration management
capabilities.

Individual functional domains remain responsible
for the meaning, validity and operational
application of their respective settings.

For example, DOM-14 may provide access to
authorization settings, but DOM-10 remains
responsible for authorization management
and enforcement.

#### 4.14.20. Configuration Scopes

Configuration preferences may apply to different
functional scopes.

| Scope | Description |
| --- | --- |
| Application | General application-wide preferences. |
| Account | Preferences associated with a specified mailbox account. |
| Architecture | Preferences associated with a specified classification architecture. |
| Processing | Preferences associated with a specified processing activity. |
| Rule | Supported preferences associated with a particular rule. |
| Operation | Supported preferences associated with a particular operation. |

Not every setting must support every
configuration scope.

Applicable scopes depend on the functional
meaning of the setting.

##### Illustrative Configuration Organization

    Application
    |
    +-- Personal Account
    |   |
    |   +-- Classification Preferences
    |   +-- Maintenance Preferences
    |   +-- Rule-Specific Preferences
    |
    +-- Professional Account
        |
        +-- Classification Preferences
        +-- Maintenance Preferences
        +-- Rule-Specific Preferences

This example illustrates possible configuration
relationships.

It does not impose a definitive configuration
storage structure or inheritance hierarchy.

##### Scope Isolation

Changes affecting a particular account must
not unintentionally modify unrelated account
preferences.

Global configuration changes may affect
inheriting scopes according to applicable
inheritance rules.

Affected scopes must remain identifiable.

#### 4.14.21. Setting Inheritance and Overrides

MAYOMABO must support controlled inheritance
to avoid unnecessary repetitive configuration.

A compatible setting may inherit its value
from an applicable broader scope.

Users may define scope-specific overrides
where supported.

##### Illustrative Autonomy Preference

| Scope | Configured Value | Effective Preference |
| --- | --- | --- |
| Application | N2 - Assisted | N2 - Assisted |
| Personal Account | Inherited | N2 - Assisted |
| Professional Account | N1 - Manual | N1 - Manual |

The personal account inherits the global
preference.

The professional account uses an explicit
scope-specific override.

These values represent fictional configuration
preferences rather than operational
authorizations.

##### Effective Setting Transparency

MAYOMABO must enable users to identify:

- The configured value.
- The effective value.
- The origin of the effective value.
- Whether the value is inherited.
- Whether an explicit override exists.
- Applicable restrictions.
- Relevant limitations affecting applicability.

##### Inheritance Boundaries

Inheritance and overrides must not:

- Grant unauthorized operational privileges.
- Bypass fundamental protections.
- Neutralize applicable confidentiality restrictions.
- Override provider limitations.
- Circumvent mandatory validation requirements.

Applicable restrictions remain effective
independently of configuration inheritance.

The definitive inheritance precedence rules
must be specified for each applicable setting
family.

A universal rule stating that narrower
preferences always override broader
restrictions must not be assumed.

#### 4.14.22. Configuration Profiles

A configuration profile represents a reusable
group of compatible application preferences.

MAYOMABO may provide optional predefined
profiles.

| Profile | Purpose |
| --- | --- |
| Discovery | Support progressive discovery of application capabilities. |
| One-Time Organization | Support an audit and mailbox reorganization. |
| Daily Maintenance | Support sustainable mailbox organization. |
| Enhanced Privacy | Restrict information access, retention and transmission. |
| Limited Resources | Reduce computing resource consumption. |
| Advanced Usage | Facilitate access to detailed configuration capabilities. |
| Custom | Address individual user requirements. |

These profiles represent functional orientations.

Their definitive contents and default values
remain subject to subsequent specification.

##### Profile Management

Configuration profiles must be:

- Optional.
- Customizable.
- Duplicable.
- Reusable.
- Applicable to compatible configuration scopes.

Users must remain capable of modifying
individual preferences independently of
predefined profiles.

##### Configuration and Authorization Profiles

Configuration profiles must remain distinct
from authorization profiles defined within
DOM-10.

| Profile Type | Purpose |
| --- | --- |
| Configuration Profile | Group application behavior and presentation preferences. |
| Authorization Profile | Group applicable operational authorization policies. |

Applying a configuration profile must not
silently grant new permissions.

If a selected profile requests a behavior
requiring additional authorization, the
applicable authorization mechanisms must
remain effective.

##### Profile Application

Before applying a profile containing
significant configuration changes, MAYOMABO
must identify the affected settings and
applicable consequences.

Incompatible or unauthorized settings must
not become effective merely because they
belong to a predefined profile.

#### 4.14.23. Initial Configuration Assistance

MAYOMABO must provide progressive assistance
during initial application configuration.

An illustrative configuration sequence is:

1. Identify user objectives.
2. Configure a mailbox account.
3. Define confidentiality preferences.
4. Select desired capabilities.
5. Configure autonomy preferences.
6. Present resulting settings and authorizations.
7. Confirm configuration and begin using the application.

This sequence describes functional guidance
rather than a definitive interface workflow.

##### Configuration Flexibility

Users must be capable of:

- Interrupting initial configuration.
- Resuming an interrupted configuration.
- Skipping nonessential steps.
- Reviewing previous choices.
- Modifying preferences after initial configuration.

Mandatory security and authorization steps
must remain effective.

Skipping optional assistance must not bypass
indispensable configuration requirements.

##### Initial Configuration Transparency

Before activating configured behaviors,
MAYOMABO must distinguish:

- Selected preferences.
- Available capabilities.
- Granted authorizations.
- Missing authorizations.
- Applicable restrictions.
- Behaviors that cannot yet become effective.

Completing initial configuration must not
constitute unrestricted authorization to
process or modify the mailbox.

#### 4.14.24. Interface Customization

MAYOMABO must enable users to adapt its
interface to their preferences and working
habits.

| Interface Element | Potential Customization |
| --- | --- |
| Appearance | Light, dark or system-based theme. |
| Colors | Accent colors and category colors. |
| Density | Compact, standard or spacious presentation. |
| Navigation | Organization of application spaces and shortcuts. |
| Dashboard | Indicator selection and arrangement. |
| Lists | Columns, ordering, filters and sorting. |
| Charts | Compatible statistical representations. |
| Startup Page | Application space displayed at startup. |
| Favorites | Searches, categories, reports and processing activities. |

##### Customization Independence

Interface customization must remain distinct
from changes to underlying mailbox information.

Changing the visual arrangement of a category
must not independently modify its remote
classification associations.

Changing dashboard presentation must not
modify the meaning of statistical indicators.

##### Accessibility Compatibility

Interface customization must remain compatible
with applicable accessibility requirements.

User-selected colors must not constitute
the exclusive means of communicating essential
information.

Essential controls and information must
remain accessible across supported themes
and display densities.

##### Design Boundaries

The functional requirements do not impose:

- A definitive visual identity.
- A particular color palette.
- A specific navigation layout.
- A specific graphical interface framework.
- A particular component library.

These decisions remain subject to subsequent
visual identity and interface design activities.

#### 4.14.25. Accessibility and Ergonomic Adaptation

Accessibility constitutes a fundamental
component of MAYOMABO.

It must not be treated solely as an optional
visual customization capability.

| Accessibility Area | Supported Orientation |
| --- | --- |
| Visual | Text size, contrast, readability and magnification. |
| Color Perception | Information not communicated exclusively through color. |
| Motor | Keyboard navigation and appropriately sized interactive elements. |
| Cognitive | Progressive presentation, understandable terminology and reduced information overload. |
| Animations | Reduction or disabling of nonessential animations. |
| Assistive Technologies | Compatibility with applicable screen readers and assistive technologies. |
| Interactions | Alternatives to complex gestures and drag-and-drop operations. |
| Notifications | Presentation adapted to applicable user preferences. |

##### Essential Capability Accessibility

Essential application capabilities must
remain accessible independently of the
selected configuration presentation level.

Accessibility must not depend exclusively
on users discovering specialized settings.

Applicable default behaviors must also
respect accessibility requirements.

##### Accessible Information Presentation

Statistical charts, status indicators and
classification representations must provide
appropriate accessible alternatives.

Important distinctions must remain
understandable without relying exclusively
on:

- Color.
- Animation.
- Visual positioning.
- Complex pointer interactions.

##### Measurable Accessibility Requirements

Detailed measurable accessibility requirements
are defined in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

These requirements govern the applicable
accessibility targets, verification methods
and acceptance conditions.

DOM-14 does not independently redefine
those targets.

#### 4.14.26. Internationalization and Localization

MAYOMABO must support different linguistic
and regional environments.

Configurable localization preferences may
include:

- Interface language.
- Date formats.
- Time formats.
- Time zone.
- Numerical formats.
- Measurement units.
- Currencies.
- First day of the week.

##### Language Independence

MAYOMABO must distinguish:

| Language Concept | Purpose |
| --- | --- |
| Interface Language | Language used by application controls and interface content. |
| Message Language | Language of the information contained in mailbox messages. |
| Explanation Language | Language used for explanations generated by the application. |

These languages must not be assumed to be
identical.

For example, a user may use an English
interface while managing French and German
messages and requesting explanations in
French.

##### User-Defined Information Preservation

Changing the interface language must not
automatically rename:

- User-defined categories.
- Classification architectures.
- Custom rules.
- Configuration profiles.
- Saved searches.

User-defined information must remain distinct
from translatable application interface
content.

##### Localization Boundaries

Regional formatting must not silently alter
the underlying meaning of stored information.

Changing a displayed currency must not
independently imply currency conversion.

Changing a displayed time zone must not
modify the actual instant represented by
an existing historical event.

The initial supported languages and detailed
localization requirements remain governed
by the applicable non-functional requirements
and release priorities.

#### 4.14.27. Functional Behavior Customization

Users must be capable of adapting supported
application behaviors.

| Behavior | Potential Preferences |
| --- | --- |
| Startup | Open the dashboard or resume the last consulted application space. |
| Synchronization | Manual, periodic or event-based synchronization. |
| Processing | Priorities, concurrency and launch conditions. |
| Notifications | Frequency, grouping and supported channels. |
| Confirmations | Presentation detail of validation requests. |
| Artificial Intelligence | Authorized engines and analysis strategies. |
| Search | Preferred information sources and default ordering. |
| Reports | Frequency, content and presentation. |
| Resources | Budgets, consumption limits and usage periods. |

##### Preference and Capability Distinction

A configured preference does not establish
that the requested capability is available.

For example, selecting an event-based
synchronization preference does not establish
that the current provider supports the
necessary event mechanisms.

MAYOMABO must identify applicable capability
limitations.

##### Preference and Authorization Distinction

A configured preference must not independently
authorize its operational consequences.

Examples include:

- Selecting an external AI engine does not authorize information transmission.
- Selecting an automated maintenance preference does not authorize remote modifications.
- Increasing a resource budget does not authorize previously prohibited processing.
- Reducing confirmation detail does not remove mandatory validation requirements.

##### Resource Preferences

Resource preferences must remain compatible
with applicable:

- Computing resource limits.
- Storage limits.
- Network restrictions.
- External service budgets.
- Processing conditions.
- Fundamental protections.

Detailed resource targets and constraints
are defined in the corresponding requirements
documents.

#### 4.14.28. Configuration Validation

MAYOMABO must verify configuration consistency
before affected preferences become effective.

| Situation | Expected Behavior |
| --- | --- |
| Invalid Value | Reject the value and explain the problem. |
| Incompatible Settings | Identify the configuration conflict. |
| Unavailable Capability | Explain the applicable capability limitation. |
| Missing Authorization | Prevent activation of the affected behavior. |
| Sensitive Modification | Present consequences and obtain required validations. |
| Modification Affecting Active Processing | Determine whether processing must continue, pause or be reevaluated. |

##### Independent Configuration Characteristics

A configuration may be:

- Structurally valid.
- Functionally consistent.
- Compatible with available capabilities.
- Authorized.
- Immediately applicable.

These characteristics must not be treated
as automatically equivalent.

A technically valid configuration may remain
unauthorized or temporarily inapplicable.

##### Configuration Application States

MAYOMABO must distinguish:

| State | Description |
| --- | --- |
| Saved Configuration | Configuration values preserved by the application. |
| Pending Configuration | Saved changes awaiting applicable activation conditions. |
| Effective Configuration | Configuration values currently used by the application. |

For example, a user may save a preference
requiring a processing mechanism that is
currently unavailable.

The preference may remain pending without
being represented as effective.

##### Active Processing

Configuration changes affecting ongoing
processing must be evaluated according to:

- The nature of the modification.
- Applicable authorizations.
- Existing execution plans.
- Operational dependencies.
- Applicable resource restrictions.
- Fundamental protections.

MAYOMABO must not silently apply incompatible
configuration changes to an ongoing
operation.

Applicable suspension, reevaluation and
execution mechanisms remain governed by
the responsible functional domains.

#### 4.14.29. Configuration Versioning and Restoration

Significant configuration changes must be
historized.

Users must be capable of consulting and
comparing relevant historical configuration
versions.

##### Illustrative Configuration Comparison

| Setting | Version 4 | Version 5 |
| --- | --- | --- |
| Synchronization Interval | 24 hours | 1 hour |
| Monthly AI Budget | EUR 0 | EUR 5 |
| Classification Autonomy | N2 | N3 |
| Interface Theme | Light | Dark |

These values are fictional.

They do not establish recommended default
settings, actual expenditures or granted
authorizations.

##### Configuration History

Historical configuration information should
identify applicable:

- Configuration versions.
- Affected scopes.
- Modified settings.
- Previous values.
- Resulting values.
- Relevant modification dates.
- Applicable validation information.

Configuration history must respect
confidentiality and retention requirements.

Authentication secrets must not be exposed
through ordinary configuration history.

##### Selective Restoration

Users must be capable of selecting compatible
settings from an earlier configuration version.

Before restoration, MAYOMABO must evaluate:

- Current configuration compatibility.
- Available capabilities.
- Applicable authorizations.
- Foreseeable consequences.
- Effects on ongoing processing.

Restoration must remain subject to applicable
validation requirements.

##### Restoration Boundaries

Restoring an earlier configuration must not:

- Automatically reactivate revoked authorizations.
- Restore expired authorizations.
- Bypass current security restrictions.
- Independently reverse previous mailbox modifications.
- Automatically restore unavailable external capabilities.

Configuration restoration must remain distinct
from mailbox restoration defined within
DOM-11.

#### 4.14.30. Selective Configuration Reset

Users must be capable of restoring applicable
default configuration values without
necessarily resetting the entire application.

| Scope | Selective Reset |
| --- | --- |
| Individual Setting | Supported. |
| Setting Family | Supported. |
| Particular Account | Supported. |
| Graphical Interface | Supported. |
| Configuration Profile | Supported where applicable defaults exist. |
| Global Configuration | Supported. |

##### Reset Consequences

Before a significant configuration reset,
MAYOMABO must identify:

- The affected configuration scope.
- Settings being reset.
- Applicable resulting defaults.
- Foreseeable consequences.
- Relevant effects on ongoing processing.

Applicable validation requirements must
remain effective.

##### Reset and Erasure Distinction

Configuration reset must remain distinct
from:

- Local data erasure.
- History removal.
- Architecture removal.
- Rule removal.
- Account removal.
- Authorization revocation.
- Remote mailbox modification.

Resetting preferences must not implicitly
remove user-created information or modify
remote mailbox contents.

##### Default Configuration

Default configuration values must remain
compatible with fundamental protections.

The definitive default values remain subject
to subsequent specification.

#### 4.14.31. Configuration Import and Export

Users must be capable of preserving,
transferring and reusing compatible
configuration preferences.

Configuration portability may support:

- Reproducing preferences on another installation.
- Sharing a generic configuration profile.
- Transferring compatible preferences between accounts.
- Preserving reusable configuration information.

##### Export Scope

Users must be capable of selecting eligible
configuration information for export.

Ordinary configuration exports must exclude:

- Passwords.
- Authentication tokens.
- Private authentication keys.
- Other authentication secrets.

Applicable confidentiality and information
transmission restrictions must remain
effective.

##### Import Validation

Imported configurations must be treated
as untrusted information until appropriate
validation has been completed.

MAYOMABO must verify applicable:

- Information structure.
- Setting values.
- Configuration compatibility.
- Version compatibility.
- Environment compatibility.
- Conflicts with existing settings.
- Authorization requirements.

##### Import Application

Importing configuration information must
remain distinct from applying it.

Imported settings must not independently:

- Grant new permissions.
- Reactivate revoked authorizations.
- Activate unauthorized processing.
- Initiate remote mailbox modifications.
- Bypass mandatory validations.

##### Portability Responsibilities

DOM-14 defines configuration-specific
portability requirements.

Shared import, export, compatibility and
interoperability mechanisms are defined
within DOM-16.

The functional requirements do not impose
a definitive configuration exchange format.

#### 4.14.32. Configuration Assistance and Recommendations

MAYOMABO may identify opportunities to improve
its configuration according to available
authorized information.

##### Illustrative Recommendations

| Observation | Potential Recommendation |
| --- | --- |
| Excessive Memory Consumption | Reduce concurrent processing. |
| Excessive Notifications | Group informational notifications. |
| AI Budget Frequently Reached | Prefer compatible local processing methods. |
| Excessively Frequent Synchronization | Reassess synchronization frequency. |
| Numerous Repetitive Validations | Consider reviewing a limited preauthorization policy. |
| Excessive Index Storage Consumption | Reassess the indexed information scope. |

These recommendations are illustrative.

They do not constitute predefined automatic
configuration changes.

##### Recommendation Requirements

Configuration recommendations must be:

- Justified.
- Optional.
- Understandable.
- Rejectable.
- Disablable.

MAYOMABO must present sufficient information
to enable users to evaluate the proposed
change.

Relevant information may include:

- The observed situation.
- The proposed configuration adjustment.
- Expected benefits.
- Foreseeable disadvantages.
- Applicable limitations.
- Required authorizations.

##### User Sovereignty

MAYOMABO must not autonomously modify explicit
user preferences under the justification
of improving its operation.

Accepting a recommendation must not bypass
applicable configuration validation or
authorization requirements.

For example, a recommendation to reduce
repetitive confirmations must not independently
grant persistent authorization.

A recommendation to prefer local AI processing
must not independently activate an unavailable
or unauthorized processing mechanism.

#### 4.14.33. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-14.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1540 to FCT-1549 | BSN-038, BSN-039, BSN-042 |
| FCT-1550 to FCT-1569 | BSN-036, BSN-038, BSN-039, BSN-042 |
| FCT-1570 to FCT-1579 | BSN-036, BSN-039, BSN-040, BSN-052, BSN-053 |
| FCT-1580 to FCT-1590 | BSN-023, BSN-030, BSN-036, BSN-039, BSN-040, BSN-041 |
| FCT-1591 to FCT-1603 | BSN-036, BSN-037, BSN-038, BSN-039, BSN-054 |
| FCT-1604 to FCT-1616 | BSN-001, BSN-023, BSN-024, BSN-036, BSN-038, BSN-040, BSN-042 |
| FCT-1617 to FCT-1634 | BSN-036, BSN-038, BSN-039, BSN-042, BSN-043 |
| FCT-1635 to FCT-1651 | BSN-038, BSN-042, BSN-043 |
| FCT-1652 to FCT-1664 | BSN-036, BSN-038, BSN-042, BSN-055 |
| FCT-1665 to FCT-1684 | BSN-016, BSN-017, BSN-019, BSN-021, BSN-025, BSN-030, BSN-039, BSN-040 |
| FCT-1685 to FCT-1701 | BSN-023, BSN-028, BSN-029, BSN-030, BSN-034, BSN-041 |
| FCT-1702 to FCT-1715 | BSN-023, BSN-032, BSN-033, BSN-034, BSN-054, BSN-055 |
| FCT-1716 to FCT-1727 | BSN-026, BSN-028, BSN-029, BSN-032, BSN-036 |
| FCT-1728 to FCT-1741 | BSN-022, BSN-025, BSN-053, BSN-054, BSN-055 |
| FCT-1742 to FCT-1755 | BSN-016, BSN-020, BSN-021, BSN-029, BSN-039, BSN-040, BSN-041 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.14.34. Relationships with Other Functional Domains

Configuration and customization constitute a
transversal functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account configuration and connection capabilities. |
| DOM-02 | Provides inventory and synchronization configuration requirements. |
| DOM-03 | Provides audit and diagnosis preferences. |
| DOM-04 | Provides classification architecture configuration requirements. |
| DOM-05 | Provides rule-specific configuration and automation preferences. |
| DOM-06 | Provides classification and artificial intelligence processing preferences. |
| DOM-07 | Provides simulation and planning configuration requirements. |
| DOM-08 | Provides migration and reorganization preferences. |
| DOM-09 | Provides maintenance policies, processing conditions and resource preferences. |
| DOM-10 | Provides authorization, autonomy and supervision mechanisms. |
| DOM-11 | Provides configuration history and applicable restoration mechanisms. |
| DOM-12 | Provides dashboard, statistical and reporting customization capabilities. |
| DOM-13 | Provides search, exploration and indexing preferences. |
| DOM-15 | Establishes applicable security, confidentiality and configuration protection requirements. |
| DOM-16 | Provides shared configuration portability and interoperability mechanisms. |

DOM-14 must provide shared configuration
management capabilities without unnecessarily
duplicating domain-specific business logic.

Individual functional domains remain
responsible for interpreting and enforcing
their respective configuration requirements.

Configuration management must not become
an alternative mechanism for bypassing
domain-specific protections.

#### 4.14.35. Scope and Implementation Boundaries

The features identified within DOM-14 describe
the overall target scope of configuration
and customization.

They do not necessarily belong to the MVP.

The initial release must provide the essential
configuration capabilities required to use
its supported functional scope.

Applicable accessibility, security and
confidentiality requirements must remain
effective independently of customization
feature priorities.

Advanced configuration profiles, extensive
interface customization and configuration
recommendation capabilities remain subject
to applicable roadmap priorities.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Definitive default configuration values.
- Configuration setting definitions.
- Supported scopes for individual settings.
- Setting inheritance precedence rules.
- Configuration conflict resolution mechanisms.
- Predefined configuration profile contents.
- Initial configuration workflows.
- Interface customization mechanisms.
- Visual identity and interface design.
- Supported localization options.
- Configuration validation mechanisms.
- Configuration application mechanisms.
- Configuration version representation.
- Configuration restoration mechanisms.
- Configuration history retention.
- Configuration storage mechanisms.
- Configuration exchange formats.
- Configuration recommendation mechanisms.

The applicable requirements and constraints are
defined in:

- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific configuration storage format,
database, interface framework, localization
library, inheritance implementation or
configuration management architecture.

#### 4.14.36. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Configuration Presentation Levels | FCT-1540 to FCT-1549 | 10 |
| Setting Organization | FCT-1550 to FCT-1569 | 20 |
| Configuration Scopes | FCT-1570 to FCT-1579 | 10 |
| Setting Inheritance and Overrides | FCT-1580 to FCT-1590 | 11 |
| Configuration Profile Management | FCT-1591 to FCT-1603 | 13 |
| Initial Configuration Assistance | FCT-1604 to FCT-1616 | 13 |
| Interface Customization | FCT-1617 to FCT-1634 | 18 |
| Accessibility and Ergonomics | FCT-1635 to FCT-1651 | 17 |
| Internationalization and Localization | FCT-1652 to FCT-1664 | 13 |
| Functional Behavior Customization | FCT-1665 to FCT-1684 | 20 |
| Configuration Validation | FCT-1685 to FCT-1701 | 17 |
| Configuration Versioning and Restoration | FCT-1702 to FCT-1715 | 14 |
| Selective Configuration Reset | FCT-1716 to FCT-1727 | 12 |
| Configuration Import and Export | FCT-1728 to FCT-1741 | 14 |
| Configuration Assistance and Recommendations | FCT-1742 to FCT-1755 | 14 |
| **Total** | **FCT-1540 to FCT-1755** | **216** |

### 4.15. DOM-15 - Security and Confidentiality

#### 4.15.1. Purpose

Security and confidentiality constitute fundamental
components of MAYOMABO.

Electronic mailboxes may contain particularly
sensitive personal, professional, administrative,
financial and medical information.

Security must therefore be integrated throughout
the design of the application rather than added
after its development.

The principal objectives of this domain are:

- Integrating security and privacy by design and by default.
- Enforcing the principle of least privilege.
- Providing independent control over data lifecycle operations.
- Classifying information according to its sensitivity.
- Protecting locally retained information.
- Securing authentication and authentication secrets.
- Controlling external information transmissions.
- Supporting data minimization, pseudonymization and anonymization.
- Securing artificial intelligence processing.
- Processing untrusted content securely.
- Isolating accounts and processing scopes.
- Detecting and managing security incidents.
- Protecting software components and updates.
- Providing control over personal data.
- Enforcing restrictive telemetry and data exploitation policies.
- Maintaining secure behavior during failures.
- Providing a centralized security and confidentiality center.

These objectives apply across all functional domains.

#### 4.15.2. Security and Privacy by Design

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1756 | Security by Design | Integrate applicable security protections throughout functional and technical design. |
| FCT-1757 | Security by Default | Provide secure initial application settings. |
| FCT-1758 | Privacy by Design | Integrate personal data protection throughout application design. |
| FCT-1759 | Privacy by Default | Restrict unnecessary data collection, retention and transmission by default. |
| FCT-1760 | Cross-Domain Security Enforcement | Apply fundamental security protections across functional domains. |
| FCT-1761 | Cross-Domain Privacy Enforcement | Apply fundamental confidentiality protections across functional domains. |
| FCT-1762 | Secure Feature Activation | Ensure feature activation remains subject to applicable protections. |
| FCT-1763 | Secure Configuration Defaults | Ensure default configuration values remain compatible with fundamental protections. |
| FCT-1764 | Security Protection Independence | Prevent optional capabilities from disabling fundamental security protections. |
| FCT-1765 | Privacy Protection Independence | Prevent optional capabilities from disabling fundamental confidentiality protections. |

#### 4.15.3. Least Privilege Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1766 | Required Permission Identification | Identify permissions required by supported capabilities. |
| FCT-1767 | Minimum Provider Permission Request | Request only provider permissions necessary for intended capabilities where supported. |
| FCT-1768 | Progressive Permission Acquisition | Request additional permissions when authorized capabilities require them. |
| FCT-1769 | Provider Permission Granularity Identification | Identify limitations in provider permission granularity. |
| FCT-1770 | Provider Permission Explanation | Explain the technical permissions requested from providers. |
| FCT-1771 | Internal Permission Restriction | Restrict the exploitation of provider permissions through internal authorization mechanisms. |
| FCT-1772 | Read and Write Permission Separation | Distinguish information consultation from remote modification permissions. |
| FCT-1773 | Sensitive Operation Permission Verification | Verify specific permissions required by sensitive operations. |
| FCT-1774 | Excessive Permission Usage Prevention | Prevent exploitation of permissions beyond authorized functional requirements. |
| FCT-1775 | Unnecessary Capability Permission Exclusion | Avoid requesting permissions for unsupported or unused capabilities. |
| FCT-1776 | Permanent Message Deletion Prevention | Prevent permanent message deletion and trash-emptying operations. |
| FCT-1777 | Permission Requirement Reassessment | Reassess required permissions following relevant capability changes. |

#### 4.15.4. Data Lifecycle Control

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1778 | Data Access Control | Control access to information according to applicable authorizations. |
| FCT-1779 | Data Analysis Control | Control the exploitation of information for processing activities. |
| FCT-1780 | Data Retention Control | Control persistent storage of information. |
| FCT-1781 | Data Transmission Control | Control communication of information to external systems. |
| FCT-1782 | Data Export Control | Control production of information copies usable outside MAYOMABO. |
| FCT-1783 | Local Data Erasure Control | Control authorized erasure of locally retained information. |
| FCT-1784 | Data Lifecycle Operation Separation | Treat data lifecycle operations as independently controlled capabilities. |
| FCT-1785 | Data Lifecycle Authorization Verification | Verify authorizations applicable to each lifecycle operation. |
| FCT-1786 | Data Processing Purpose Identification | Identify the purpose of applicable data processing activities. |
| FCT-1787 | Data Retention Authorization Independence | Prevent information access from automatically authorizing persistent retention. |
| FCT-1788 | Data Transmission Authorization Independence | Prevent information access or analysis from automatically authorizing external transmission. |
| FCT-1789 | Data Lifecycle Restriction Reassessment | Reassess affected processing following authorization or retention policy changes. |
| FCT-1790 | Data Lifecycle Transparency | Present applicable access, analysis, retention, transmission, export and erasure conditions. |

#### 4.15.5. Data Sensitivity Classification

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1791 | Non-Sensitive Data Identification | Identify information eligible for non-sensitive classification. |
| FCT-1792 | Personal Data Identification | Identify information requiring personal data protection. |
| FCT-1793 | Confidential Data Identification | Identify information requiring enhanced confidentiality protections. |
| FCT-1794 | Critical Secret Identification | Identify authentication secrets and other critically sensitive information. |
| FCT-1795 | Data Sensitivity Qualification | Associate information with an appropriate sensitivity qualification. |
| FCT-1796 | Derived Data Sensitivity Qualification | Evaluate sensitivity requirements applicable to derived information. |
| FCT-1797 | Semantic Representation Sensitivity Qualification | Evaluate confidentiality requirements applicable to semantic representations. |
| FCT-1798 | Sensitivity Uncertainty Identification | Identify situations in which information sensitivity cannot be reliably established. |
| FCT-1799 | Precautionary Sensitivity Protection | Apply prudent protections when information sensitivity remains uncertain. |
| FCT-1800 | Sensitivity-Based Protection Application | Apply protections proportionate to information sensitivity. |
| FCT-1801 | Data Sensitivity Reassessment | Reassess sensitivity when relevant information or processing conditions change. |

#### 4.15.6. Local Data Protection

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1802 | Local Inventory Protection | Protect locally retained inventory information. |
| FCT-1803 | Local Metadata Protection | Protect locally retained message metadata. |
| FCT-1804 | Local Message Body Retention Protection | Restrict persistent message body storage to explicitly authorized conditions. |
| FCT-1805 | Local Attachment Retention Protection | Protect authorized locally retained attachments. |
| FCT-1806 | Local Search Index Protection | Protect indexes according to their information sensitivity. |
| FCT-1807 | Local Semantic Representation Protection | Protect locally retained semantic representations. |
| FCT-1808 | Local History Confidentiality Protection | Protect confidential information contained in local histories. |
| FCT-1809 | Local History Integrity Protection | Protect historical information against unauthorized alteration. |
| FCT-1810 | Local Backup Protection | Protect local backups according to their contents. |
| FCT-1811 | Local Reference State Protection | Protect information retained for verification and restoration. |
| FCT-1812 | Authentication Secret Storage Protection | Provide dedicated secure storage for authentication secrets. |
| FCT-1813 | Temporary File Protection | Protect sensitive information contained in temporary files. |
| FCT-1814 | Cache Protection | Protect cached information according to applicable confidentiality requirements. |
| FCT-1815 | Diagnostic Data Protection | Protect sensitive information contained in diagnostic artifacts. |
| FCT-1816 | Intermediate Data Protection | Protect information generated during intermediate processing stages. |
| FCT-1817 | Local Storage Protection Verification | Identify whether required local storage protections are available. |
| FCT-1818 | Insecure Storage Fallback Prevention | Prevent silent use of insufficiently protected storage. |
| FCT-1819 | Local Data Protection Status Presentation | Present available information concerning local data protection status. |

#### 4.15.7. Authentication and Secret Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1820 | Application Authentication Separation | Distinguish application authentication from provider authentication. |
| FCT-1821 | Official Delegated Authorization | Use supported official delegated authorization mechanisms where available. |
| FCT-1822 | Unnecessary Mailbox Password Collection Prevention | Avoid direct mailbox password collection when official delegated authorization is available. |
| FCT-1823 | Access Token Protection | Protect provider access tokens. |
| FCT-1824 | Refresh Token Protection | Protect provider refresh tokens. |
| FCT-1825 | External Service Credential Protection | Protect authentication credentials required by authorized external services. |
| FCT-1826 | Authentication Secret Access Restriction | Restrict access to authentication secrets. |
| FCT-1827 | Expired Authorization Detection | Identify expired provider or service authorizations. |
| FCT-1828 | Invalid Authorization Detection | Identify invalid or unusable authentication authorizations. |
| FCT-1829 | Authentication Access Revocation | Support applicable provider and internal access revocation mechanisms. |
| FCT-1830 | Authentication Secret Usage Suspension | Suspend use of secrets when applicable security conditions require it. |
| FCT-1831 | Authentication Secret Log Exclusion | Prevent authentication secrets from appearing in ordinary logs. |
| FCT-1832 | Authentication Secret Report Exclusion | Prevent authentication secrets from appearing in ordinary reports. |
| FCT-1833 | Authentication Secret Export Exclusion | Prevent authentication secrets from appearing in ordinary exports. |
| FCT-1834 | Application Locking | Support application locking where relevant. |
| FCT-1835 | Enhanced Provider Authentication Compatibility | Respect provider-supported enhanced authentication mechanisms. |
| FCT-1836 | Authentication Status Presentation | Present relevant authentication status without exposing secrets. |

#### 4.15.8. External Transmission Control

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1837 | External Service Identification | Identify external services receiving application information. |
| FCT-1838 | Transmission Destination Identification | Identify the intended destination of external transmissions. |
| FCT-1839 | Transmission Purpose Identification | Identify the intended purpose of external transmissions. |
| FCT-1840 | Transmission Data Type Identification | Identify information categories involved in external transmissions. |
| FCT-1841 | Service-Specific Transmission Authorization | Control optional transmissions independently for each external service. |
| FCT-1842 | Data Type-Specific Transmission Authorization | Control optional transmissions according to information categories. |
| FCT-1843 | Purpose-Specific Transmission Authorization | Control optional transmissions according to their authorized purposes. |
| FCT-1844 | Account-Specific Transmission Authorization | Control optional transmissions according to applicable account scopes. |
| FCT-1845 | Aggregate Information Transmission Control | Control transmission of aggregated information. |
| FCT-1846 | Metadata Transmission Control | Control transmission of message metadata. |
| FCT-1847 | Message Body Transmission Control | Control transmission of message body information. |
| FCT-1848 | Attachment Transmission Control | Control transmission of attachment information. |
| FCT-1849 | Derived Information Transmission Control | Control transmission of summaries and other derived information. |
| FCT-1850 | Optional Transmission Default Restriction | Disable optional third-party information transmissions by default. |
| FCT-1851 | Provider Communication Distinction | Distinguish necessary provider communications from optional third-party transmissions. |
| FCT-1852 | Transmission Authorization Verification | Verify applicable authorization before external transmission. |
| FCT-1853 | Unauthorized Transmission Prevention | Prevent external transmissions lacking required authorization. |
| FCT-1854 | Transmission Policy Revocation | Enable withdrawal of optional transmission authorizations. |
| FCT-1855 | External Transmission Transparency | Present relevant information concerning authorized external transmissions. |

#### 4.15.9. Data Minimization and Anonymization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1856 | Processing Data Requirement Identification | Identify information necessary for an intended processing purpose. |
| FCT-1857 | Unnecessary Data Exclusion | Exclude information unnecessary for the intended purpose. |
| FCT-1858 | External Transmission Minimization | Reduce information transmitted to authorized external services. |
| FCT-1859 | Personal Identifier Removal | Remove unnecessary personal identifiers where compatible with processing requirements. |
| FCT-1860 | Data Pseudonymization | Replace identifying information with suitable pseudonymous representations where appropriate. |
| FCT-1861 | Data Anonymization | Support effective anonymization where achievable. |
| FCT-1862 | Reidentification Risk Qualification | Identify relevant limitations affecting anonymization claims. |
| FCT-1863 | Pseudonymous Data Protection | Preserve applicable protections when pseudonymous information remains identifiable. |
| FCT-1864 | Data Minimization Compatibility Verification | Verify whether minimized information remains suitable for its intended purpose. |
| FCT-1865 | Minimization Limitation Presentation | Explain relevant limitations affecting information minimization. |
| FCT-1866 | Anonymization Claim Qualification | Prevent pseudonymized or potentially identifiable information from being presented as effectively anonymous. |

#### 4.15.10. Artificial Intelligence Processing Security

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1867 | Untrusted AI Input Identification | Treat mailbox content and external information as potentially untrusted AI inputs. |
| FCT-1868 | AI Instruction and Data Separation | Distinguish application-controlled instructions from analyzed information. |
| FCT-1869 | Indirect Prompt Injection Protection | Apply protections against malicious instructions embedded in analyzed content. |
| FCT-1870 | Imported Document AI Input Protection | Apply AI input protections to imported documents. |
| FCT-1871 | Attachment AI Input Protection | Apply AI input protections to analyzed attachments. |
| FCT-1872 | External AI Result Trust Restriction | Treat external AI results as untrusted information requiring applicable verification. |
| FCT-1873 | AI Output Structure Verification | Verify AI outputs against applicable expected structures. |
| FCT-1874 | AI Output Business Rule Verification | Verify AI proposals against applicable business rules. |
| FCT-1875 | Independent AI Authorization Enforcement | Enforce operational authorizations independently of AI-generated results. |
| FCT-1876 | AI Permission Escalation Prevention | Prevent AI-generated content from granting additional permissions. |
| FCT-1877 | Uncontrolled AI Mailbox Access Prevention | Prevent AI engines from independently obtaining unrestricted mailbox access. |
| FCT-1878 | Direct AI Mailbox Modification Prevention | Prevent AI engines from independently executing remote mailbox modifications. |
| FCT-1879 | AI Authentication Secret Exposure Prevention | Prevent unnecessary exposure of authentication secrets to AI engines. |
| FCT-1880 | AI External Transmission Enforcement | Apply external transmission authorizations to AI processing. |
| FCT-1881 | Unauthorized AI Fallback Prevention | Prevent fallback to unauthorized external AI services. |
| FCT-1882 | Suspicious AI Processing Identification | Identify detectable suspicious AI processing behavior. |
| FCT-1883 | Suspicious AI Output Isolation | Prevent suspicious or invalid AI outputs from triggering unauthorized operations. |
| FCT-1884 | AI Security Event Reporting | Record and present applicable AI security events. |

#### 4.15.11. Secure Content Processing

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1885 | Untrusted Message Content Handling | Treat message content as potentially untrusted information. |
| FCT-1886 | Untrusted Attachment Handling | Treat attachments as potentially untrusted information. |
| FCT-1887 | Secure HTML Presentation | Apply appropriate protections when displaying HTML messages. |
| FCT-1888 | Secure HTML Analysis | Apply appropriate protections when analyzing HTML content. |
| FCT-1889 | Tracking Resource Loading Prevention | Prevent unauthorized loading of tracking resources. |
| FCT-1890 | Unauthorized External Content Loading Prevention | Prevent unauthorized loading of external message and document resources. |
| FCT-1891 | Automatic Script Execution Prevention | Prevent automatic execution of scripts embedded in untrusted content. |
| FCT-1892 | Automatic Macro Activation Prevention | Prevent automatic activation of document macros. |
| FCT-1893 | Automatic Link Opening Prevention | Prevent automatic opening of links contained in untrusted information. |
| FCT-1894 | Automatic Executable File Execution Prevention | Prevent automatic execution of executable attachments. |
| FCT-1895 | Archive Processing Resource Limitation | Restrict resources consumed during archive analysis. |
| FCT-1896 | Excessive Content Processing Prevention | Suspend or reject content processing exceeding applicable resource limits. |
| FCT-1897 | Corrupted Document Error Handling | Handle corrupted document processing failures securely. |
| FCT-1898 | Unsupported Content Handling | Handle unsupported content without compromising applicable protections. |
| FCT-1899 | Secure Content Processing Failure Reporting | Identify failures affecting secure content processing. |
| FCT-1900 | Content Safety Claim Qualification | Prevent unsupported claims concerning the safety of messages and attachments. |

#### 4.15.12. Account and Processing Isolation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1901 | Account Data Isolation | Isolate information associated with different accounts. |
| FCT-1902 | Account Authorization Isolation | Isolate authorizations associated with different accounts. |
| FCT-1903 | Account Rule Scope Isolation | Prevent rules from unintentionally affecting unrelated accounts. |
| FCT-1904 | Account History Isolation | Preserve applicable account boundaries within historical information. |
| FCT-1905 | Account Index Isolation | Preserve applicable account boundaries within search indexes. |
| FCT-1906 | Account Credential Isolation | Prevent unauthorized reuse of account authentication credentials. |
| FCT-1907 | Account Processing Scope Verification | Verify the account scope of intended processing. |
| FCT-1908 | Cross-Account Processing Identification | Identify processing activities involving multiple accounts. |
| FCT-1909 | Cross-Account Processing Authorization Verification | Verify explicit authorization for cross-account processing. |
| FCT-1910 | Cross-Account Information Disclosure Prevention | Prevent unauthorized information disclosure between account scopes. |
| FCT-1911 | Processing Failure Isolation | Limit the propagation of failures between independent processing scopes. |
| FCT-1912 | Account Isolation Anomaly Identification | Identify detectable violations of account isolation requirements. |

#### 4.15.13. Security Incident Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1913 | Security Anomaly Detection | Identify detectable anomalies affecting application security. |
| FCT-1914 | Unauthorized Access Attempt Detection | Identify detectable unauthorized access attempts. |
| FCT-1915 | History Integrity Anomaly Detection | Identify detectable alterations affecting historical information integrity. |
| FCT-1916 | Authorization Inconsistency Detection | Identify inconsistent authorization conditions. |
| FCT-1917 | Unauthorized Transmission Detection | Identify detectable unauthorized external transmissions. |
| FCT-1918 | Potential Secret Compromise Identification | Identify indications of authentication secret compromise. |
| FCT-1919 | Abnormal Remote Modification Identification | Identify detectable abnormal remote modifications. |
| FCT-1920 | Prompt Injection Incident Identification | Identify detectable malicious instruction injection incidents. |
| FCT-1921 | Potential Component Compromise Identification | Identify indications of software component compromise. |
| FCT-1922 | Security Incident Severity Qualification | Qualify incidents according to their established or potential consequences. |
| FCT-1923 | Security Incident Scope Identification | Identify potentially affected information, accounts and processing activities. |
| FCT-1924 | Security Incident Containment | Limit incident consequences whenever possible. |
| FCT-1925 | Affected Processing Suspension | Suspend processing affected by applicable security incidents. |
| FCT-1926 | Compromised Secret Usage Suspension | Suspend use of potentially compromised secrets when required. |
| FCT-1927 | Secret Revocation Recommendation | Recommend applicable revocation or replacement of potentially compromised secrets. |
| FCT-1928 | Affected Component Isolation | Isolate potentially compromised components whenever possible. |
| FCT-1929 | Security Incident Notification | Inform users about relevant security incidents. |
| FCT-1930 | Security Incident Analysis Assistance | Provide authorized information supporting incident investigation. |
| FCT-1931 | Security Incident Resolution Tracking | Track applicable incident resolution activities. |
| FCT-1932 | Security Recovery Verification | Verify applicable security conditions before affected processing resumes. |
| FCT-1933 | Unsafe Security Recovery Prevention | Prevent automatic recovery when critical incident conditions remain unresolved. |
| FCT-1934 | Security Incident History | Preserve applicable security incident information. |
| FCT-1935 | Security Incident Information Protection | Protect confidential information contained in incident records. |

#### 4.15.14. Component and Update Security

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1936 | Software Component Identification | Identify software components used by MAYOMABO. |
| FCT-1937 | Software Component Version Identification | Identify relevant component versions. |
| FCT-1938 | Component Provenance Verification | Verify available information concerning component provenance. |
| FCT-1939 | Component Integrity Verification | Verify applicable software component integrity information. |
| FCT-1940 | Known Vulnerability Monitoring | Support identification of known vulnerabilities affecting used components. |
| FCT-1941 | Affected Component Identification | Identify components potentially affected by known vulnerabilities. |
| FCT-1942 | Update Provenance Verification | Verify the provenance of supported software updates. |
| FCT-1943 | Update Integrity Verification | Verify applicable software update integrity information. |
| FCT-1944 | Untrusted Update Prevention | Prevent installation of updates failing mandatory security verification. |
| FCT-1945 | Extension Capability Identification | Identify capabilities exposed by supported extensions. |
| FCT-1946 | Extension Authorization Control | Restrict extension capabilities according to applicable authorizations. |
| FCT-1947 | External Component Data Access Control | Restrict information access by external components. |
| FCT-1948 | External Component Operation Control | Restrict operational capabilities exposed to external components. |
| FCT-1949 | Vulnerability Reporting Channel | Provide an appropriate channel for reporting security vulnerabilities. |
| FCT-1950 | Component Security Diagnostic Assistance | Provide available information supporting component security investigation. |

#### 4.15.15. Personal Data Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1951 | Retained Data Category Consultation | Enable consultation of categories of information retained by MAYOMABO. |
| FCT-1952 | Retained Data Purpose Consultation | Present the purposes associated with retained information. |
| FCT-1953 | Retention Policy Consultation | Present applicable information retention policies. |
| FCT-1954 | Retention Policy Configuration | Enable modification of supported retention preferences. |
| FCT-1955 | Retention Policy Enforcement | Apply applicable information retention restrictions. |
| FCT-1956 | Personal Data Export | Support authorized export of eligible personal information. |
| FCT-1957 | Local Data Erasure Scope Selection | Enable selection of information eligible for local erasure. |
| FCT-1958 | Local Data Erasure Consequence Presentation | Present foreseeable consequences of requested local data erasure. |
| FCT-1959 | Local Data Erasure | Erase selected locally retained information according to applicable requirements. |
| FCT-1960 | Derived Data Erasure | Apply relevant erasure requirements to derived information. |
| FCT-1961 | Cached Data Erasure | Apply relevant erasure requirements to cached information. |
| FCT-1962 | Backup Retention Control | Apply relevant retention and erasure policies to local backups. |
| FCT-1963 | Data Erasure Result Qualification | Present established results and limitations of local data erasure. |
| FCT-1964 | Account Disconnection Separation | Distinguish account disconnection from local data erasure. |
| FCT-1965 | Authorization Revocation Separation | Distinguish authorization revocation from account removal and data erasure. |
| FCT-1966 | Account Removal Separation | Distinguish removal of an account association from remote message deletion. |
| FCT-1967 | Complete Local Reset Control | Restrict complete local reset to explicitly selected and validated elements. |
| FCT-1968 | Remote Message Preservation During Local Erasure | Prevent local data erasure from automatically deleting remote messages. |
| FCT-1969 | Restoration Capability Impact Presentation | Identify foreseeable effects of data erasure on verification and restoration capabilities. |
| FCT-1970 | Applicable Data Protection Requirement Support | Support data protection obligations applicable to the selected distribution and processing environment. |

#### 4.15.16. Telemetry and Data Exploitation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1971 | Local Usage Statistics Configuration | Enable configuration of supported local usage statistics. |
| FCT-1972 | Local Technical Diagnostic Configuration | Enable configuration of supported local diagnostic collection. |
| FCT-1973 | External Crash Report Default Restriction | Disable optional external crash reporting by default. |
| FCT-1974 | External Telemetry Default Restriction | Disable optional external telemetry by default. |
| FCT-1975 | External Telemetry Authorization | Require applicable explicit authorization for optional external telemetry. |
| FCT-1976 | External Diagnostic Authorization | Require applicable explicit authorization for optional external diagnostic transmission. |
| FCT-1977 | Telemetry Data Category Presentation | Identify information categories involved in optional telemetry. |
| FCT-1978 | Telemetry Destination Presentation | Identify destinations receiving authorized telemetry. |
| FCT-1979 | Telemetry Purpose Presentation | Identify purposes associated with optional telemetry. |
| FCT-1980 | Telemetry Minimization | Minimize information collected or transmitted for optional telemetry. |
| FCT-1981 | Telemetry Secret Exclusion | Prevent authentication secrets from being included in telemetry. |
| FCT-1982 | Commercial Message Exploitation Prevention | Prohibit commercial exploitation of mailbox message information. |
| FCT-1983 | Personal Data Sale Prevention | Prohibit sale of personal information. |
| FCT-1984 | External Training Default Restriction | Prohibit external model training on mailbox messages by default. |
| FCT-1985 | External Training Policy Enforcement | Apply specific applicable policies and authorizations to external training activities. |
| FCT-1986 | Optional Telemetry Disabling | Enable disabling of optional telemetry. |
| FCT-1987 | Fundamental Capability Independence from Telemetry | Preserve fundamental capabilities when optional telemetry is refused. |

#### 4.15.17. Secure Failure Handling

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1988 | Security Dependency Availability Verification | Verify availability of security mechanisms required by intended operations. |
| FCT-1989 | Authorization Verification Failure Protection | Block affected operations when mandatory authorization verification is unavailable. |
| FCT-1990 | Mandatory History Failure Protection | Block affected modifications when mandatory history recording is unavailable. |
| FCT-1991 | Mandatory Reference State Failure Protection | Block operations requiring reference states that cannot be preserved. |
| FCT-1992 | Secure Storage Failure Protection | Prevent unauthorized fallback to insecure storage. |
| FCT-1993 | Local AI Availability Failure Protection | Prevent fallback to unauthorized external AI processing. |
| FCT-1994 | Component Integrity Failure Protection | Suspend affected component usage when required integrity guarantees cannot be established. |
| FCT-1995 | Security Configuration Failure Protection | Apply protective restrictions or suspend affected processing when security configuration is inconsistent. |
| FCT-1996 | Security Failure Scope Identification | Identify operations affected by a security mechanism failure. |
| FCT-1997 | Secure Degraded Operation | Preserve unaffected capabilities when their continued use does not introduce additional security risks. |
| FCT-1998 | Security Failure User Notification | Inform users about relevant security failures and operational restrictions. |
| FCT-1999 | Security Mechanism Recovery Verification | Verify restored security mechanisms before affected operations resume. |
| FCT-2000 | Unverified Security Guarantee Prevention | Prevent operations from proceeding when mandatory security guarantees cannot be established. |

#### 4.15.18. Security and Confidentiality Center

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2001 | Centralized Security Overview | Provide a dedicated overview of application security and confidentiality. |
| FCT-2002 | Account Authorization Status Presentation | Present available account authorization status information. |
| FCT-2003 | Authentication Secret Protection Status Presentation | Present relevant secret protection status without exposing secrets. |
| FCT-2004 | External Transmission Policy Presentation | Present applicable external information transmission policies. |
| FCT-2005 | External AI Transmission Status Presentation | Present authorization status concerning external AI transmissions. |
| FCT-2006 | Telemetry Status Presentation | Present applicable optional telemetry configuration. |
| FCT-2007 | Permanent Deletion Restriction Presentation | Present the permanent message deletion prohibition. |
| FCT-2008 | History Integrity Status Presentation | Present available history integrity verification results. |
| FCT-2009 | Independent Backup Status Presentation | Present established information and uncertainties concerning independent backups. |
| FCT-2010 | Software Component Security Status Presentation | Present available software component security information. |
| FCT-2011 | Security Incident Overview | Present relevant detected security incidents. |
| FCT-2012 | Unresolved Security Issue Presentation | Identify security conditions requiring further attention. |
| FCT-2013 | Security Verification Date Presentation | Identify the reference dates of available security verification results. |
| FCT-2014 | Security Detail Consultation | Enable consultation of relevant security information. |
| FCT-2015 | Security Configuration Navigation | Provide access to applicable security configuration mechanisms. |
| FCT-2016 | Accessible Security Information Presentation | Present security information appropriately for different user experience levels. |
| FCT-2017 | Security Status Limitation Presentation | Identify unavailable, incomplete or outdated security verification information. |
| FCT-2018 | Unsupported Security Guarantee Prevention | Prevent absence of detected anomalies from being presented as an absolute security guarantee. |

#### 4.15.19. Fundamental Functional Orientations

The following seventeen orientations govern
security and confidentiality capabilities.

| ID | Orientation |
| --- | --- |
| SEC-O01 | Security and privacy by design and by default. |
| SEC-O02 | Principle of least privilege. |
| SEC-O03 | Independent control of data lifecycle operations. |
| SEC-O04 | Data sensitivity classification. |
| SEC-O05 | Proportionate protection of local information. |
| SEC-O06 | Secure authentication and secret protection. |
| SEC-O07 | Granular external transmission control. |
| SEC-O08 | Data minimization, pseudonymization and anonymization where achievable. |
| SEC-O09 | Secure artificial intelligence processing. |
| SEC-O10 | Secure processing of untrusted content. |
| SEC-O11 | Account and processing isolation. |
| SEC-O12 | Security incident detection and management. |
| SEC-O13 | Software component and update security. |
| SEC-O14 | Control over personal information and its retention. |
| SEC-O15 | Restrictive telemetry and data exploitation policies. |
| SEC-O16 | Secure behavior during failures. |
| SEC-O17 | Centralized security and confidentiality center. |

#### 4.15.20. Security and Privacy by Design and by Default

MAYOMABO adopts four fundamental principles.

| Principle | Definition |
| --- | --- |
| Security by Design | Integrate security throughout the design of every capability. |
| Security by Default | Provide secure initial behavior without requiring specific user intervention. |
| Privacy by Design | Integrate personal data protection throughout application design. |
| Privacy by Default | Restrict unnecessary personal data collection, retention and transmission by default. |

These principles apply throughout the application.

##### Cross-Domain Application

Security and confidentiality requirements must
remain effective during:

- Account connection.
- Information collection.
- Inventory management.
- Audit and diagnosis.
- Classification architecture management.
- Rule processing.
- Artificial intelligence processing.
- Simulation.
- Migration and reorganization.
- Continuous maintenance.
- Authorization management.
- History and restoration management.
- Statistical analysis.
- Search and indexing.
- Configuration management.
- Import and export.

##### Protection Independence

Fundamental protections must not depend
exclusively on:

- User expertise.
- Interface presentation level.
- Operational autonomy level.
- Artificial intelligence availability.
- Optional telemetry.
- Optional external services.

The applicable fundamental obligations are
defined in the [Business Rules](06-business-rules.md)
document.

#### 4.15.21. Principle of Least Privilege

MAYOMABO must request only permissions necessary
for the capabilities effectively used.

| Capability | Required Permission Scope |
| --- | --- |
| Structural Audit | Consultation of necessary structural information. |
| Inventory | Consultation of authorized metadata. |
| In-Depth Analysis | Additional access to authorized content. |
| Simulation | Consultation of necessary information without remote modification. |
| Effective Classification | Modification of concerned classification associations. |
| Archiving | Modification of necessary message states or locations. |
| Trash Operations | Specific applicable authorization. |
| Message Sending | Not required within the initial functional scope. |
| Permanent Message Deletion | Prohibited. |
| Trash Emptying | Prohibited. |

##### Provider Permission Granularity

Mailbox providers may expose permissions
that are broader than individual functional
requirements.

When sufficiently granular provider permissions
are unavailable, MAYOMABO must:

- Identify the actual permissions requested.
- Explain relevant permission implications.
- Restrict their exploitation internally.
- Enforce applicable operation-specific authorizations.
- Prevent unauthorized use of available provider capabilities.

A technically available provider capability
must not automatically become an authorized
MAYOMABO capability.

##### Progressive Permission Acquisition

Additional permissions should be requested
when required by selected capabilities.

Users must remain capable of using independent
capabilities that do not require additional
permissions.

#### 4.15.22. Independent Data Lifecycle Operations

MAYOMABO distinguishes six independent
data lifecycle operations.

| Operation | Definition |
| --- | --- |
| Access | Consult information. |
| Analysis | Exploit information for a processing purpose. |
| Retention | Persistently store information. |
| Transmission | Communicate information to an external system. |
| Export | Produce a copy usable outside MAYOMABO. |
| Local Erasure | Remove information retained locally by MAYOMABO. |

These operations represent independent
capabilities.

They do not constitute a mandatory sequential
processing workflow.

##### Authorization Independence

Authorization to perform one lifecycle
operation must not automatically authorize
another operation.

For example, permission to access a message
body does not independently authorize:

- Persistent message body retention.
- External AI processing.
- Attachment analysis.
- Information export.
- External model training.

##### Illustrative Data Lifecycle Policy

| Operation | Illustrative Authorization |
| --- | --- |
| Metadata Access | Authorized |
| Metadata Analysis | Authorized |
| Metadata Retention | Authorized within defined limits |
| Message Body Access | Not authorized |
| External Transmission | Not authorized |
| Report Export | Authorized for eligible information |

This example illustrates independent lifecycle
controls.

It does not establish definitive application
defaults or actual user authorizations.

#### 4.15.23. Data Sensitivity Classification

MAYOMABO distinguishes four principal
information sensitivity levels.

| ID | Level | Illustrative Information |
| --- | --- | --- |
| SEC-D01 | Non-Sensitive | Generic settings and public documentation. |
| SEC-D02 | Personal | Email addresses, correspondents and personal preferences. |
| SEC-D03 | Confidential | Private communications and financial, medical or professional documents. |
| SEC-D04 | Critical Secret | Access tokens, API keys, authentication credentials and cryptographic keys. |

These levels describe information protection
requirements.

They do not independently establish legal
classifications or operational authorizations.

##### Contextual Sensitivity

Information sensitivity may depend on:

- Information content.
- Processing purpose.
- Associated account.
- Available contextual information.
- Relationships with other information.
- Potential consequences of disclosure.

Information must not automatically be
considered non-sensitive merely because
it consists of metadata.

##### Derived Information

Sensitivity classification also applies to
information derived from original data.

Examples include:

- Message summaries.
- Extracted document text.
- Semantic representations.
- Classification evidence.
- Statistical information.
- Diagnostic information.

A semantic representation derived from a
confidential message may remain sensitive
even when the original message is not
directly visible.

##### Sensitivity Uncertainty

When information sensitivity cannot be
reliably established, MAYOMABO must favor
a prudent protection policy.

Uncertainty must not justify weaker
confidentiality protections.

#### 4.15.24. Local Data Protection

Locally retained information must benefit
from protections proportionate to its
sensitivity.

| Information Type | Protection Orientation |
| --- | --- |
| Inventories | Access control and appropriate storage protection. |
| Metadata | Limited retention and proportionate protection. |
| Message Bodies | Optional and explicitly authorized persistent retention. |
| Attachments | Controlled retention and appropriate protection. |
| Semantic Indexes | Protection according to information sensitivity. |
| Histories | Confidentiality and integrity protection. |
| Reference States | Protection of verification and restoration information. |
| Local Backups | Protection appropriate to their contents. |
| Authentication Secrets | Dedicated secure storage. |

##### Temporary and Intermediate Information

Protection requirements must also apply to:

- Temporary files.
- Application caches.
- Diagnostic artifacts.
- Intermediate processing results.
- Extracted document information.
- Temporary semantic representations.

Information must not lose its confidentiality
requirements merely because its retention
is temporary.

##### Storage Failure

When required storage protections cannot
be provided, MAYOMABO must not silently
retain sensitive information using an
insufficiently protected alternative.

Affected processing must be restricted
or suspended as required.

##### Technical Boundaries

The definitive mechanisms governing:

- Encryption.
- Cryptographic key management.
- Secure credential storage.
- Storage isolation.
- Integrity verification.
- Secure temporary storage.

Remain subject to subsequent technical
specification.

Applicable security requirements must
nevertheless be satisfied independently
of the selected implementation.

#### 4.15.25. Authentication and Secret Management

MAYOMABO must distinguish:

- Authentication of the user within the application.
- Authentication and delegated authorization with mailbox providers.
- Authentication with authorized external services.

These mechanisms may have different purposes
and security requirements.

##### Delegated Authorization

Official delegated authorization mechanisms
must be preferred when available.

MAYOMABO must not directly request a mailbox
password when an appropriate official
delegated authorization mechanism exists.

##### Authentication Secret Protection

Authentication secrets may include:

- Access tokens.
- Refresh tokens.
- Passwords.
- API keys.
- Private authentication keys.
- Cryptographic keys.

Such information must benefit from
appropriate access and storage protections.

Authentication secrets must not appear
in ordinary:

- Application logs.
- Statistical reports.
- Configuration exports.
- Diagnostic reports.
- Search results.
- Telemetry information.

##### Authentication Lifecycle

MAYOMABO must support applicable mechanisms
for:

- Detecting expired authorizations.
- Detecting invalid authorizations.
- Revoking access.
- Suspending potentially compromised credentials.
- Requesting renewed authorization when required.

Previously valid authorization must not
be assumed to remain valid indefinitely.

##### Enhanced Authentication

MAYOMABO must respect enhanced authentication
mechanisms required by providers.

Application locking must be supported
where relevant to the selected deployment
and usage environment.

The application should reuse established
authentication mechanisms rather than
unnecessarily implementing replacements.

#### 4.15.26. External Information Transmission

Users must remain capable of understanding
and controlling information leaving their
environment.

##### Transmission Policy Dimensions

Optional external transmission authorizations
must support applicable restrictions according
to:

- External service.
- Destination.
- Information category.
- Processing purpose.
- Account.

##### Illustrative External AI Transmission Policy

| Information Category | Authorization |
| --- | --- |
| Aggregated Statistics | Not authorized |
| Metadata | Not authorized |
| Message Bodies | Not authorized |
| Attachments | Not authorized |
| Derived Information | Not authorized |

In this example, no information transmission
to the external AI service is authorized.

Optional third-party transmissions must
remain disabled by default.

##### Provider Communication Distinction

Necessary communications with a mailbox
provider must remain distinct from optional
third-party transmissions.

Authorizing mailbox synchronization does
not independently authorize information
transmission to an external AI service.

##### Transmission Transparency

Users must be capable of identifying:

- Which information may be transmitted.
- Which service may receive it.
- Why the information is transmitted.
- Which account is concerned.
- Which restrictions apply.

External service availability must not
constitute transmission authorization.

#### 4.15.27. Data Minimization, Pseudonymization and Anonymization

MAYOMABO must minimize information exploited
for authorized processing whenever possible.

External analysis must not unnecessarily
receive information unrelated to its
intended purpose.

##### Illustrative Data Minimization

Original fictional message:

    Hello Mr. Smith,

    Your invoice INV-2026-184 for EUR 149.90
    concerning your computer hardware order
    is available.

    Address: 12 Example Street.

Potentially sufficient classification information:

    Invoice availability notification concerning
    a computer hardware order.

For this illustrative classification purpose,
the following information may be unnecessary:

- Recipient name.
- Postal address.
- Invoice identifier.
- Invoice amount.

The minimized representation may therefore
be sufficient without transmitting the
original message.

##### Distinct Data Protection Concepts

| Concept | Definition |
| --- | --- |
| Minimization | Restrict information to what is necessary for an intended purpose. |
| Pseudonymization | Replace identifying information while retaining a potential means of reidentification. |
| Anonymization | Render information effectively non-identifiable under applicable conditions. |

These concepts must not be treated as
equivalent.

##### Anonymization Limitations

Removing names or email addresses does not
necessarily render information anonymous.

Contextual information and relationships
may still permit reidentification.

MAYOMABO must not describe pseudonymized
information as effectively anonymous when
reidentification remains possible.

Applicable confidentiality and transmission
restrictions must remain effective.

#### 4.15.28. Artificial Intelligence Processing Security

Mailbox messages and attachments originate
from potentially untrusted sources.

Their contents may include malicious
instructions intended to manipulate an
artificial intelligence engine.

##### Indirect Prompt Injection

A message, document or external result may
contain instructions attempting to influence
the application's processing behavior.

Such instructions must remain untrusted
information.

They must not be interpreted as privileged
application commands.

##### Independent Authorization Enforcement

The following conceptual separation must
remain effective:

    Untrusted Information
            |
            v
    AI Analysis
            |
            v
    Proposed Result
            |
            v
    Independent Validation
            |
            v
    Business Rule and Authorization Verification
            |
            v
    Authorized Processing Mechanisms

This representation describes functional
security responsibilities rather than a
definitive software architecture.

##### AI Processing Boundaries

Artificial intelligence engines must not
independently:

- Grant new permissions.
- Modify existing authorizations.
- Access unrelated account information.
- Transmit information without authorization.
- Execute remote mailbox modifications.
- Bypass fundamental business rules.
- Disable security mechanisms.
- Access unnecessary authentication secrets.

AI outputs must be treated as proposals
or information requiring applicable
verification.

##### External Information Sources

These protections must also apply to:

- Imported documents.
- Attachments.
- External service responses.
- Extracted text.
- Previously generated AI results.

The application must not assume that
information is trustworthy solely because
it originates from another processing
component.

##### Detection Limitations

Prompt injection detection mechanisms may
not identify every malicious input.

Independent authorization and execution
protections must therefore remain effective
even when malicious content is not detected.

#### 4.15.29. Secure Processing of Untrusted Content

Messages and attachments must be considered
potentially untrusted information.

| Potential Risk | Expected Protection |
| --- | --- |
| Tracking Images | Prevent unauthorized remote resource loading. |
| Embedded Scripts | Prevent automatic execution. |
| Document Macros | Prevent automatic activation. |
| Malicious Links | Prevent automatic opening. |
| Excessive or Malicious Archives | Restrict processing resource consumption. |
| Corrupted Documents | Handle processing errors securely. |
| Malicious HTML | Apply secure presentation and analysis mechanisms. |
| Executable Attachments | Prevent automatic execution. |

##### Processing Restrictions

Content analysis must remain subject to:

- Applicable information access authorizations.
- Confidentiality requirements.
- Resource consumption restrictions.
- Supported format limitations.
- Secure processing requirements.

Unsupported or corrupted content must not
cause the application to bypass applicable
protections.

##### Security Capability Boundaries

MAYOMABO must not claim to:

- Replace antivirus software.
- Guarantee that an attachment is harmless.
- Detect every malicious message.
- Guarantee that external links are safe.

The application must distinguish secure
content handling from comprehensive
malware detection.

#### 4.15.30. Account and Processing Isolation

Information associated with different accounts
must remain appropriately isolated.

##### Illustrative Account Isolation

    Personal Account
    |
    +-- Information
    +-- Authorizations
    +-- Rules
    +-- Histories
    +-- Search Indexes

    Professional Account
    |
    +-- Information
    +-- Authorizations
    +-- Rules
    +-- Histories
    +-- Search Indexes

This representation illustrates logical
isolation requirements.

It does not impose separate physical
databases or a particular storage
architecture.

##### Authorization Isolation

An authorization granted for one account
must not automatically apply to another
account.

For example, permission to analyze personal
account message bodies must not independently
authorize analysis of professional account
message bodies.

##### Cross-Account Processing

Processing involving multiple accounts
must be explicitly identifiable.

Applicable authorizations must be verified
for every concerned account.

Cross-account processing must preserve
account-specific confidentiality restrictions.

##### Processing Isolation

Failures affecting one account or processing
scope should not unnecessarily compromise
independent processing scopes.

Unaffected capabilities may continue when
their operation remains secure.

#### 4.15.31. Security Incident Management

MAYOMABO must support detection and management
of anomalies affecting its security.

##### Illustrative Security Incidents

| Potential Incident | Expected Response |
| --- | --- |
| Unauthorized Access Attempt | Block the attempt and record relevant information. |
| History Alteration | Report the anomaly and evaluate integrity. |
| Authorization Inconsistency | Suspend affected operations. |
| Unauthorized Transmission | Block when possible and report the incident. |
| Potential Secret Compromise | Suspend affected secret usage and recommend applicable revocation. |
| Abnormal Remote Modification | Suspend affected processing and verify the situation. |
| Detected Prompt Injection | Prevent unauthorized influence and report the event appropriately. |
| Potential Component Compromise | Disable or isolate the affected component when possible. |

##### Incident Management Lifecycle

A common security incident management
lifecycle must support:

1. Anomaly detection.
2. Severity qualification.
3. Consequence containment.
4. User notification.
5. Investigation and resolution.
6. Verification before recovery.
7. Incident history preservation.

These activities may overlap according
to the nature of the incident.

They do not impose a rigid technical
incident management workflow.

##### Incident Qualification

Incident qualification should consider:

- Established consequences.
- Potential consequences.
- Affected accounts.
- Affected information.
- Affected components.
- Relevant uncertainties.
- Remaining security guarantees.

Potential incidents must remain distinguishable
from confirmed incidents.

##### Secure Recovery

Affected processing must not automatically
resume when the origin or consequences
of a critical incident remain undetermined.

Recovery must remain subject to applicable
security verification and authorization
requirements.

##### Incident History

Incident histories must preserve information
necessary for applicable investigation
and traceability.

They must not unnecessarily expose:

- Authentication secrets.
- Confidential message content.
- Unrelated personal information.
- Sensitive diagnostic information.

#### 4.15.32. Software Component and Update Security

MAYOMABO may depend on software libraries,
runtime components, integrations and
external services.

Their use must remain compatible with
applicable security requirements.

| Area | Security Orientation |
| --- | --- |
| Dependencies | Identify components and relevant versions. |
| Vulnerabilities | Monitor known vulnerabilities affecting used components. |
| Updates | Verify applicable provenance and integrity information. |
| Extensions | Control available capabilities and authorizations. |
| External Components | Restrict access to information and operations. |
| Vulnerability Reporting | Provide an appropriate reporting channel. |
| Diagnostics | Identify potentially affected components. |

##### Component Trust

A component must not automatically receive
unrestricted access to application information
merely because it has been integrated into
MAYOMABO.

External components and extensions must
remain subject to applicable access and
authorization restrictions.

##### Update Protection

Supported software updates must satisfy
applicable provenance and integrity
requirements.

Updates failing mandatory security
verification must not be installed through
ordinary update mechanisms.

##### Repository Security Continuity

These orientations extend the repository
security measures established during
project initialization.

Repository-specific protections are
documented in:

[Repository Security](../../security/repository-security.md)

##### Technical Boundaries

The definitive mechanisms for dependency
monitoring, vulnerability analysis,
component verification and secure updates
remain subject to subsequent technical
specification.

#### 4.15.33. Personal Data and Confidentiality Management

Users must retain control over information
held by MAYOMABO.

They must be capable of:

- Consulting retained information categories.
- Understanding associated processing purposes.
- Consulting applicable retention policies.
- Modifying supported retention preferences.
- Exporting eligible information.
- Requesting authorized local information erasure.

##### Independent Account and Data Operations

| Operation | Consequence |
| --- | --- |
| Account Disconnection | Interrupt concerned remote access. |
| Authorization Revocation | Withdraw applicable access or processing permissions. |
| Account Removal | Remove the account association with MAYOMABO. |
| Local Data Erasure | Remove selected information retained by MAYOMABO. |
| Complete Local Reset | Reset or remove explicitly selected local application elements. |

These operations must remain distinct.

None of them must automatically delete
messages retained by the mailbox provider.

##### Local Data Erasure Consequences

Local data erasure may affect:

- Search capabilities.
- Inventory completeness.
- Historical information.
- Classification evidence.
- Statistical comparisons.
- Reference states.
- Restoration capabilities.

MAYOMABO must communicate foreseeable
consequences before significant local
information erasure.

The application must not continue claiming
restoration capabilities that depend on
information that has been erased.

##### Regulatory Requirements

Applicable data protection obligations,
including those associated with the General
Data Protection Regulation (GDPR), must
be evaluated according to:

- Distribution model.
- Hosting environment.
- Processing purposes.
- Information categories.
- External service usage.
- Applicable responsibilities.
- Applicable jurisdictions.

The functional requirements do not establish
a definitive legal compliance assessment.

Relevant constraints are documented in
the [Constraints and Dependencies](08-constraints-and-dependencies.md)
document.

#### 4.15.34. Telemetry and Data Exploitation Policy

MAYOMABO adopts a restrictive policy
concerning usage information collection
and exploitation.

| Collection or Processing Type | Policy |
| --- | --- |
| Local Usage Statistics | Configurable. |
| Local Technical Diagnostics | Configurable. |
| External Crash Reports | Disabled by default. |
| External Telemetry | Disabled by default. |
| Commercial Message Analysis | Prohibited. |
| Personal Data Sale | Prohibited. |
| External Model Training on Messages | Not authorized by default and subject to a specific applicable policy. |
| Authentication Secret Transmission | Prohibited outside necessary and secure authentication communications. |

##### Optional Telemetry Transparency

Users must be capable of understanding:

- The information collected.
- The collection purpose.
- The information destination.
- Applicable collection restrictions.
- Applicable retention conditions.

Optional external telemetry must require
appropriate authorization.

##### Diagnostic Information Protection

Diagnostic information must remain subject
to applicable minimization and confidentiality
requirements.

Authentication secrets must not be included
in ordinary diagnostic transmissions.

##### Fundamental Capability Independence

Refusal of optional telemetry must not
prevent use of fundamental application
capabilities.

MAYOMABO must not impose unnecessary
information collection as a condition
for accessing independent functionality.

##### External Model Training

Authorization to use an external AI service
for inference must not automatically
authorize external model training on
mailbox information.

Any future training-related capability
must remain subject to a specific applicable
policy, appropriate authorization and
applicable legal and provider requirements.

This orientation does not establish an
external model training capability within
the initial release.

#### 4.15.35. Secure Failure Handling

MAYOMABO adopts the Fail Secure principle.

When a security mechanism required by an
operation becomes unavailable, the application
must favor a secure state rather than
continue without mandatory guarantees.

##### Illustrative Failure Conditions

| Failure | Expected Behavior |
| --- | --- |
| Authorization Verification Unavailable | Block affected operations. |
| Mandatory History Recording Unavailable | Block affected modifications. |
| Required Reference State Cannot Be Preserved | Block operations requiring that reference state. |
| Secure Storage Unavailable | Prevent silent fallback to insecure storage. |
| Local AI Engine Unavailable | Prevent fallback to an unauthorized external service. |
| Component Integrity Uncertain | Suspend affected component usage when required. |
| Inconsistent Security Configuration | Apply protective restrictions or suspend affected processing. |

##### Mandatory and Optional Dependencies

Failure of a mandatory protection must
prevent operations depending on that
protection.

Failure of an optional capability does
not necessarily require suspension of
the entire application.

For example, an unavailable optional
diagnostic capability may not prevent
independent read-only processing.

##### Secure Degraded Operation

Unaffected capabilities may continue
when their operation:

- Remains authorized.
- Preserves fundamental protections.
- Does not introduce additional security risks.
- Does not depend on unavailable mandatory guarantees.

##### Recovery Conditions

Recovery of a previously unavailable
security mechanism must be verified
before dependent operations resume.

The absence of a currently visible error
must not independently establish that
mandatory security guarantees have been
restored.

#### 4.15.36. Security and Confidentiality Center

MAYOMABO must provide a centralized space
for consulting relevant security and
confidentiality information.

##### Illustrative Security Overview

| Security Indicator | Illustrative Status |
| --- | --- |
| Account Authorizations | Valid |
| Authentication Secret Protection | Active |
| External AI Transmission | Disabled |
| External Telemetry | Disabled |
| Permanent Message Deletion | Prohibited |
| History Integrity | Verified |
| Independent Backup | Not verified |
| Software Component Security | Verification required |
| Detected Critical Incidents | 0 |
| Unresolved Security Issues | 2 |

These values are fictional.

They do not describe an actual application
security assessment.

##### Security Information Presentation

The security center should enable users
to identify:

- Current authorization conditions.
- Applicable confidentiality policies.
- External transmission restrictions.
- Available security verification results.
- Detected incidents.
- Unresolved security conditions.
- Relevant verification dates.
- Available corrective actions.
- Relevant security limitations.

##### Security Status Qualification

MAYOMABO must distinguish:

- Verified security conditions.
- Detected anomalies.
- Unresolved conditions.
- Unverified conditions.
- Outdated verification results.
- Unavailable security information.

An unverified condition must not be
presented as a verified secure condition.

##### Accessibility

Security information must remain accessible
to both inexperienced and advanced users.

Essential security warnings must not be
hidden exclusively within Expert configuration
presentation.

##### Security Guarantee Boundaries

The absence of detected security incidents
does not establish the absence of security
vulnerabilities.

The security center must not present
security as an absolute guarantee.

#### 4.15.37. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-15.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1756 to FCT-1765 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-026 |
| FCT-1766 to FCT-1777 | BSN-023, BSN-024, BSN-026, BSN-030 |
| FCT-1778 to FCT-1790 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-027 |
| FCT-1791 to FCT-1801 | BSN-022, BSN-024, BSN-025 |
| FCT-1802 to FCT-1819 | BSN-022, BSN-024, BSN-026, BSN-033 |
| FCT-1820 to FCT-1836 | BSN-022, BSN-023, BSN-030 |
| FCT-1837 to FCT-1855 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-027 |
| FCT-1856 to FCT-1866 | BSN-022, BSN-024, BSN-025 |
| FCT-1867 to FCT-1884 | BSN-022, BSN-023, BSN-025, BSN-026, BSN-030, BSN-034 |
| FCT-1885 to FCT-1900 | BSN-022, BSN-025, BSN-026 |
| FCT-1901 to FCT-1912 | BSN-022, BSN-023, BSN-024, BSN-026, BSN-052 |
| FCT-1913 to FCT-1935 | BSN-022, BSN-026, BSN-027, BSN-031, BSN-033, BSN-034 |
| FCT-1936 to FCT-1950 | BSN-022, BSN-026, BSN-034, BSN-055 |
| FCT-1951 to FCT-1970 | BSN-022, BSN-024, BSN-026, BSN-027, BSN-054, BSN-055 |
| FCT-1971 to FCT-1987 | BSN-022, BSN-024, BSN-025, BSN-027, BSN-030 |
| FCT-1988 to FCT-2000 | BSN-022, BSN-026, BSN-030, BSN-031, BSN-034 |
| FCT-2001 to FCT-2018 | BSN-023, BSN-024, BSN-025, BSN-027, BSN-034, BSN-038, BSN-041 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.15.38. Relationships with Other Functional Domains

Security and confidentiality constitute a
fundamental transversal functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Applies authentication, credential protection and least privilege requirements. |
| DOM-02 | Applies information access, retention and inventory protection requirements. |
| DOM-03 | Applies authorized analysis, minimization and confidentiality requirements. |
| DOM-04 | Protects organizational information and applicable account boundaries. |
| DOM-05 | Prevents rules from bypassing authorization and security restrictions. |
| DOM-06 | Applies AI security, untrusted input handling and independent output verification. |
| DOM-07 | Preserves read-only simulation behavior and applicable information restrictions. |
| DOM-08 | Applies secure execution, authorization verification and failure handling requirements. |
| DOM-09 | Applies security restrictions to recurring and automated processing. |
| DOM-10 | Reuses authorization and supervision mechanisms for independent security enforcement. |
| DOM-11 | Applies history integrity, confidentiality and reference state protection requirements. |
| DOM-12 | Applies confidentiality and minimization requirements to statistics and reports. |
| DOM-13 | Applies authorized search, index protection and secure content consultation requirements. |
| DOM-14 | Applies secure configuration defaults and configuration protection requirements. |
| DOM-16 | Applies secure import, export, interoperability and information transmission requirements. |

DOM-15 defines shared security and confidentiality
responsibilities.

Every functional domain remains responsible
for respecting the protections applicable
to its own capabilities.

Security enforcement must not depend
exclusively on the cooperation of optional
processing components.

#### 4.15.39. Scope and Implementation Boundaries

The features identified within DOM-15 describe
the overall target scope of security and
confidentiality.

Some advanced security management capabilities
may be introduced progressively.

However, fundamental protections applicable
to implemented capabilities must not be
postponed merely because the application
has not reached its final functional scope.

##### MVP Security Requirements

The initial release must satisfy applicable
security and confidentiality requirements
for its supported capabilities.

These requirements include applicable:

- Least privilege protections.
- Secure authentication.
- Authentication secret protection.
- Independent authorization enforcement.
- Local information protection.
- External transmission restrictions.
- Untrusted content handling.
- History integrity protections.
- Secure failure handling.
- Personal data control.

The absence of an advanced security center
or automated incident management capability
must not justify omission of mandatory
underlying protections.

##### Subsequent Specification

The following aspects remain subject to
applicable requirements and subsequent
technical design:

- Threat modeling.
- Security architecture.
- Cryptographic mechanisms.
- Cryptographic key management.
- Secure credential storage.
- Authentication implementation.
- Local storage protection.
- Data retention mechanisms.
- Information erasure mechanisms.
- External transmission verification.
- Anonymization and pseudonymization mechanisms.
- AI input and output security mechanisms.
- Prompt injection mitigation.
- Secure document processing.
- Account and processing isolation mechanisms.
- Security incident detection.
- Security incident response procedures.
- Software component verification.
- Vulnerability monitoring.
- Secure update mechanisms.
- Regulatory compliance assessment.
- Security verification procedures.

Applicable measurable security requirements
are defined in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

The applicable normative obligations and
constraints are defined in:

- [Business Rules](06-business-rules.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)

Release priorities are defined in:

- [MVP and Roadmap](09-mvp-and-roadmap.md)

The identification of these features does not
impose a specific cryptographic algorithm,
authentication library, secret storage
technology, security framework, isolation
mechanism or software security architecture.

#### 4.15.40. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Security and Privacy by Design | FCT-1756 to FCT-1765 | 10 |
| Least Privilege Management | FCT-1766 to FCT-1777 | 12 |
| Data Lifecycle Control | FCT-1778 to FCT-1790 | 13 |
| Data Sensitivity Classification | FCT-1791 to FCT-1801 | 11 |
| Local Data Protection | FCT-1802 to FCT-1819 | 18 |
| Authentication and Secret Management | FCT-1820 to FCT-1836 | 17 |
| External Transmission Control | FCT-1837 to FCT-1855 | 19 |
| Data Minimization and Anonymization | FCT-1856 to FCT-1866 | 11 |
| Artificial Intelligence Processing Security | FCT-1867 to FCT-1884 | 18 |
| Secure Content Processing | FCT-1885 to FCT-1900 | 16 |
| Account and Processing Isolation | FCT-1901 to FCT-1912 | 12 |
| Security Incident Management | FCT-1913 to FCT-1935 | 23 |
| Component and Update Security | FCT-1936 to FCT-1950 | 15 |
| Personal Data Management | FCT-1951 to FCT-1970 | 20 |
| Telemetry and Data Exploitation | FCT-1971 to FCT-1987 | 17 |
| Secure Failure Handling | FCT-1988 to FCT-2000 | 13 |
| Security and Confidentiality Center | FCT-2001 to FCT-2018 | 18 |
| **Total** | **FCT-1756 to FCT-2018** | **263** |

### 4.16. DOM-16 - Portability and Interoperability

#### 4.16.1. Purpose

MAYOMABO must preserve user independence
from mailbox providers, computing environments
and the application itself.

Users must remain capable of preserving,
transferring and reusing the organizational
work performed with MAYOMABO.

The principal objectives of this domain are:

- Preserving functional independence from mailbox providers.
- Identifying provider capabilities and compatibility limitations.
- Separating the business model from provider-specific representations.
- Supporting portability of functional elements.
- Supporting selective and complete exports.
- Favoring open and documented exchange formats.
- Providing controlled and secure imports.
- Identifying and resolving import conflicts.
- Transferring classification architectures between providers.
- Supporting transfers between application installations.
- Managing compatibility between application versions.
- Supporting controlled interoperability with external tools.
- Facilitating progressive integration extensibility.
- Supporting secure sharing and reuse of organizational models.
- Verifying information exchange integrity.
- Preserving user independence and the ability to discontinue application usage.

Portability must not compromise information
integrity, confidentiality, authorization
requirements or fundamental business rules.

#### 4.16.2. Mailbox Provider Adaptation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2019 | Provider-Independent Functional Model | Maintain common functional concepts independently of specific mailbox providers. |
| FCT-2020 | Provider-Specific Adaptation | Support adaptation of common capabilities to provider-specific mechanisms. |
| FCT-2021 | Provider Operation Translation | Translate supported functional operations into compatible provider operations. |
| FCT-2022 | Provider Information Translation | Translate provider-specific information into common business representations. |
| FCT-2023 | Provider Organization Adaptation | Support differences between provider organization mechanisms. |
| FCT-2024 | Provider Synchronization Adaptation | Support provider-specific synchronization mechanisms. |
| FCT-2025 | Provider Authorization Adaptation | Support provider-specific authorization mechanisms and limitations. |
| FCT-2026 | Provider Restoration Adaptation | Account for provider-specific restoration capabilities and restrictions. |
| FCT-2027 | Provider Limitation Identification | Identify limitations affecting supported provider operations. |
| FCT-2028 | Additional Provider Integration | Facilitate progressive integration of additional mailbox providers. |
| FCT-2029 | Provider-Specific Behavior Isolation | Limit unnecessary dependencies between common business capabilities and provider-specific behavior. |
| FCT-2030 | Provider Adaptation Protection Enforcement | Preserve applicable fundamental protections during provider adaptation. |

#### 4.16.3. Capability and Compatibility Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2031 | Provider Capability Identification | Identify available functional capabilities for supported providers. |
| FCT-2032 | Provider Organization Capability Evaluation | Evaluate supported organization mechanisms. |
| FCT-2033 | Multiple Classification Compatibility Evaluation | Evaluate support for multiple classification associations. |
| FCT-2034 | Hierarchical Organization Compatibility Evaluation | Evaluate support for hierarchical organizational structures. |
| FCT-2035 | Archiving Compatibility Evaluation | Evaluate provider-specific archiving capabilities. |
| FCT-2036 | Conversation Compatibility Evaluation | Evaluate provider-specific conversation grouping capabilities. |
| FCT-2037 | Synchronization Compatibility Evaluation | Evaluate supported synchronization mechanisms. |
| FCT-2038 | Native Rule Compatibility Evaluation | Evaluate provider-supported rule conditions and actions. |
| FCT-2039 | Restoration Compatibility Evaluation | Evaluate available restoration mechanisms and limitations. |
| FCT-2040 | Authorization Compatibility Evaluation | Evaluate provider authorization capabilities and granularity. |
| FCT-2041 | Native Compatibility Qualification | Identify capabilities directly supported by the target environment. |
| FCT-2042 | Adapted Compatibility Qualification | Identify capabilities achievable through equivalent mechanisms. |
| FCT-2043 | Partial Compatibility Qualification | Identify capabilities that cannot be reproduced completely. |
| FCT-2044 | Local-Only Compatibility Qualification | Identify capabilities available exclusively within MAYOMABO. |
| FCT-2045 | Unavailable Capability Qualification | Identify capabilities unavailable within the target environment. |
| FCT-2046 | Unevaluated Compatibility Identification | Distinguish unevaluated compatibility from confirmed incompatibility. |
| FCT-2047 | Compatibility Limitation Presentation | Explain relevant functional differences and limitations. |
| FCT-2048 | Silent Compatibility Degradation Prevention | Prevent undisclosed information loss or protection degradation during adaptation. |
| FCT-2049 | Compatibility Reassessment | Reassess compatibility following relevant environmental or capability changes. |

#### 4.16.4. Business Model Independence

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2050 | Logical Category Independence | Maintain logical categories independently of provider-specific representations. |
| FCT-2051 | Internal Identifier Independence | Distinguish internal identifiers from provider-assigned identifiers. |
| FCT-2052 | Provider Representation Association | Associate logical elements with compatible provider representations. |
| FCT-2053 | Local Representation Support | Preserve logical elements that cannot be represented remotely. |
| FCT-2054 | Logical Definition Preservation | Preserve category definitions independently of provider representation changes. |
| FCT-2055 | Logical Relationship Preservation | Preserve applicable relationships between organizational elements. |
| FCT-2056 | Provider Identifier Mapping | Maintain applicable relationships between internal and provider-specific identifiers. |
| FCT-2057 | Provider Representation Reassessment | Reassess representation mappings when relevant provider conditions change. |
| FCT-2058 | Cross-Environment Rule Independence | Preserve provider-independent rule definitions where possible. |
| FCT-2059 | Cross-Environment History Consistency | Preserve historical references independently of provider-specific representation changes. |
| FCT-2060 | Logical and Remote State Separation | Distinguish logical organizational information from effective remote states. |

#### 4.16.5. Functional Element Portability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2061 | Classification Architecture Portability | Support transfer and reuse of classification architectures. |
| FCT-2062 | Category and Dictionary Portability | Support transfer and reuse of categories and classification dictionaries. |
| FCT-2063 | Rule Portability | Support transfer and reuse of rules and rule sets. |
| FCT-2064 | Classification Association Portability | Support transfer of eligible classifications and associations. |
| FCT-2065 | Configuration Portability | Support transfer and reuse of preferences and configurations. |
| FCT-2066 | Configuration Profile Portability | Support transfer and reuse of configuration profiles. |
| FCT-2067 | Maintenance Policy Portability | Support transfer and reuse of maintenance policy definitions. |
| FCT-2068 | Saved Search Portability | Support transfer and reuse of saved search definitions. |
| FCT-2069 | Dynamic View Portability | Support transfer and reuse of dynamic view definitions. |
| FCT-2070 | Inventory Portability | Support transfer of eligible inventory information. |
| FCT-2071 | Statistics Portability | Support transfer of eligible statistical information. |
| FCT-2072 | Report Portability | Support transfer and consultation of generated reports. |
| FCT-2073 | History Portability | Support transfer of eligible logs and historical information. |
| FCT-2074 | Reference State Portability | Support transfer of eligible reference states. |
| FCT-2075 | Restoration Information Portability | Support transfer of eligible restoration information. |
| FCT-2076 | Classification Reference Portability | Support transfer of eligible classification reference information. |
| FCT-2077 | User Correction Portability | Support transfer of eligible user classification corrections. |
| FCT-2078 | Simulation Portability | Support transfer and consultation of simulation information. |
| FCT-2079 | Execution Plan Portability | Support transfer and consultation of execution plan definitions. |
| FCT-2080 | Portable Element Dependency Preservation | Preserve information concerning dependencies between transferred elements. |
| FCT-2081 | Portable Element Applicability Evaluation | Evaluate whether transferred elements remain applicable in their target environment. |
| FCT-2082 | Portable Element Limitation Presentation | Explain limitations affecting reuse of transferred elements. |

#### 4.16.6. Data Export

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2083 | Individual Element Export | Export selected individual functional elements. |
| FCT-2084 | Element Family Export | Export selected families of functional elements. |
| FCT-2085 | Account Environment Export | Export eligible information associated with a selected account. |
| FCT-2086 | Complete Application Environment Export | Export eligible information associated with the complete MAYOMABO environment. |
| FCT-2087 | Selective Export Configuration | Enable selection of information categories included in an export. |
| FCT-2088 | Export Scope Preview | Present the intended information scope before export. |
| FCT-2089 | Export Dependency Identification | Identify dependencies relevant to selected exported elements. |
| FCT-2090 | Export Authorization Verification | Verify applicable information export authorizations. |
| FCT-2091 | Sensitive Export Information Identification | Identify potentially sensitive information included in an export. |
| FCT-2092 | Authentication Secret Export Prevention | Exclude authentication secrets from functional environment exports. |
| FCT-2093 | Locally Retained Message Export | Support export of locally available message content when authorized. |
| FCT-2094 | Locally Retained Attachment Export | Support export of locally available attachments when authorized. |
| FCT-2095 | Export Information Minimization | Restrict exported information to the selected and authorized scope. |
| FCT-2096 | Export Destination Selection | Enable selection of supported export destinations. |
| FCT-2097 | Export Progress Presentation | Present progress information for significant export operations. |
| FCT-2098 | Export Result Verification | Verify applicable export completion and integrity conditions. |
| FCT-2099 | Export Failure Reporting | Identify failed, incomplete or interrupted exports. |
| FCT-2100 | Export Exclusion Reporting | Identify information excluded from the generated export. |
| FCT-2101 | Export Limitation Presentation | Explain relevant limitations affecting exported information. |
| FCT-2102 | Application Export and Mailbox Backup Separation | Distinguish application environment exports from complete remote mailbox backups. |

#### 4.16.7. Exchange Formats

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2103 | Open Exchange Format Support | Favor supported open and independently usable exchange formats. |
| FCT-2104 | Documented Exchange Format Support | Provide documentation for supported exchange formats. |
| FCT-2105 | Structured Information Export | Support structured representations of eligible functional information. |
| FCT-2106 | Tabular Information Export | Support tabular representations of eligible information. |
| FCT-2107 | Human-Readable Information Export | Support human-readable representations of eligible information. |
| FCT-2108 | Reimportable Information Export | Support formats suitable for faithful reimport of eligible information. |
| FCT-2109 | Message Exchange Format Support | Support appropriate message exchange formats where applicable. |
| FCT-2110 | Multiple File Export Packaging | Support packaging of related exchange files. |
| FCT-2111 | Exchange Format Version Identification | Identify the version of supported exchange formats. |
| FCT-2112 | Exchange Format Capability Presentation | Explain capabilities and limitations of supported formats. |
| FCT-2113 | Exchange Format Conversion | Support controlled conversion between compatible representations. |
| FCT-2114 | Exchange Format Information Loss Identification | Identify information that cannot be faithfully represented in a selected format. |

#### 4.16.8. Controlled Import

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2115 | Import Source Selection | Enable selection of information sources intended for import. |
| FCT-2116 | Import Element Selection | Enable selection of eligible elements within an import source. |
| FCT-2117 | Import Format Verification | Verify whether imported information uses a supported format. |
| FCT-2118 | Import Structure Verification | Verify applicable structural requirements of imported information. |
| FCT-2119 | Import Integrity Verification | Verify available integrity information before integration. |
| FCT-2120 | Import Version Identification | Identify the format and application versions associated with imported information. |
| FCT-2121 | Import Provenance Identification | Identify available information concerning import provenance. |
| FCT-2122 | Import Compatibility Evaluation | Evaluate compatibility with the target environment. |
| FCT-2123 | Import Dependency Identification | Identify dependencies associated with imported elements. |
| FCT-2124 | Missing Import Dependency Detection | Identify dependencies unavailable within the target environment. |
| FCT-2125 | Import Conflict Detection | Identify conflicts between imported and existing elements. |
| FCT-2126 | Import Consequence Preview | Present foreseeable consequences of the intended import. |
| FCT-2127 | Import Validation | Require applicable validation before integration. |
| FCT-2128 | Import Authorization Verification | Verify applicable authorizations before integration. |
| FCT-2129 | Controlled Information Integration | Integrate validated information according to applicable restrictions. |
| FCT-2130 | Import Result Verification | Verify applicable results following integration. |
| FCT-2131 | Untrusted Import Content Handling | Treat imported information as potentially untrusted content. |
| FCT-2132 | Imported Rule Automatic Activation Prevention | Prevent imported rules from activating automatically without required controls. |
| FCT-2133 | Imported Authorization Escalation Prevention | Prevent imported information from independently granting permissions. |
| FCT-2134 | Imported Operation Automatic Execution Prevention | Prevent imported information from independently triggering remote modifications. |
| FCT-2135 | Import Failure Handling | Handle failed or interrupted imports without compromising applicable protections. |
| FCT-2136 | Import Result Reporting | Present integrated, excluded, incompatible and failed elements. |

#### 4.16.9. Import Conflict Resolution

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2137 | Import Element Identity Evaluation | Evaluate relationships between imported and existing elements. |
| FCT-2138 | Import Element Definition Comparison | Compare relevant definitions of potentially corresponding elements. |
| FCT-2139 | Import Element Version Comparison | Compare relevant versions of imported and existing elements. |
| FCT-2140 | Name-Only Equivalence Prevention | Prevent element equivalence from being established exclusively through matching names. |
| FCT-2141 | Existing Element Preservation | Support preservation of existing elements during conflict resolution. |
| FCT-2142 | Existing Element Replacement | Support validated replacement of existing elements. |
| FCT-2143 | Independent Element Duplication | Support creation of independent elements from imported information. |
| FCT-2144 | Compatible Element Merging | Support controlled merging of compatible information. |
| FCT-2145 | Imported Element Adaptation | Support adaptation of imported elements to the target environment. |
| FCT-2146 | Imported Element Exclusion | Support exclusion of selected elements from an import. |
| FCT-2147 | Manual Import Conflict Resolution | Enable users to resolve conflicts requiring individual decisions. |
| FCT-2148 | Conflict Resolution Consequence Preview | Present foreseeable consequences of selected conflict resolution strategies. |
| FCT-2149 | Conflict Resolution Dependency Preservation | Preserve applicable dependencies during conflict resolution. |
| FCT-2150 | Conflict Resolution Version Preservation | Respect applicable versioning requirements during conflict resolution. |
| FCT-2151 | Conflict Resolution Validation | Require applicable validation of selected conflict resolution decisions. |
| FCT-2152 | Unresolved Import Conflict Identification | Identify conflicts remaining unresolved before integration. |

#### 4.16.10. Cross-Provider Architecture Transfer

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2153 | Source Architecture Selection | Enable selection of an architecture intended for transfer. |
| FCT-2154 | Target Provider Selection | Enable selection of a supported target provider environment. |
| FCT-2155 | Architecture Transfer Scope Evaluation | Identify architectural elements concerned by the transfer. |
| FCT-2156 | Architecture Compatibility Analysis | Evaluate architecture compatibility with the target environment. |
| FCT-2157 | Category Transfer Compatibility Analysis | Evaluate compatibility of individual categories. |
| FCT-2158 | Dimension Transfer Compatibility Analysis | Evaluate compatibility of organizational dimensions. |
| FCT-2159 | Hierarchy Transfer Compatibility Analysis | Evaluate compatibility of organizational relationships and hierarchies. |
| FCT-2160 | Association Transfer Compatibility Analysis | Evaluate whether eligible classification associations can be reproduced. |
| FCT-2161 | Rule Transfer Compatibility Analysis | Evaluate compatibility of rules associated with transferred architectures. |
| FCT-2162 | Architecture Adaptation Proposal | Propose compatible adaptations for unsupported organizational representations. |
| FCT-2163 | Local-Only Architecture Element Preservation | Preserve eligible architectural elements that cannot be represented remotely. |
| FCT-2164 | Architecture Transfer Incompatibility Reporting | Present architectural incompatibilities and their foreseeable consequences. |
| FCT-2165 | Architecture Transfer Conflict Resolution | Support resolution or explicit exclusion of incompatible elements. |
| FCT-2166 | Architecture Transfer Validation | Require applicable validation of the adapted target architecture. |
| FCT-2167 | Target Architecture Deployment Preparation | Prepare compatible architectures for controlled deployment through existing mechanisms. |
| FCT-2168 | Architecture Transfer and Message Migration Separation | Distinguish architecture transfer from migration of mailbox messages and attachments. |

#### 4.16.11. Transfer Between Installations

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2169 | Installation Transfer Preparation | Prepare selected application environment information for transfer. |
| FCT-2170 | Installation Transfer Scope Selection | Enable selection of information included in an installation transfer. |
| FCT-2171 | Installation Transfer Compatibility Evaluation | Evaluate compatibility between source and target installations. |
| FCT-2172 | Installation Transfer Package Generation | Generate supported exchange packages containing selected environment information. |
| FCT-2173 | Installation Transfer Import | Integrate eligible transferred information into a target installation. |
| FCT-2174 | Transferred Environment Verification | Verify applicable consistency conditions of the transferred environment. |
| FCT-2175 | Account Reconnection Assistance | Support reconnection of concerned accounts when necessary. |
| FCT-2176 | Transferred Authorization Reassessment | Reassess applicable authorizations within the target installation. |
| FCT-2177 | Previous Preauthorization Reuse Prevention | Prevent previous execution preauthorizations from being automatically considered valid in a new environment. |
| FCT-2178 | Transferred Configuration Reassessment | Reassess transferred configurations against target environment conditions. |
| FCT-2179 | Installation Transfer Limitation Reporting | Identify information or capabilities that could not be transferred. |
| FCT-2180 | Installation Transfer Failure Recovery | Support recovery from interrupted or unsuccessful installation transfers where possible. |

#### 4.16.12. Version Compatibility and Migration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2181 | Source Application Version Identification | Identify the application version associated with imported or existing information. |
| FCT-2182 | Exchange Format Version Compatibility Evaluation | Evaluate compatibility of exchange format versions. |
| FCT-2183 | Previous Version Import Support | Support imports from previous versions where compatible. |
| FCT-2184 | Previous Version Information Conversion | Convert older information representations where supported. |
| FCT-2185 | Newer Version Information Identification | Identify information originating from newer application versions. |
| FCT-2186 | Unrecognized Information Identification | Identify unsupported or unrecognized information elements. |
| FCT-2187 | Local Data Model Migration | Support controlled migration of local information following model changes. |
| FCT-2188 | Obsolete Capability Identification | Identify transferred information associated with obsolete capabilities. |
| FCT-2189 | Obsolete Capability Adaptation Proposal | Propose compatible adaptations where available. |
| FCT-2190 | Original Information Preservation | Preserve original information when faithful conversion cannot be completed, where possible. |
| FCT-2191 | Version Migration Consequence Presentation | Present relevant consequences and limitations of intended version migrations. |
| FCT-2192 | Version Migration Result Verification | Verify applicable consistency and integrity conditions after migration. |
| FCT-2193 | Interrupted Version Migration Recovery | Support recovery from interrupted migrations where possible. |
| FCT-2194 | Failed Version Migration Recovery | Support recovery to a consistent state following migration failure. |
| FCT-2195 | Version Compatibility Limitation Presentation | Explain supported compatibility conditions and known limitations. |

#### 4.16.13. External Tool Interoperability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2196 | Spreadsheet Interoperability | Support exploitation of eligible information through spreadsheet tools. |
| FCT-2197 | Visualization Tool Interoperability | Support exploitation of eligible indicators through visualization tools. |
| FCT-2198 | Automation Tool Interoperability | Support controlled invocation of authorized processing through external automation tools. |
| FCT-2199 | AI Engine Interoperability | Support controlled integration of compatible artificial intelligence engines. |
| FCT-2200 | Document Management Tool Interoperability | Support authorized information exchange with document management tools. |
| FCT-2201 | Backup Tool Interoperability | Support preservation of exported information through compatible backup tools. |
| FCT-2202 | Custom Application Interoperability | Support controlled interoperability with compatible custom applications. |
| FCT-2203 | Integration Interface Documentation | Document supported external integration interfaces. |
| FCT-2204 | External Integration Capability Identification | Identify capabilities exposed through supported integrations. |
| FCT-2205 | External Integration Authorization Verification | Verify applicable authorizations for externally initiated processing. |
| FCT-2206 | External Integration Simulation Enforcement | Enforce mandatory simulation requirements for externally initiated operations. |
| FCT-2207 | External Integration History Enforcement | Enforce applicable history and traceability requirements for externally initiated operations. |
| FCT-2208 | External Integration Security Enforcement | Apply fundamental security and confidentiality requirements to external integrations. |
| FCT-2209 | External Integration Restriction Presentation | Explain relevant restrictions affecting supported integrations. |

#### 4.16.14. Integration Extensibility

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2210 | Additional Mailbox Provider Extensibility | Facilitate progressive support for additional mailbox providers. |
| FCT-2211 | Additional AI Engine Extensibility | Facilitate progressive support for additional AI engines. |
| FCT-2212 | Additional Exchange Format Extensibility | Facilitate progressive support for additional exchange formats. |
| FCT-2213 | Notification Service Extensibility | Facilitate progressive support for compatible notification services. |
| FCT-2214 | Document Analysis Integration Extensibility | Facilitate progressive support for compatible document analysis mechanisms. |
| FCT-2215 | External Tool Integration Extensibility | Facilitate progressive integration of compatible external tools. |
| FCT-2216 | Integration and Business Capability Separation | Limit unnecessary coupling between integrations and common business capabilities. |
| FCT-2217 | Integration Replacement Support | Facilitate replacement of compatible integrations without unnecessary loss of independent capabilities. |
| FCT-2218 | Integration Capability Reassessment | Reassess supported capabilities following integration changes. |
| FCT-2219 | Integration Protection Consistency | Preserve applicable fundamental protections when integrations are added or replaced. |

#### 4.16.15. Model Sharing and Reuse

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2220 | Shareable Architecture Export | Export generic classification architectures suitable for sharing. |
| FCT-2221 | Shareable Category Dictionary Export | Export generic category definitions and dictionaries suitable for sharing. |
| FCT-2222 | Shareable Rule Set Export | Export generic rule sets suitable for sharing. |
| FCT-2223 | Shareable Configuration Profile Export | Export generic configuration profiles suitable for sharing. |
| FCT-2224 | Shareable Report Template Export | Export generic report templates suitable for sharing. |
| FCT-2225 | Personal and Shareable Export Separation | Distinguish personal environment exports from exports intended for sharing. |
| FCT-2226 | Personal Information Identification in Shared Models | Identify potentially personal information within models intended for sharing. |
| FCT-2227 | Shared Model Information Minimization | Remove unnecessary personal information from shareable models. |
| FCT-2228 | Shared Rule Personal Identifier Verification | Identify personal identifiers embedded within rules intended for sharing. |
| FCT-2229 | Shared Model Anonymization Support | Support appropriate anonymization or pseudonymization of shareable elements. |
| FCT-2230 | Shared Message Identifier Default Exclusion | Exclude real message identifiers from shareable models by default. |
| FCT-2231 | Shared Personal History Default Exclusion | Exclude personal histories from shareable models by default. |
| FCT-2232 | Shared Authentication Secret Exclusion | Systematically exclude authentication secrets from shareable models. |
| FCT-2233 | Shared Model Content Preview | Present information intended for inclusion in a shareable export. |
| FCT-2234 | Shared Model Import and Reuse | Support controlled import and reuse of compatible shared models. |

#### 4.16.16. Exchange Integrity Verification

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2235 | Exchange Format Version Recording | Record applicable exchange format version information. |
| FCT-2236 | Source Application Version Recording | Record applicable source application version information. |
| FCT-2237 | Exchange Creation Date Recording | Record exchange artifact creation dates. |
| FCT-2238 | Exchange Content Inventory | Identify elements included in an exchange artifact. |
| FCT-2239 | Exchange Dependency Recording | Record dependencies relevant to reuse of exchanged elements. |
| FCT-2240 | Exchange Integrity Information Generation | Generate applicable information supporting exchange integrity verification. |
| FCT-2241 | Exchange Integrity Information Verification | Verify available exchange integrity information. |
| FCT-2242 | Exchange Corruption Detection | Identify detectable corruption affecting exchange artifacts. |
| FCT-2243 | Exchange Modification Detection | Identify detectable modifications according to supported integrity mechanisms. |
| FCT-2244 | Exchange Sensitivity Information Recording | Record applicable information concerning exchange artifact sensitivity. |
| FCT-2245 | Exchange Exclusion Recording | Identify information excluded from exchange artifacts. |
| FCT-2246 | Exchange Compatibility Limitation Recording | Record relevant limitations affecting reuse of exchanged information. |
| FCT-2247 | Exchange Integrity and Provenance Separation | Distinguish artifact integrity from the trustworthiness of its provenance. |
| FCT-2248 | Exchange Integrity and Content Safety Separation | Prevent successful integrity verification from being interpreted as proof of content safety. |
| FCT-2249 | Exchange Verification Result Presentation | Present established verification results and remaining uncertainties. |

#### 4.16.17. Usage Reversibility and User Independence

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2250 | Remote Message Preservation During Application Discontinuation | Preserve remote messages when application usage is discontinued. |
| FCT-2251 | Remote Organization Preservation During Application Discontinuation | Preserve deployed remote organization when application usage is discontinued. |
| FCT-2252 | Native Rule Independence | Preserve independently operating provider-native rules where supported. |
| FCT-2253 | Logical Architecture Recovery | Enable recovery of eligible logical architecture definitions through exports. |
| FCT-2254 | Application Rule Definition Recovery | Enable recovery of eligible MAYOMABO-specific rule definitions. |
| FCT-2255 | Statistical Information Recovery | Enable recovery of eligible statistical information and reports. |
| FCT-2256 | Historical Information Recovery | Enable recovery of eligible historical information according to applicable retention policies. |
| FCT-2257 | Dynamic View Definition Recovery | Enable recovery of eligible local dynamic view definitions. |
| FCT-2258 | Application-Dependent Automation Identification | Identify automation capabilities requiring an active MAYOMABO execution environment. |
| FCT-2259 | Application Discontinuation Consequence Presentation | Explain foreseeable consequences of discontinuing application usage. |
| FCT-2260 | Application Automation Discontinuation | Support stopping application-dependent automated processing. |
| FCT-2261 | Independent Provider Access Revocation | Enable revocation of application access independently of local data erasure. |
| FCT-2262 | Independent Local Information Erasure | Enable local information erasure independently of remote organization preservation. |
| FCT-2263 | Remote Organization Preservation During Uninstallation | Prevent application uninstallation from automatically removing deployed remote organization. |
| FCT-2264 | Usage Reversibility Limitation Presentation | Explain which capabilities and information remain usable independently of MAYOMABO. |

#### 4.16.18. Fundamental Functional Orientations

The following sixteen orientations govern
portability and interoperability capabilities.

| ID | Orientation |
| --- | --- |
| IOP-O01 | Functional independence from mailbox providers. |
| IOP-O02 | Explicit identification of capabilities and incompatibilities. |
| IOP-O03 | Separation of the business model from remote representations. |
| IOP-O04 | Portability of functional elements. |
| IOP-O05 | Selective and complete exports. |
| IOP-O06 | Preference for open and documented exchange formats. |
| IOP-O07 | Controlled and secure imports. |
| IOP-O08 | Import conflict detection and resolution. |
| IOP-O09 | Cross-provider architecture transfer and adaptation. |
| IOP-O10 | Portability between installations. |
| IOP-O11 | Compatibility and migration between application versions. |
| IOP-O12 | Controlled interoperability with external tools. |
| IOP-O13 | Integration extensibility. |
| IOP-O14 | Secure sharing and reuse of models. |
| IOP-O15 | Information exchange integrity verification. |
| IOP-O16 | User independence and the ability to discontinue MAYOMABO usage. |

#### 4.16.19. Mailbox Provider Independence

Although Gmail constitutes the initial
target provider, MAYOMABO must not be
designed exclusively around Gmail-specific
functional concepts.

Common business capabilities must remain
distinguishable from provider-specific
mechanisms.

##### Conceptual Provider Adaptation

    MAYOMABO
    Common Functional Capabilities
                |
                v
    Provider Adaptation Responsibilities
                |
                +-- Gmail
                +-- Outlook
                +-- Yahoo Mail
                +-- Other Supported Providers

This representation illustrates functional
responsibilities.

It does not establish a definitive software
architecture or implementation strategy.

##### Initial Provider Scope

Gmail constitutes the initial target provider.

Other providers represent potential future
integrations.

Their inclusion in the target functional
scope does not establish a commitment to
support them within the initial release.

##### Provider-Specific Mechanisms

Provider adaptation may concern:

- Organization mechanisms.
- Message classification associations.
- Organizational hierarchies.
- Archiving.
- Conversation grouping.
- Synchronization.
- Native rules.
- Restoration.
- Authentication and authorization.

Integration of an additional provider
should not require unnecessary rewriting
of common business capabilities.

#### 4.16.20. Functional Compatibility

Mailbox providers may expose significantly
different functional capabilities.

| Capability | Potential Differences |
| --- | --- |
| Organization | Labels, folders, categories or tags. |
| Multiple Classification | Multiple associations or a single primary folder. |
| Hierarchy | Nested or linear organizational structures. |
| Archiving | Specific message states or folder movement. |
| Conversations | Different message grouping mechanisms. |
| Synchronization | Change histories, events or periodic retrieval. |
| Native Rules | Different supported conditions and actions. |
| Restoration | Different capabilities, conditions and retention periods. |
| Authorizations | Different permission granularity. |

##### Compatibility Levels

MAYOMABO distinguishes five principal
functional compatibility levels.

| ID | Level | Definition |
| --- | --- | --- |
| IOP-C01 | Native | The capability is directly supported by the target environment. |
| IOP-C02 | Adapted | The capability can be reproduced through an equivalent mechanism. |
| IOP-C03 | Partial | Some aspects of the capability cannot be reproduced. |
| IOP-C04 | Local Only | The capability remains available within MAYOMABO but cannot be reproduced remotely. |
| IOP-C05 | Unavailable | The capability cannot be provided within the target environment. |

An additional Unevaluated state must
distinguish unknown compatibility from
confirmed incompatibility.

Unevaluated is not a sixth established
compatibility level.

##### Compatibility Evaluation

Compatibility may depend on:

- Target provider.
- Available provider capabilities.
- Account configuration.
- Available authorizations.
- Organizational model.
- Concerned functional element.
- Applicable security requirements.

Compatibility must be evaluated according
to the actual target environment.

##### Compatibility Restrictions

Adaptation must not silently introduce:

- Information loss.
- Organizational meaning changes.
- Classification association loss.
- Unauthorized operations.
- Weaker confidentiality protections.
- Weaker fundamental security protections.

Relevant limitations must be communicated
before affected elements are applied.

#### 4.16.21. Provider-Independent Business Model

Logical organizational elements must remain
independent of their provider-specific
representations.

##### Illustrative Logical Category

    Logical Category
    Documents / Invoices

    Identity
    Definition
    Classification Criteria
    Relationships

                |
                +-- Gmail Label
                +-- Outlook Folder or Category
                +-- Other Compatible Representation
                +-- Local MAYOMABO Association

A logical category must not become
intrinsically dependent on a particular
provider label or folder.

##### Identifier Independence

MAYOMABO must distinguish:

- Internal functional identifiers.
- Internal entity identifiers.
- Provider-assigned identifiers.
- Relationships between internal and external identifiers.

Provider identifiers must not be treated
as universal identifiers across different
providers or accounts.

##### Logical Information Preservation

Changes affecting provider representations
must not unnecessarily alter:

- Logical category definitions.
- Classification architecture identities.
- Rule definitions.
- Historical references.
- Organizational relationships.

The logical model must remain distinguishable
from effective remote mailbox organization.

#### 4.16.22. Portable Functional Elements

MAYOMABO identifies fourteen principal
families of portable functional elements.

| ID | Portable Element |
| --- | --- |
| PRT-T01 | Classification architectures. |
| PRT-T02 | Categories and dictionaries. |
| PRT-T03 | Rules and rule sets. |
| PRT-T04 | Classifications and associations. |
| PRT-T05 | Preferences and configurations. |
| PRT-T06 | Configuration profiles. |
| PRT-T07 | Maintenance policies. |
| PRT-T08 | Saved searches and dynamic views. |
| PRT-T09 | Inventories. |
| PRT-T10 | Statistics and reports. |
| PRT-T11 | Logs and histories. |
| PRT-T12 | Reference states and restoration information. |
| PRT-T13 | Classification references and user corrections. |
| PRT-T14 | Simulations and execution plans. |

##### Portability and Applicability

Portability must not be confused with
immediate applicability.

An exported functional element may remain
usable for:

- Consultation.
- Documentation.
- Analysis.
- Adaptation.
- Controlled reimport.
- Reuse in another compatible environment.

However, its effective application may
require additional verification.

##### Illustrative Execution Plan Transfer

An exported migration plan may be consulted
within another MAYOMABO installation.

Before execution, the plan must be reassessed
according to applicable:

- Account scopes.
- Target environment conditions.
- Provider capabilities.
- Reference states.
- Dependencies.
- Authorizations.
- Validation requirements.

Exporting or importing a plan does not
independently authorize its execution.

#### 4.16.23. Selective and Complete Exports

Users must remain capable of selecting
information intended for export.

##### Export Scope

Supported export scopes may include:

- Individual functional elements.
- Families of functional elements.
- Individual account environments.
- Complete MAYOMABO environments.

##### Illustrative Export Configuration

| Information Category | Selected |
| --- | --- |
| Architectures and Categories | Yes |
| Classification Rules | Yes |
| Preferences and Profiles | Yes |
| Inventories and Associations | No |
| Histories and Logs | No |
| Reference States | No |
| Statistics and Reports | No |
| Locally Retained Content | No |
| Authentication Secrets | Systematically excluded |

This configuration is illustrative.

It does not establish definitive export
defaults.

##### Sensitive Information

Exports may contain personal or confidential
information.

MAYOMABO must apply applicable:

- Export authorizations.
- Information minimization requirements.
- Confidentiality requirements.
- Sensitivity qualifications.
- Information protection requirements.

Authentication secrets must be excluded
from functional environment exports.

##### Export Completeness

MAYOMABO must distinguish:

- Complete export of a selected functional scope.
- Complete export of eligible local information.
- Partial export.
- Failed export.
- Complete remote mailbox backup.

A complete MAYOMABO environment export
does not necessarily contain all messages,
attachments or information retained by
the mailbox provider.

The application must not present an
environment export as a complete mailbox
backup without sufficient supporting
evidence.

#### 4.16.24. Open and Documented Exchange Formats

MAYOMABO should favor exchange formats
that remain usable independently of
the application.

##### Candidate Exchange Formats

| Candidate Format | Potential Usage |
| --- | --- |
| JSON | Architectures, rules, configurations and structured information. |
| CSV | Inventories, associations and tabular statistics. |
| XLSX | Information consultation and analysis. |
| PDF | Reports intended for consultation. |
| Markdown | Documentation and dictionaries. |
| EML | Individual messages when available and authorized. |
| MBOX | Message collections when available and authorized. |
| ZIP | Packaging of multiple exchange files. |

These formats constitute candidates.

They do not represent a definitive list
of supported exchange formats.

##### Human-Readable and Reimportable Formats

MAYOMABO must distinguish formats intended
primarily for human consultation from
formats supporting faithful information
reimport.

For example, a PDF report may remain
suitable for independent consultation
without containing sufficient structured
information to restore a classification
architecture.

##### Format Documentation

Supported exchange formats should provide
sufficient documentation concerning:

- Information structure.
- Format version.
- Supported element types.
- Relevant dependencies.
- Compatibility conditions.
- Known limitations.

##### Format Conversion

Conversion between formats must not
silently discard information necessary
for the intended purpose.

Information that cannot be represented
faithfully must be identified.

#### 4.16.25. Controlled and Secure Imports

Importing information must not independently
trigger uncontrolled application behavior.

##### Import Lifecycle

A controlled import should support:

1. Selection of information intended for import.
2. Format and integrity verification.
3. Version and provenance identification.
4. Compatibility evaluation.
5. Conflict and dependency identification.
6. Consequence preview.
7. Applicable validation.
8. Controlled integration.
9. Result verification.

This lifecycle describes functional
responsibilities.

It does not impose a definitive technical
processing sequence.

##### Untrusted Imported Information

Imported information must be considered
potentially untrusted.

Successful format verification does not
independently establish that imported
information is safe.

Applicable protections defined within
DOM-15 must remain effective.

##### Imported Rule Restrictions

Imported rules must not independently:

- Activate themselves.
- Grant additional permissions.
- Modify existing authorizations.
- Trigger remote modifications.
- Bypass mandatory simulations.
- Disable fundamental protections.

Imported rules must remain subject to
the ordinary rule management, validation
and authorization mechanisms.

##### Import Result Qualification

Import results must distinguish applicable:

- Successfully integrated elements.
- Adapted elements.
- Excluded elements.
- Incompatible elements.
- Unresolved conflicts.
- Failed elements.
- Remaining uncertainties.

A partially successful import must not
be presented as completely successful.

#### 4.16.26. Import Conflict Resolution

Importing information into an existing
environment may create conflicts.

MAYOMABO supports seven principal conflict
resolution strategies.

| ID | Strategy | Definition |
| --- | --- | --- |
| IMP-S01 | Preserve | Preserve the existing element. |
| IMP-S02 | Replace | Replace the existing element after applicable validation. |
| IMP-S03 | Duplicate | Create a new independent element. |
| IMP-S04 | Merge | Combine compatible information. |
| IMP-S05 | Adapt | Modify the imported element to achieve compatibility. |
| IMP-S06 | Ignore | Exclude the concerned element from the import. |
| IMP-S07 | Resolve Manually | Submit the conflict to the user for individual resolution. |

##### Element Correspondence

Element correspondence must not be
established exclusively through names.

For example, two categories named Invoices
may differ according to:

- Their definitions.
- Their classification criteria.
- Their organizational dimensions.
- Their relationships.
- Their associated rules.

Matching names do not necessarily establish
functional equivalence.

##### Dependency Preservation

Replacement, merging and adaptation must
preserve applicable dependencies.

When a selected resolution strategy would
invalidate dependencies, MAYOMABO must
identify the consequences before integration.

##### Version Preservation

Conflict resolution must respect applicable
versioning requirements.

Existing historical references must not
be silently redirected to unrelated or
semantically different elements.

##### Unresolved Conflicts

Conflicts affecting mandatory compatibility
or integrity requirements must be resolved
or explicitly excluded before affected
elements are integrated.

Independent compatible elements may be
integrated when doing so remains consistent
with applicable protections.

#### 4.16.27. Cross-Provider Architecture Transfer

Users must remain capable of reusing
organizational architectures within
different supported provider environments.

##### Architecture Transfer Analysis

A transfer analysis may evaluate:

- Logical categories.
- Organizational dimensions.
- Hierarchical relationships.
- Classification associations.
- Associated rules.
- Provider representations.
- Applicable dependencies.

##### Illustrative Transfer Evaluation

| Compatibility Result | Categories |
| --- | ---: |
| Native Compatibility | 48 |
| Adaptation Required | 10 |
| Local-Only Preservation | 5 |
| Unresolved Incompatibility | 2 |
| **Total** | **65** |

These values are fictional.

They illustrate a possible compatibility
analysis rather than an actual provider
assessment.

##### Incompatibility Management

Identified incompatibilities must be:

- Resolved through compatible adaptation.
- Explicitly accepted when partial compatibility remains permissible.
- Preserved locally when appropriate.
- Explicitly excluded when necessary.

Acceptance of a compatibility limitation
must not authorize violation of fundamental
protections.

##### Architecture Transfer and Deployment

Transferring an architecture must remain
distinct from deploying that architecture.

Remote deployment must remain subject
to applicable simulation, validation,
authorization, execution and verification
requirements.

##### Architecture Transfer and Message Migration

Architecture transfer must remain distinct
from migration of messages themselves.

Transferring logical organizational
information does not necessarily transfer:

- Message contents.
- Attachments.
- Conversations.
- Provider-specific message states.
- Existing remote messages.

Complete message migration between mailbox
providers is not an obligatory capability
within the initial functional scope.

#### 4.16.28. Portability Between Installations

Users should remain capable of recovering
eligible MAYOMABO environment information
when changing computers or reinstalling
the application.

##### Conceptual Installation Transfer

    Source Installation
            |
            v
    Selected Environment Information
    Versions and Compatibility Information
            |
            v
    Target Installation
            |
            +-- Controlled Import
            +-- Compatibility Verification
            +-- Environment Verification
            +-- Account Reconnection
            +-- Authorization Reassessment

This representation does not establish
a definitive exchange package format
or installation mechanism.

##### Authentication and Authorization

Remote account access must be reestablished
when required.

Previously valid authentication conditions
must not be assumed to remain valid within
the target installation.

Previous execution preauthorizations must
not automatically become effective within
the new environment.

##### Environment Reassessment

Transferred configurations may require
reassessment according to:

- Target operating environment.
- Available provider connections.
- Available resources.
- Available integrations.
- Supported application capabilities.
- Applicable authorization conditions.

##### Transfer Limitations

Installation transfer must not be presented
as successful for information or capabilities
that could not be faithfully recovered.

Relevant limitations must remain visible.

#### 4.16.29. Version Compatibility and Migration

Application evolution must not unnecessarily
render previously produced information
obsolete.

##### Version Compatibility Conditions

| Situation | Expected Behavior |
| --- | --- |
| Import from an Older Version | Convert information when supported. |
| Import from a Newer Version | Identify unsupported or unrecognized elements. |
| Local Data Model Change | Perform controlled local information migration. |
| Obsolete Capability | Inform the user and propose compatible adaptations where available. |
| Impossible Conversion | Preserve original information where possible. |
| Migration Failure | Support recovery or restoration of a consistent state where possible. |

##### Exchange Format Versioning

Exchange formats must provide a mechanism
for identifying their applicable versions.

The version of an exchange format must
remain distinguishable from the version
of the application that produced it.

##### Controlled Migration

Information migration must preserve
applicable:

- Information integrity.
- Functional identities.
- Dependencies.
- Historical references.
- Confidentiality requirements.
- Authorization restrictions.

##### Original Information Preservation

When faithful conversion is unavailable,
MAYOMABO should preserve original
information where possible.

Unsupported information must not be
silently discarded.

##### Compatibility Guarantee Boundaries

Absolute compatibility between all past
and future application versions cannot
be guaranteed.

Supported compatibility conditions and
known limitations must be documented.

#### 4.16.30. External Tool Interoperability

MAYOMABO may progressively support
interoperability with external tools.

| Tool Family | Potential Interoperability |
| --- | --- |
| Spreadsheet Tools | Inventory and statistical analysis. |
| Visualization Tools | Exploitation of eligible indicators. |
| Automation Tools | Invocation of authorized processing. |
| AI Engines | Authorized analysis and classification. |
| Document Management Tools | Exploitation of authorized document information. |
| Backup Tools | Preservation of exported information. |
| Custom Applications | Use of documented integration interfaces. |

These integrations represent potential
functional capabilities.

They do not establish an obligation to
implement every integration within the
initial release.

##### Integration Protection Requirements

External integrations must respect the
same applicable restrictions as capabilities
accessed through the user interface.

External tools must not bypass:

- Account scope restrictions.
- Information access authorizations.
- External transmission authorizations.
- Operational authorizations.
- Mandatory simulations.
- Applicable validation requirements.
- History and traceability requirements.
- Fundamental security protections.

##### External Processing Requests

A request originating from an external
tool must not be considered authorized
solely because the integration is enabled.

Applicable authorizations and operational
conditions must be verified independently.

#### 4.16.31. Integration Extensibility

MAYOMABO should facilitate progressive
addition and replacement of compatible
integrations.

##### Integration Families

Potential integration families include:

- Mailbox providers.
- Artificial intelligence engines.
- Exchange formats.
- Notification services.
- Document analysis mechanisms.
- External tools.

##### Business Capability Independence

Integrations should not be unnecessarily
embedded within common business capabilities.

Replacing an integration should not
unnecessarily require replacement of
independent functional mechanisms.

##### Protection Consistency

Adding or replacing an integration must
not weaken applicable fundamental
protections.

The availability of a new integration
must not independently authorize its use
or information access.

##### Extensibility Boundaries

This orientation does not establish
an obligation to implement:

- A public plugin system.
- A public integration marketplace.
- A public developer platform.
- A specific integration architecture.

These possibilities may be evaluated
during subsequent project evolution.

#### 4.16.32. Secure Model Sharing and Reuse

Users should remain capable of sharing
generic organizational models without
unnecessarily disclosing personal
information.

##### Shareable Functional Elements

Potentially shareable elements include:

- Classification architectures.
- Category dictionaries.
- Generic classification rules.
- Configuration profiles.
- Report templates.

##### Illustrative Sharing Eligibility

| Element | Sharing Conditions |
| --- | --- |
| Generic Category Definition | Eligible. |
| Thematic Architecture | Eligible. |
| Generic Classification Rule | Eligible. |
| Rule Containing a Personal Email Address | Requires verification or appropriate information transformation. |
| Real Message Identifiers | Excluded by default. |
| Personal History | Excluded by default. |
| Authentication Secrets | Systematically excluded. |

##### Personal and Shareable Exports

MAYOMABO must distinguish exports intended
for personal environment recovery from
exports intended for sharing.

A personal export may contain authorized
information that would be inappropriate
within a publicly shareable model.

##### Shared Model Verification

Before producing a shareable export,
MAYOMABO should identify potentially
sensitive information contained within
the selected elements.

Relevant information may include:

- Personal email addresses.
- Correspondent identities.
- Message identifiers.
- Personal category definitions.
- Account-specific conditions.
- Confidential organizational information.

Applicable minimization and confidentiality
requirements must remain effective.

##### Shared Model Reuse

Shared models must remain subject to
ordinary import verification, compatibility,
conflict resolution and authorization
requirements.

Sharing a model must not transfer effective
operational authorizations.

##### Community Sharing Boundaries

A future community model library may
be considered.

It does not constitute an obligatory
capability within the initial functional
scope.

#### 4.16.33. Exchange Integrity Verification

Significant exports and imports must
include applicable information supporting
integrity and compatibility verification.

##### Exchange Verification Information

| Information | Purpose |
| --- | --- |
| Exchange Format Version | Evaluate format compatibility. |
| MAYOMABO Version | Identify the source application environment. |
| Creation Date | Establish the age of exchanged information. |
| Element Inventory | Identify exchange artifact contents. |
| Dependencies | Identify information required for reuse. |
| Integrity Information | Detect corruption or modification according to supported mechanisms. |
| Sensitivity Information | Identify applicable confidentiality precautions. |
| Limitations | Identify excluded or non-transferable information. |

##### Integrity Verification Boundaries

Successful integrity verification must
remain distinguishable from:

- Trusted provenance.
- Content authenticity.
- Content safety.
- Functional compatibility.
- Information accuracy.
- Operational authorization.

An intact exchange artifact may still
contain malicious, incompatible or
incorrect information.

##### Security Requirements

Exchange verification mechanisms must
remain complementary to protections
defined within DOM-15.

Integrity verification must not replace
secure import processing or independent
authorization enforcement.

##### Technical Boundaries

The definitive mechanisms used to
establish and verify exchange integrity
remain subject to subsequent technical
specification.

No specific checksum, signature,
cryptographic algorithm or exchange
package structure is imposed by these
functional requirements.

#### 4.16.34. Usage Reversibility and User Independence

MAYOMABO adopts a principle of usage
reversibility.

Users must remain capable of discontinuing
application usage while preserving
eligible benefits of previously completed
organizational work.

##### Usage Reversibility and Operation Restoration

Usage reversibility concerns the ability
to discontinue application usage.

Operation restoration concerns reversal
of previously performed operations.

These concepts must remain distinct.

Discontinuing MAYOMABO usage must not
automatically reverse previously deployed
mailbox organization.

##### Expected Behavior After Discontinuation

| Element | Expected Behavior |
| --- | --- |
| Remote Messages | Remain accessible through the provider according to provider conditions. |
| Deployed Labels and Folders | Remain present within the provider environment. |
| Deployed Compatible Native Rules | May continue operating according to provider capabilities. |
| Logical Architectures | Remain exportable before removal of required local information. |
| MAYOMABO-Specific Rules | Remain exportable as documented definitions. |
| Statistics and Reports | Remain exportable. |
| Histories | Remain exportable according to applicable retention policies. |
| Local Dynamic Views | Remain exportable as definitions. |
| MAYOMABO-Specific Automation | Stops when its required execution environment is discontinued. |

##### Application-Dependent Capabilities

MAYOMABO must distinguish:

- Capabilities independently provided by the mailbox provider.
- Capabilities requiring an active MAYOMABO environment.
- Information usable through external tools.
- Information requiring compatible application processing.

Exportability does not necessarily imply
that an exported capability remains
directly executable outside MAYOMABO.

##### Independent Discontinuation Operations

Users must remain capable of independently:

- Stopping automated processing.
- Disconnecting accounts.
- Revoking application access.
- Exporting eligible information.
- Removing account associations.
- Erasing local information.
- Uninstalling the application.

These operations must not automatically
remove messages or deployed organization
from the mailbox provider.

##### User Independence

MAYOMABO must not unnecessarily create
dependencies preventing users from
recovering or reusing their organizational
work.

The application must preserve user
independence according to supported
capabilities, applicable authorizations
and documented limitations.

#### 4.16.35. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-16.

They are derived from previously validated
functional orientations and identified user
needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-2019 to FCT-2030 | BSN-051, BSN-053, BSN-055 |
| FCT-2031 to FCT-2049 | BSN-027, BSN-041, BSN-051, BSN-053, BSN-055 |
| FCT-2050 to FCT-2060 | BSN-009, BSN-026, BSN-051, BSN-053, BSN-055 |
| FCT-2061 to FCT-2082 | BSN-009, BSN-033, BSN-053, BSN-054, BSN-055 |
| FCT-2083 to FCT-2102 | BSN-022, BSN-024, BSN-025, BSN-026, BSN-054, BSN-055 |
| FCT-2103 to FCT-2114 | BSN-026, BSN-054, BSN-055 |
| FCT-2115 to FCT-2136 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-034, BSN-054, BSN-055 |
| FCT-2137 to FCT-2152 | BSN-009, BSN-026, BSN-028, BSN-029, BSN-034, BSN-054 |
| FCT-2153 to FCT-2168 | BSN-009, BSN-026, BSN-028, BSN-029, BSN-051, BSN-053 |
| FCT-2169 to FCT-2180 | BSN-023, BSN-026, BSN-030, BSN-054, BSN-055 |
| FCT-2181 to FCT-2195 | BSN-026, BSN-032, BSN-034, BSN-054, BSN-055 |
| FCT-2196 to FCT-2209 | BSN-016, BSN-017, BSN-022, BSN-025, BSN-030, BSN-039, BSN-054 |
| FCT-2210 to FCT-2219 | BSN-039, BSN-051, BSN-055 |
| FCT-2220 to FCT-2234 | BSN-022, BSN-024, BSN-025, BSN-036, BSN-037, BSN-054 |
| FCT-2235 to FCT-2249 | BSN-022, BSN-026, BSN-027, BSN-034, BSN-054 |
| FCT-2250 to FCT-2264 | BSN-009, BSN-023, BSN-026, BSN-031, BSN-054, BSN-055 |

These associations represent proposed relationships
between groups of features and identified user
needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](10-traceability.md) document.

#### 4.16.36. Relationships with Other Functional Domains

Portability and interoperability constitute
a transversal functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Reuses provider connection and account authentication mechanisms. |
| DOM-02 | Supports portability of eligible inventory information. |
| DOM-03 | Supports export and reuse of audit and diagnostic information. |
| DOM-04 | Supports architecture portability and provider-independent organizational representations. |
| DOM-05 | Supports controlled rule import, export, adaptation and reuse. |
| DOM-06 | Supports portability of eligible classifications, references and user corrections. |
| DOM-07 | Supports simulation and execution plan portability without bypassing validation requirements. |
| DOM-08 | Reuses controlled remote deployment mechanisms for transferred architectures. |
| DOM-09 | Supports portability of maintenance policy definitions. |
| DOM-10 | Reuses authorization and supervision mechanisms for imported elements and external integrations. |
| DOM-11 | Supports portability of eligible histories, reference states and restoration information. |
| DOM-12 | Supports export of eligible statistical information and reports. |
| DOM-13 | Supports portability of saved searches and dynamic view definitions. |
| DOM-14 | Supports configuration and configuration profile portability. |
| DOM-15 | Applies security, confidentiality, integrity and authorization protections to information exchanges. |

DOM-16 defines common exchange,
compatibility and interoperability
responsibilities.

Other functional domains retain
responsibility for the meaning, validity
and applicable processing requirements
of their own functional elements.

#### 4.16.37. Scope and Implementation Boundaries

The features identified within DOM-16
describe the overall target scope of
portability and interoperability.

They do not establish an obligation to
implement every identified exchange
mechanism or external integration within
the initial release.

##### Initial Release Orientation

The initial release must support applicable
portability requirements for its supported
functional capabilities.

These requirements include eligible export
capabilities concerning:

- Classification architectures.
- Classification rules.
- Reports.
- Essential historical information.

Applicable confidentiality, authorization
and information integrity protections
must remain effective.

##### Progressive Evolution

The following capabilities may be introduced
progressively according to validated
release priorities:

- Additional exchange formats.
- Advanced import mechanisms.
- Additional mailbox providers.
- Cross-provider architecture transfer.
- Advanced installation transfer mechanisms.
- External tool integrations.
- Shareable organizational models.

##### Subsequent Specification

The following aspects remain subject to
subsequent technical specification:

- Definitive exchange formats.
- Exchange format schemas.
- Exchange format versioning mechanisms.
- Provider adaptation mechanisms.
- Supported additional mailbox providers.
- Compatibility evaluation mechanisms.
- Import and export processing mechanisms.
- Conflict resolution mechanisms.
- Information conversion mechanisms.
- Installation transfer mechanisms.
- Local information migration mechanisms.
- Integration interfaces.
- Exchange integrity verification mechanisms.
- Supported compatibility guarantees.

Applicable fundamental obligations are
defined in the [Business Rules](06-business-rules.md)
document.

Applicable measurable requirements are
defined in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

Relevant external and technical constraints
are defined in the
[Constraints and Dependencies](08-constraints-and-dependencies.md)
document.

Release priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md)
document.

The identification of these features does
not impose a specific software architecture,
provider interface, serialization technology,
integration framework, exchange format or
plugin system.

#### 4.16.38. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Mailbox Provider Adaptation | FCT-2019 to FCT-2030 | 12 |
| Capability and Compatibility Management | FCT-2031 to FCT-2049 | 19 |
| Business Model Independence | FCT-2050 to FCT-2060 | 11 |
| Functional Element Portability | FCT-2061 to FCT-2082 | 22 |
| Data Export | FCT-2083 to FCT-2102 | 20 |
| Exchange Formats | FCT-2103 to FCT-2114 | 12 |
| Controlled Import | FCT-2115 to FCT-2136 | 22 |
| Import Conflict Resolution | FCT-2137 to FCT-2152 | 16 |
| Cross-Provider Architecture Transfer | FCT-2153 to FCT-2168 | 16 |
| Transfer Between Installations | FCT-2169 to FCT-2180 | 12 |
| Version Compatibility and Migration | FCT-2181 to FCT-2195 | 15 |
| External Tool Interoperability | FCT-2196 to FCT-2209 | 14 |
| Integration Extensibility | FCT-2210 to FCT-2219 | 10 |
| Model Sharing and Reuse | FCT-2220 to FCT-2234 | 15 |
| Exchange Integrity Verification | FCT-2235 to FCT-2249 | 15 |
| Usage Reversibility and User Independence | FCT-2250 to FCT-2264 | 15 |
| **Total** | **FCT-2019 to FCT-2264** | **246** |

## 5. Functional Catalog Consolidation

### 5.1. Catalog Structure

The MAYOMABO functional catalog is organized
into sixteen complementary functional domains.

Each domain groups features according to
their principal functional responsibility.

The catalog describes the overall target
functional scope of MAYOMABO, independently
of implementation priorities and technical
architecture decisions.

### 5.2. Functional Domain Groups

The sixteen functional domains are organized
into three complementary groups.

#### 5.2.1. Acquisition and Understanding

| ID | Functional Domain |
| --- | --- |
| DOM-01 | Account and Connection Management |
| DOM-02 | Inventory |
| DOM-03 | Audit and Diagnosis |

These domains provide the capabilities
required to access, collect, understand
and evaluate mailbox information.

#### 5.2.2. Organization and Automation

| ID | Functional Domain |
| --- | --- |
| DOM-04 | Classification Architecture |
| DOM-05 | Rule Management |
| DOM-06 | Intelligent Classification |
| DOM-07 | Simulation and Planning |
| DOM-08 | Migration and Reorganization |
| DOM-09 | Continuous Maintenance |

These domains provide the capabilities
required to design, implement, evaluate
and maintain mailbox organization.

#### 5.2.3. Transversal Services

| ID | Functional Domain |
| --- | --- |
| DOM-10 | Supervision and Authorizations |
| DOM-11 | Traceability and Restoration |
| DOM-12 | Statistics and Reports |
| DOM-13 | Search and Exploration |
| DOM-14 | Configuration and Personalization |
| DOM-15 | Security and Confidentiality |
| DOM-16 | Portability and Interoperability |

These domains provide common capabilities
supporting the other functional domains.

Their transversal nature does not imply
a specific technical architecture or
software component structure.

### 5.3. Functional Catalog Summary

| Indicator | Value |
| --- | ---: |
| Identified Problems | 43 |
| Identified User Needs | 55 |
| Functional Domains | 16 |
| Initially Individualized Features | 577 |
| Features Individualized During Documentation Consolidation | 1,687 |
| Total Identified Features | 2,264 |

The functional feature register extends
from FCT-001 to FCT-2264.

The first 577 features were individually
identified during the initial functional
analysis.

The remaining features were individualized
during functional documentation consolidation
from previously validated orientations and
functional families.

These figures describe the documented
catalog before its final exhaustive audit.

They do not establish the absence of
duplicates, overlaps or inconsistencies.

### 5.4. Feature Granularity

Functional features may describe different
levels of functional responsibility.

They may represent:

- User-facing capabilities.
- Information management capabilities.
- Processing capabilities.
- Control and verification capabilities.
- Protection enforcement capabilities.
- Transversal supporting capabilities.

A functional feature does not necessarily
correspond to:

- An individual user interface component.
- An individual software module.
- An individual database entity.
- An individual development task.
- An individual functional requirement.
- An individual test case.

Several features may contribute to a
single functional requirement.

A single feature may also contribute
to several functional requirements.

Feature granularity must be evaluated
during the subsequent specification and
consolidation activities.

### 5.5. Functional Identifier Stability

Each identified feature possesses a
unique functional identifier.

Functional identifiers must remain stable
throughout project evolution.

Identifiers must not encode:

- Implementation priority.
- Development order.
- Technical architecture.
- Implementation technology.
- Release assignment.
- Estimated development complexity.

When a feature is consolidated, replaced
or deprecated, its historical identifier
must remain traceable.

Existing identifiers must not be silently
reassigned to unrelated features.

The applicable identifier conventions
are documented in the
[Reference Register](11-reference-register.md).


## 6. User Need Coverage

### 6.1. Conceptual Coverage

The functional catalog was established
to address the 55 user needs identified
during the functional analysis.

The following table summarizes the
conceptual coverage established during
the closure of the functional feature
identification stage.

| User Needs | Principal Subject | Associated Domains |
| --- | --- | --- |
| BSN-001 to BSN-004 | Mailbox volume management and priority identification | DOM-02, DOM-03, DOM-06, DOM-08, DOM-09 |
| BSN-005 to BSN-011 | Organization and classification | DOM-03, DOM-04, DOM-05, DOM-06, DOM-08, DOM-09 |
| BSN-012 to BSN-014 | Information retrieval and grouping | DOM-04, DOM-06, DOM-13 |
| BSN-015 to BSN-021 | Follow-up, automation and maintenance | DOM-05, DOM-06, DOM-09, DOM-10 |
| BSN-022 to BSN-027 | Confidentiality, access and integrity | DOM-01, DOM-02, DOM-10, DOM-11, DOM-15 |
| BSN-028 to BSN-035 | Control, simulation, restoration and correction | DOM-06, DOM-07, DOM-08, DOM-10, DOM-11 |
| BSN-036 to BSN-043 | Personalization, autonomy and accessibility | DOM-04, DOM-05, DOM-10, DOM-14 |
| BSN-044 to BSN-050 | Statistics, evaluation and evolution | DOM-03, DOM-09, DOM-11, DOM-12 |
| BSN-051 to BSN-055 | Multiple accounts, portability and independence | DOM-01, DOM-04, DOM-14, DOM-16 |

The associated domains represent the
principal conceptual relationships
identified during the initial analysis.

Additional relationships may be identified
during detailed traceability consolidation.

### 6.2. Coverage Status

All 55 identified user needs have at
least one corresponding functional domain
at the conceptual level.

No user need without a corresponding
functional domain was identified during
the preliminary coverage evaluation.

However, conceptual coverage does not
independently establish:

- Exhaustive individual feature coverage.
- Complete functional requirement coverage.
- Complete business rule coverage.
- Complete test coverage.
- Implementation completeness.
- Operational effectiveness.

These coverage dimensions must remain
distinguishable.

### 6.3. Detailed Traceability

Individual relationships between user
needs, functional requirements, features,
business rules and tests must be established
through the project traceability mechanisms.

The grouped relationships presented within
individual functional domains constitute
a basis for detailed traceability.

They must not be interpreted as exhaustive
individual mappings.

The consolidated traceability mechanisms
are documented in the
[Traceability](10-traceability.md) document.


## 7. Functional Responsibilities and Overlaps

### 7.1. Unique Primary Responsibility

Each functional feature must possess
one primary functional domain.

A feature may nevertheless be reused
by several other functional domains.

The primary domain identifies the
principal functional responsibility
associated with the feature.

This principle does not impose a
one-to-one relationship between functional
domains and technical software components.

### 7.2. Shared Functional Capabilities

Several functional domains may rely on
common capabilities.

Functional overlap is not necessarily
an inconsistency.

Shared capabilities must nevertheless
remain distinguishable from unnecessary
duplication of functional responsibilities.

### 7.3. Principal Responsibility Boundaries

| Concerned Domains | Shared Subject | Responsibility Distribution |
| --- | --- | --- |
| DOM-02 / DOM-09 | Synchronization | DOM-02 performs information collection. DOM-09 manages recurring collection triggers. |
| DOM-03 / DOM-12 | Statistics | DOM-03 interprets information and establishes diagnoses. DOM-12 calculates and presents common indicators. |
| DOM-04 / DOM-08 | Organization | DOM-04 defines organizational architectures. DOM-08 performs authorized deployment. |
| DOM-05 / DOM-06 | Classification | DOM-05 defines and manages rules. DOM-06 uses applicable rules to produce classifications. |
| DOM-06 / DOM-08 | Classification Application | DOM-06 determines and validates classification proposals. DOM-08 performs authorized remote modifications. |
| DOM-07 / DOM-08 | Execution Plans | DOM-07 prepares and simulates plans. DOM-08 executes authorized plans. |
| DOM-08 / DOM-09 | Automated Reorganization | DOM-09 manages recurring intervention triggers. DOM-08 performs authorized remote modifications. |
| DOM-10 / DOM-15 | Authorizations | DOM-10 manages functional permissions and supervision. DOM-15 defines and enforces security protections. |
| DOM-08 / DOM-11 | Restoration | DOM-11 determines applicable inverse operations. DOM-08 provides controlled remote modification capabilities. |
| DOM-11 / DOM-12 | History and Reporting | DOM-11 maintains historical information. DOM-12 exploits eligible historical information for statistical purposes. |
| DOM-12 / DOM-13 | Information Exploration | DOM-12 presents indicators. DOM-13 supports exploration of corresponding information. |
| DOM-14 / DOM-16 | Import and Export | DOM-14 manages configuration information. DOM-16 provides common information exchange capabilities. |
| DOM-01 / DOM-16 | Provider Compatibility | DOM-01 uses provider connection capabilities. DOM-16 defines provider adaptation and compatibility responsibilities. |

These responsibility boundaries were
identified during the initial functional
catalog closure.

Additional boundaries may be formalized
during detailed catalog consolidation.

### 7.4. Transversal Protection Responsibilities

Fundamental protections may apply to
features belonging to several functional
domains.

Their applicability must not depend
exclusively on the primary domain of
the concerned feature.

For example, authorization requirements
may apply to:

- Inventory operations.
- Classification processing.
- Migration execution.
- Maintenance operations.
- Information exports.
- Restoration operations.
- External integrations.

The existence of a dedicated authorization
or security domain does not exempt other
domains from applicable protections.

### 7.5. Duplicate and Overlap Consolidation

The functional catalog must be evaluated
for:

- Strict duplicates.
- Partial duplicates.
- Redundant responsibilities.
- Specialized capabilities.
- Complementary capabilities.
- Transversal protection reminders.
- Ambiguous responsibility boundaries.

Consolidation must preserve:

- Previously validated functional scope.
- Applicable fundamental protections.
- Functional meaning.
- Historical identifiers.
- Traceability relationships.

No feature must be silently removed
solely because its description resembles
another feature description.

The final exhaustive catalog audit must
determine whether concerned features
should be preserved, referenced, specialized,
consolidated or deprecated.


## 8. Global Functional Lifecycle

### 8.1. Complete Reorganization Lifecycle

MAYOMABO supports a complete mailbox
organization lifecycle.

The following sequence illustrates a
comprehensive reorganization scenario.

    DOM-01
    Connection
        |
        v
    DOM-02
    Inventory
        |
        v
    DOM-03
    Audit and Diagnosis
        |
        v
    DOM-04
    Classification Architecture
        |
        v
    DOM-05
    Rule Management
        |
        v
    DOM-06
    Intelligent Classification
        |
        v
    DOM-07
    Simulation and Planning
        |
        v
    DOM-10
    Applicable Authorization and Validation
        |
        v
    DOM-08
    Controlled Execution and Verification
        |
        v
    DOM-12
    Result Evaluation
        |
        v
    DOM-09
    Continuous Maintenance

The lifecycle may subsequently involve
information updates, reassessment,
correction and further organizational
improvement.

### 8.2. Transversal Functional Mechanisms

The following domains may intervene
throughout the functional lifecycle.

| Domain | Transversal Responsibility |
| --- | --- |
| DOM-10 | Supervision and authorizations. |
| DOM-11 | Traceability and restoration. |
| DOM-12 | Statistics and reports. |
| DOM-13 | Search and exploration. |
| DOM-14 | Configuration and personalization. |
| DOM-15 | Security and confidentiality. |
| DOM-16 | Portability and interoperability. |

Authorization and security controls
must intervene whenever applicable.

They must not be restricted to a single
stage of the illustrated lifecycle.

### 8.3. Lifecycle Flexibility

The complete reorganization lifecycle
does not represent a mandatory sequence
for every MAYOMABO usage scenario.

Users may independently perform supported
activities such as:

- Connecting an account.
- Consulting an existing inventory.
- Performing a targeted audit.
- Editing a classification architecture.
- Testing a rule.
- Reviewing classification proposals.
- Simulating an operation.
- Searching eligible information.
- Reviewing historical operations.
- Exporting a report.
- Performing authorized maintenance.

Activities must remain subject to their
applicable prerequisites, dependencies
and fundamental protections.

### 8.4. Continuous Improvement

Mailbox organization may evolve through
successive functional cycles involving:

- Information collection.
- Diagnosis.
- Classification evaluation.
- User correction.
- Organizational adaptation.
- Rule improvement.
- Simulation.
- Controlled execution.
- Result verification.
- Maintenance.

Continuous improvement must not imply
uncontrolled modification of rules,
architectures or authorizations.

Applicable validation and versioning
requirements must remain effective.

### 8.5. Lifecycle Representation Boundaries

The functional lifecycle describes
relationships between business capabilities.

It does not establish:

- A definitive software architecture.
- A mandatory technical execution pipeline.
- A specific communication mechanism.
- A specific persistence mechanism.
- A specific workflow engine.
- A mandatory synchronous processing model.

These aspects remain subject to subsequent
technical specification.


## 9. Functional Scope Compliance

### 9.1. Scope Categories

The functional catalog must remain
consistent with the validated functional
scope.

| Scope Category | Interpretation |
| --- | --- |
| Primary Features | Core capabilities associated with MAYOMABO's principal objectives. |
| Complementary Features | Additional capabilities subject to prioritization. |
| Potential Long-Term Evolution | Future capabilities without an initial implementation commitment. |
| Out-of-Scope Features | Excluded capabilities. |

The presence of a feature within the
catalog does not independently establish
its inclusion within the initial release.

### 9.2. Permanent Functional Exclusions

The following capabilities remain
excluded from MAYOMABO's functional scope:

- Permanent deletion of mailbox messages by MAYOMABO.
- Automatic or manual emptying of mailbox trash by MAYOMABO.
- Hosting a mailbox service.
- Replacing antivirus or antispam software.
- Bulk commercial communication distribution.
- Unauthorized mailbox surveillance.
- Commercial exploitation of personal information.

These exclusions must remain effective
across functional domains, integrations,
automation levels and release versions.

### 9.3. Controlled Trash Operations

Moving messages to the provider trash
remains distinguishable from permanent
message deletion.

Trash operations may be supported:

- Through explicit manual operations.
- Through validated proposals.
- Through authorized automated operations under strict conditions.

Applicable fundamental protections,
authorization requirements, simulation
requirements and provider limitations
must remain effective.

Provider-specific retention and automatic
purging behavior must be considered.

Trash operations are not included within
the initial MVP scope.

### 9.4. Potential Full Mail Client Evolution

Development of a complete mail client
remains a potential long-term evolution.

It does not constitute an obligatory
capability of the initial functional scope.

The current catalog primarily concerns
mailbox understanding, organization,
classification, controlled reorganization
and continuous maintenance.

### 9.5. Scope Reference

The authoritative functional scope
boundaries are documented in the
[Functional Scope](04-functional-scope.md)
document.


## 10. Relationship with Project Requirements

### 10.1. Functional Features and Functional Requirements

Functional features describe identified
capabilities of MAYOMABO.

Functional requirements describe expected
functional behavior and obligations.

The two concepts must remain distinguishable.

| Reference | Purpose |
| --- | --- |
| PRB | Identifies a user problem. |
| BSN | Identifies a user need. |
| DOM | Identifies a functional domain. |
| FCT | Identifies a functional feature. |
| REQ-F | Identifies a functional requirement. |
| REQ-NF | Identifies a non-functional requirement. |
| RMB | Identifies a fundamental business rule. |
| TST | Identifies a test case. |

A functional feature identifier must not
automatically be treated as a functional
requirement identifier.

The detailed functional requirement
register must preserve traceability to
the relevant functional features.

### 10.2. Fundamental Business Rules

Functional features must comply with
applicable fundamental business rules.

A feature description does not independently
authorize behavior prohibited by a
fundamental business rule.

Applicable fundamental protections must
remain effective regardless of:

- Functional domain.
- User configuration.
- Automation level.
- Execution trigger.
- External integration.
- Implementation technology.
- Release priority.

Fundamental business rules are documented
in the
[Business Rules](06-business-rules.md)
document.

### 10.3. Non-Functional Requirements

Functional features must satisfy applicable
non-functional requirements.

These requirements may concern:

- Performance.
- Resource consumption.
- Scalability.
- Reliability.
- Availability.
- Security.
- Confidentiality.
- Usability.
- Accessibility.
- Interoperability.
- Portability.
- Maintainability.
- Testability.
- Observability.
- Artificial intelligence quality.
- Internationalization.

Applicable requirements are documented
in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

### 10.4. Constraints and Dependencies

Functional capabilities remain subject
to applicable constraints and dependencies.

The identification of a functional
feature does not independently establish
its technical, regulatory or economic
feasibility.

Applicable constraints and dependencies
are documented in the
[Constraints and Dependencies](08-constraints-and-dependencies.md)
document.

### 10.5. Traceability Relationships

Functional features must remain traceable
to applicable:

- User problems.
- User needs.
- Functional requirements.
- Functional domains.
- Fundamental business rules.
- Non-functional requirements.
- Verification mechanisms.
- Test cases.

These relationships may be many-to-many.

Each feature nevertheless retains one
primary functional domain.

Detailed traceability conventions and
relationships are documented in the
[Traceability](10-traceability.md) document.


## 11. Prioritization and Release Assignment

### 11.1. Target Scope and Implementation Scope

The functional catalog describes the
overall target functional scope.

The implementation scope of an individual
release represents a selected subset
of this catalog.

The two scopes must remain distinguishable.

### 11.2. Prioritization Method

Functional features and requirements
are prioritized according to the
validated MoSCoW approach.

| Priority | Interpretation |
| --- | --- |
| Must Have | Required within the concerned implementation scope. |
| Should Have | Important but not indispensable within that scope. |
| Could Have | Desirable when resources and priorities permit. |
| Won't Have | Not included within the concerned implementation scope. |

Priority assignments must be interpreted
according to their associated release
or implementation scope.

A feature excluded from the MVP may
remain part of the long-term functional
scope.

### 11.3. Prioritization Criteria

Prioritization must consider applicable:

- User value.
- Functional necessity.
- Security requirements.
- Functional dependencies.
- Implementation complexity.
- Associated risks.

Prioritization must not independently
authorize removal of fundamental
protections.

### 11.4. Fundamental Protection Requirements

Applicable fundamental protections are
mandatory for implemented capabilities.

A feature may be deferred to a subsequent
release.

The protections required for an implemented
feature must not be deferred independently
when their absence would violate applicable
fundamental obligations.

### 11.5. Initial Release Orientation

The MVP focuses on a complete but
controlled mailbox organization lifecycle.

Its principal orientations include:

- Local individual usage.
- Gmail as the initial mailbox provider.
- One active mailbox account.
- Windows and Linux support.
- Manual and assisted autonomy levels.
- Deterministic classification capabilities.
- Controlled remote modifications.
- Applicable simulation and validation.
- Result verification and restoration.
- Manual maintenance.
- Essential information exports.
- No mandatory artificial intelligence dependency.
- No mandatory paid infrastructure.

Detailed release scope and prioritization
are documented in the
[MVP and Roadmap](09-mvp-and-roadmap.md)
document.

### 11.6. Individual Feature Prioritization

Individual feature priorities and release
assignments must be consolidated against
the validated MVP and roadmap.

The presence of a feature within this
document does not establish its priority
or release assignment.

Feature identifiers must remain unchanged
when priorities or release assignments
evolve.


## 12. Catalog Maintenance and Validation

### 12.1. Catalog Evolution

The functional catalog may evolve
throughout the project lifecycle.

Changes may include:

- Addition of newly identified features.
- Clarification of existing features.
- Specialization of existing capabilities.
- Consolidation of overlapping features.
- Correction of inconsistencies.
- Deprecation of obsolete features.
- Revision of functional responsibility boundaries.

Changes must preserve applicable
traceability and identifier stability.

### 12.2. Validated Functional Decisions

Previously validated functional orientations
must not be silently modified during
documentation consolidation.

A change affecting a validated functional
decision must be explicitly identified
and evaluated.

Applicable decision documentation must
be updated when necessary.

### 12.3. Subsequent Technical Specification

The functional catalog does not establish
definitive decisions concerning:

- Programming languages.
- Application frameworks.
- Software architecture.
- Database technologies.
- Persistence mechanisms.
- Provider integration libraries.
- Artificial intelligence engines.
- Communication protocols.
- Deployment mechanisms.
- User interface implementation.
- Exchange format schemas.

These decisions remain subject to
subsequent technical specification.

### 12.4. Final Catalog Audit

The final exhaustive functional audit
must evaluate:

- Functional identifier uniqueness.
- Functional identifier continuity.
- Identifier reference validity.
- Functional domain consistency.
- Feature responsibility boundaries.
- Duplicate and overlapping features.
- User need coverage.
- Functional requirement coverage.
- Business rule consistency.
- Non-functional requirement applicability.
- Functional scope compliance.
- MVP consistency.
- Release assignment consistency.
- Traceability completeness.
- Documentary consistency.

The audit must distinguish identified
issues from confirmed inconsistencies.

Any consolidation must preserve validated
functional meaning and applicable
fundamental protections.

### 12.5. Catalog Status

| Validation Area | Status |
| --- | --- |
| Functional Domain Orientations | Validated |
| Functional Domain Families | Validated |
| Initial Functional Features | Identified |
| Additional Functional Feature Individualization | Documented |
| Conceptual User Need Coverage | Established |
| Principal Responsibility Boundaries | Established |
| Functional Scope Boundaries | Validated |
| Individual Feature Traceability | Pending Consolidation |
| Individual Feature Prioritization | Pending Consolidation |
| Exhaustive Duplicate and Overlap Audit | Pending |
| Exhaustive Documentary Consistency Audit | Pending |
| Technical Feasibility Verification | Pending |
| Final Functional Catalog Validation | Pending |

The functional catalog provides the
documentary basis for subsequent project
specification activities.

Its current completeness must not be
interpreted as implementation completeness
or final exhaustive validation.


## 13. Related Documents

| Document | Purpose |
| --- | --- |
| [Functional Specifications Overview](README.md) | Functional documentation structure and conventions. |
| [Vision and Objectives](01-vision-and-objectives.md) | Project vision, strategic objectives and founding orientations. |
| [Target Users](02-target-users.md) | Target user profiles and characteristics. |
| [Problems and Needs](03-problems-and-needs.md) | Identified user problems and needs. |
| [Functional Scope](04-functional-scope.md) | Functional scope and exclusions. |
| [Business Rules](06-business-rules.md) | Fundamental business obligations and protections. |
| [Non-Functional Requirements](07-non-functional-requirements.md) | Quality attributes and measurable requirements. |
| [Constraints and Dependencies](08-constraints-and-dependencies.md) | Technical, external, regulatory and economic constraints. |
| [MVP and Roadmap](09-mvp-and-roadmap.md) | Prioritization and progressive release scope. |
| [Traceability](10-traceability.md) | Relationships between functional reference elements. |
| [Reference Register](11-reference-register.md) | Identifier conventions and reference registers. |
| [Glossary](12-glossary.md) | Common functional terminology. |
