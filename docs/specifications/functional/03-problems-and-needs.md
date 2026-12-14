# MAYOMABO - Problems and Needs

## 1. Document Purpose

This document identifies the problems encountered by email users
and the user needs resulting from these problems.

It establishes a functional reference for the definition of
requirements, features, business rules and validation criteria.

The identified needs describe expected outcomes independently
of the technical solutions that may be implemented to satisfy them.

## 2. Identification and Traceability

### 2.1. Reference Elements

The functional reference documentation distinguishes between
the following elements:

| Prefix | Element | Description |
| --- | --- | --- |
| PRB | Problem | An identified difficulty or undesirable situation. |
| BSN | User need | An expected outcome addressing one or more problems. |
| REQ | Requirement | A condition or capability required to satisfy an identified need. |
| FCT | Feature | A functional capability provided by the application. |
| TST | Validation test | A test used to verify satisfaction of a requirement or expected behavior. |

Each element is identified by a unique and permanent identifier
within its respective register.

The detailed identification conventions are defined in the
[Reference Register](11-reference-register.md).

### 2.2. Traceability Principles

The following sequence illustrates the general traceability
relationship between reference elements:

    PRB -> BSN -> REQ -> FCT -> TST

This sequence does not imply a strictly linear relationship
between individual elements.

A problem may be associated with multiple user needs.

A user need may address multiple problems.

Similarly, requirements, features and validation tests
may have multiple relationships.

These relationships must enable the justification,
verification and evolution of the functional reference.

Detailed traceability relationships are maintained in the
[Traceability](10-traceability.md) document.

### 2.3. Illustrative Example

| Element | Example |
| --- | --- |
| Problem | A mailbox contains thousands of poorly classified messages. |
| User need | Regain a consistent mailbox organization. |
| Functional requirement | The application must enable analysis of the existing organization. |
| Feature | Mailbox structure audit. |
| Validation test | Verify that the inventory accurately represents existing labels. |

This example illustrates the traceability principle.

It does not introduce additional entries into the
validated reference registers.

## 3. Origin and Methodology

The identified problems originate primarily from:

- The initial Gmail mailbox analysis and reorganization experiment.
- Difficulties encountered during classification and migration.
- Identified automation and maintenance needs.
- Data preservation and confidentiality considerations.
- Operation traceability and restoration requirements.
- Generalization to anticipated future use cases.

Some problems were directly observed during the initial experiment.

Others, particularly those related to multiple accounts and
interoperability between email service providers, result from
generalization to potential future users.

These latter problems constitute design hypotheses rather than
needs confirmed through external user research.

The identified problems and needs are organized into nine areas.

These areas are used for analytical and documentation purposes
and must not be confused with the functional domains defined
in the [Functional Scope](04-functional-scope.md) document.

## 4. Problem Register

### 4.1. Accumulation and Information Overload

| ID | Problem |
| --- | --- |
| PRB-001 | Excessive accumulation of messages over time. |
| PRB-002 | Difficulty distinguishing important messages from less important messages. |
| PRB-003 | Large volume of repetitive or low-relevance communications. |
| PRB-004 | Feeling overwhelmed and difficulty regaining control of the mailbox. |

### 4.2. Organization and Classification

| ID | Problem |
| --- | --- |
| PRB-005 | Absence of a structured organization. |
| PRB-006 | Existing organization that has become inconsistent or obsolete. |
| PRB-007 | Excessive proliferation of folders, categories or labels. |
| PRB-008 | Incomplete or incorrect message classification. |
| PRB-009 | Difficulty defining an organization suited to individual needs. |
| PRB-010 | Difficulty evolving an existing organization. |

### 4.3. Search and Information Access

| ID | Problem |
| --- | --- |
| PRB-011 | Difficulty retrieving a specific message. |
| PRB-012 | Difficulty retrieving important documents or information. |
| PRB-013 | Scattered information related to the same topic. |
| PRB-014 | Difficulty identifying messages requiring particular attention. |

### 4.4. Productivity and Automation

| ID | Problem |
| --- | --- |
| PRB-015 | Excessive time spent on manual classification. |
| PRB-016 | Regular repetition of the same operations. |
| PRB-017 | Complexity of creating and maintaining traditional filters. |
| PRB-018 | Difficulty automating context-dependent classification. |
| PRB-019 | Progressive deterioration of the organization in the absence of maintenance. |

### 4.5. Security and Confidentiality

| ID | Problem |
| --- | --- |
| PRB-020 | Risk of exposure of personal or confidential data. |
| PRB-021 | Difficulty controlling authorizations granted to third-party applications. |
| PRB-022 | Risk of unwanted data transmission to external services. |
| PRB-023 | Risk of accidental loss or alteration of information. |
| PRB-024 | Difficulty identifying the processing performed on personal data. |

### 4.6. Control and Reversibility

| ID | Problem |
| --- | --- |
| PRB-025 | Difficulty anticipating the consequences of large-scale reorganization. |
| PRB-026 | Risk of unwanted operations being performed. |
| PRB-027 | Difficulty undoing a large number of changes. |
| PRB-028 | Absence or insufficiency of operation traceability. |
| PRB-029 | Difficulty detecting and correcting classification errors. |

### 4.7. Customization and Accessibility

| ID | Problem |
| --- | --- |
| PRB-030 | Predefined organizational structures that do not meet individual needs. |
| PRB-031 | Complexity of advanced tools for non-technical users. |
| PRB-032 | Insufficient configuration capabilities for advanced users. |
| PRB-033 | Difficulty adapting the degree of automation to individual preferences. |
| PRB-034 | Difficulty understanding decisions made by automated systems. |

### 4.8. Mailbox Analysis and Understanding

| ID | Problem |
| --- | --- |
| PRB-035 | Lack of visibility into the overall state of the mailbox. |
| PRB-036 | Difficulty identifying the main sources of message accumulation. |
| PRB-037 | Difficulty assessing the relevance of the existing organization. |
| PRB-038 | Difficulty measuring the benefits of reorganization. |
| PRB-039 | Difficulty tracking mailbox evolution over time. |

### 4.9. Interoperability and Long-Term Sustainability

| ID | Problem |
| --- | --- |
| PRB-040 | Differences between organizational systems across email service providers. |
| PRB-041 | Difficulty reproducing an organization across multiple accounts. |
| PRB-042 | Excessive dependency on a particular provider or service. |
| PRB-043 | Difficulty preserving rules and preferences when changing environments. |

## 5. User Need Register

A user need expresses a desired outcome independently
of the means used to achieve it.

Multiple problems may be addressed by the same user need.

Conversely, addressing a single problem may require
the satisfaction of multiple user needs.

The following register preserves the nine analytical areas
used in the problem register.

### 5.1. Accumulation and Information Overload

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-001 | Regain control of a mailbox containing a large volume of messages. | PRB-001, PRB-004 |
| BSN-002 | Distinguish messages according to their importance and relevance. | PRB-002, PRB-003 |
| BSN-003 | Reduce inbox clutter without losing information. | PRB-001, PRB-003, PRB-004 |
| BSN-004 | Identify messages requiring particular attention or action. | PRB-002, PRB-014 |

### 5.2. Organization and Classification

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-005 | Have a consistent and understandable organization suited to individual activities. | PRB-005, PRB-006, PRB-009 |
| BSN-006 | Assess and improve an existing organization. | PRB-006, PRB-007, PRB-037 |
| BSN-007 | Classify messages according to their nature, content and context. | PRB-008, PRB-018 |
| BSN-008 | Organize a message according to multiple complementary criteria when relevant. | PRB-008, PRB-009, PRB-013 |
| BSN-009 | Evolve an organization without losing existing classification information. | PRB-010, PRB-023, PRB-027 |
| BSN-010 | Identify uncertain, incomplete or incorrect classifications. | PRB-008, PRB-029 |
| BSN-011 | Reduce redundant, unnecessary or obsolete categories. | PRB-006, PRB-007 |

### 5.3. Search and Information Access

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-012 | Quickly retrieve a message or a set of relevant messages. | PRB-011, PRB-013 |
| BSN-013 | Easily retrieve important documents and information. | PRB-012 |
| BSN-014 | Group information related to the same topic, project or event. | PRB-013 |
| BSN-015 | Easily identify priority messages, pending actions and situations requiring follow-up. | PRB-002, PRB-014 |

These needs may initially be satisfied by improving
the organization of the existing mailbox, without requiring
the immediate development of a full-featured email client.

### 5.4. Productivity and Automation

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-016 | Reduce the time spent managing and classifying messages. | PRB-015, PRB-016 |
| BSN-017 | Automate repetitive and predictable operations. | PRB-016, PRB-017 |
| BSN-018 | Benefit from classification capable of accounting for message context. | PRB-018 |
| BSN-019 | Define and evolve individual management rules. | PRB-017, PRB-032 |
| BSN-020 | Maintain a consistent organization over time. | PRB-019 |
| BSN-021 | Benefit from occasional or continuous assistance according to individual preferences. | PRB-015, PRB-019, PRB-033 |

### 5.5. Security and Confidentiality

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-022 | Preserve the confidentiality of messages and personal data. | PRB-020, PRB-022 |
| BSN-023 | Control access authorizations granted to MAYOMABO. | PRB-021 |
| BSN-024 | Control the categories of data that may be accessed and analyzed. | PRB-020, PRB-021, PRB-024 |
| BSN-025 | Control and, if desired, prohibit data transmission to external services. | PRB-022 |
| BSN-026 | Preserve the integrity of messages, attachments and associated information. | PRB-023 |
| BSN-027 | Understand the nature, purpose and destination of the processing performed on personal data. | PRB-024 |

### 5.6. Control and Reversibility

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-028 | Understand the foreseeable consequences of an operation before its execution. | PRB-025 |
| BSN-029 | Authorize, reject or modify proposed operations. | PRB-026 |
| BSN-030 | Precisely define authorized and prohibited operations. | PRB-026, PRB-033 |
| BSN-031 | Be able to interrupt or suspend an ongoing operation. | PRB-026 |
| BSN-032 | Be able to undo changes when their nature permits it. | PRB-023, PRB-027 |
| BSN-033 | Access a detailed history of completed operations. | PRB-024, PRB-028 |
| BSN-034 | Verify operation results and identify anomalies. | PRB-028, PRB-029 |
| BSN-035 | Correct classification decisions and prevent the recurrence of the same errors. | PRB-029 |

### 5.7. Customization and Accessibility

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-036 | Customize mailbox organization according to individual needs. | PRB-009, PRB-030 |
| BSN-037 | Benefit from adaptable and optional organizational templates. | PRB-009, PRB-030, PRB-031 |
| BSN-038 | Use common features without advanced computer skills. | PRB-031 |
| BSN-039 | Have access to advanced configuration capabilities. | PRB-032 |
| BSN-040 | Configure the level of autonomy for each type of operation. | PRB-033 |
| BSN-041 | Understand the reasons behind MAYOMABO's decisions and recommendations. | PRB-034 |
| BSN-042 | Benefit from guidance suited to individual experience levels. | PRB-031, PRB-034 |
| BSN-043 | Use the application despite potential visual, motor or cognitive limitations. | PRB-031 |

### 5.8. Mailbox Analysis and Understanding

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-044 | Have an overview of the overall state of the mailbox. | PRB-035 |
| BSN-045 | Understand message distribution according to different criteria. | PRB-035, PRB-036 |
| BSN-046 | Identify the main sources of message accumulation and clutter. | PRB-036 |
| BSN-047 | Assess the consistency and effectiveness of the organization. | PRB-037 |
| BSN-048 | Compare the state of the mailbox before and after reorganization. | PRB-038 |
| BSN-049 | Measure the benefits of completed operations. | PRB-038 |
| BSN-050 | Track the evolution of the mailbox and its organization over time. | PRB-039 |

### 5.9. Interoperability and Long-Term Sustainability

| ID | User Need | Associated Problems |
| --- | --- | --- |
| BSN-051 | Be able to use MAYOMABO with different email service providers. | PRB-040, PRB-042 |
| BSN-052 | Be able to manage multiple email accounts. | PRB-041 |
| BSN-053 | Be able to reproduce or adapt an organization across different accounts. | PRB-040, PRB-041 |
| BSN-054 | Be able to preserve, export and reuse rules and preferences. | PRB-042, PRB-043 |
| BSN-055 | Be able to change environments without unnecessarily losing previous configuration work. | PRB-042, PRB-043 |

## 6. Register Summary

### 6.1. Distribution

| Analytical Area | Problems | User Needs |
| --- | ---: | ---: |
| Accumulation and Information Overload | 4 | 4 |
| Organization and Classification | 6 | 7 |
| Search and Information Access | 4 | 4 |
| Productivity and Automation | 5 | 6 |
| Security and Confidentiality | 5 | 6 |
| Control and Reversibility | 5 | 8 |
| Customization and Accessibility | 5 | 8 |
| Mailbox Analysis and Understanding | 5 | 7 |
| Interoperability and Long-Term Sustainability | 4 | 5 |
| **Total** | **43** | **55** |

### 6.2. Reference Ranges

| Register | First Identifier | Last Identifier | Total |
| --- | --- | --- | ---: |
| Problems | PRB-001 | PRB-043 | 43 |
| User needs | BSN-001 | BSN-055 | 55 |

These registers constitute the validated reference established
during the identification of problems and user needs.

Their contents may evolve through documented changes
without compromising identifier stability or traceability.

## 7. Problem Coverage

### 7.1. Coverage Definition

A problem is considered covered at this stage when it is
associated with at least one identified user need.

Problem coverage is calculated as follows:

    Problem coverage (%) =
        Number of problems associated with at least one user need
        / Total number of identified problems
        * 100

This indicator measures the completeness of the relationships
between the identified problems and user needs.

It does not measure functional implementation, application
effectiveness or requirement satisfaction.

### 7.2. Coverage Results

| Analytical Area | Covered Problems | Identified Problems | Coverage |
| --- | ---: | ---: | ---: |
| Accumulation and Information Overload | 4 | 4 | 100% |
| Organization and Classification | 6 | 6 | 100% |
| Search and Information Access | 4 | 4 | 100% |
| Productivity and Automation | 5 | 5 | 100% |
| Security and Confidentiality | 5 | 5 | 100% |
| Control and Reversibility | 5 | 5 | 100% |
| Customization and Accessibility | 5 | 5 | 100% |
| Mailbox Analysis and Understanding | 5 | 5 | 100% |
| Interoperability and Long-Term Sustainability | 4 | 4 | 100% |
| **Total** | **43** | **43** | **100%** |

Every identified problem is associated with at least one
user need.

This result does not establish that all actual problems
or needs of future users have been identified.

### 7.3. Subsequent Traceability

The identified user needs provide a reference for:

- Functional scope definition.
- Functional requirement identification.
- Feature definition.
- Business rule definition.
- Non-functional requirement identification.
- Feature prioritization.
- Validation test definition.

The coverage of user needs by requirements, features
and business rules must be evaluated separately.

Detailed relationships and coverage assessments are
maintained in the [Traceability](10-traceability.md) document.

## 8. Design Principles

The identification and interpretation of user needs
are based on the following principles.

### 8.1. Technological Independence

The identified needs must remain independent of
specific implementation technologies.

No programming language, framework, artificial intelligence
provider or storage system is imposed by this register.

### 8.2. Organizational Neutrality

MAYOMABO must not impose a universal organizational model.

The organizational architecture developed during the initial
Gmail experiment constitutes an example rather than
a mandatory structure for future users.

### 8.3. Configurable Autonomy

The identified needs must remain compatible with
the four autonomy levels defined in the
[Vision and Objectives](01-vision-and-objectives.md) document.

The degree of autonomy must remain configurable
within the applicable authorization and protection boundaries.

### 8.4. Data Preservation

Reducing mailbox clutter does not necessarily require
message deletion.

The satisfaction of user needs must remain subject to
the fundamental data preservation and protection rules
defined for MAYOMABO.

### 8.5. Extensibility

The identification of needs related to multiple accounts
and multiple email service providers does not require
their implementation in the initial release.

These needs must be considered when defining
the long-term functional scope of the application.

### 8.6. Accessibility

Potential visual, motor and cognitive limitations
must be considered when defining application requirements.

Accessibility must be integrated into functional
and usability decisions.

Detailed accessibility requirements are defined in the
[Non-Functional Requirements](07-non-functional-requirements.md)
document.

## 9. Relationship with the MVP

The user need register describes the identified needs
associated with the overall product vision.

It does not define the scope of the MVP.

The presence of a user need in this register does not
constitute a commitment to satisfy it in the initial release.

Prioritization and implementation scope are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

Applicable fundamental protections remain mandatory
regardless of feature prioritization.

## 10. Validation Status and Limitations

### 10.1. Validation Status

The following elements were validated during the
identification of problems and user needs:

- The 43 identified problems.
- Their distribution across nine analytical areas.
- The identification and traceability principles.
- The 55 identified user needs.
- The associations between problems and user needs.

This validation establishes the functional design reference.

It does not establish that the identified needs have already
been satisfied by an implemented application.

### 10.2. Methodological Limitations

The problem and user need registers are not the result
of a representative external user study.

Their completeness and relevance must be assessed
through future evaluations, testing and user feedback.

Additional problems and needs may be identified
during subsequent development phases.

### 10.3. Reference Evolution

Any modification of the problem or user need registers
must preserve:

- Identifier stability.
- Traceability relationships.
- The history of validated decisions.
- Consistency with related requirements and business rules.

New problems and user needs must receive new identifiers
in accordance with the project identification conventions.

Existing identifiers must not be reassigned to other elements.

## 11. Related Documents

- [Functional Documentation Overview](README.md)
- [Vision and Objectives](01-vision-and-objectives.md)
- [Target Users](02-target-users.md)
- [Functional Scope](04-functional-scope.md)
- [Functional Requirements](05-functional-requirements.md)
- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)
- [MVP and Roadmap](09-mvp-and-roadmap.md)
- [Traceability](10-traceability.md)
- [Reference Register](11-reference-register.md)
- [Glossary](12-glossary.md)
