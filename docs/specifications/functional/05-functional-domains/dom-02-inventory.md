# MAYOMABO - DOM-02 - Inventory

[Functional Requirements](../05-functional-requirements.md)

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
[Business Rules](../06-business-rules.md) document.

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
[Traceability](../10-traceability.md) document.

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
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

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

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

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

