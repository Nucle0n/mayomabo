# MAYOMABO - Functional Documentation

## 1. Overview

This documentation serves as the functional reference for MAYOMABO
(Manage Your Mailbox), a project developed under the
Nucleon System Software Labs identity.

It defines the needs the application must address, its functional scope,
features, business rules, non-functional requirements, constraints
and development directions.

It serves as the reference for future technical specifications,
software architecture design, application development and validation.

## 2. Documentation Objectives

- Formalize the project needs and objectives.
- Precisely define the functional scope of the application.
- Identify and structure the expected features.
- Formalize business rules and protection mechanisms.
- Define non-functional requirements.
- Identify constraints, dependencies and risks.
- Define the MVP scope and planned future developments.
- Ensure requirements consistency and traceability.
- Facilitate project maintenance and evolution.

## 3. Documentation Structure

| Document | Description |
| --- | --- |
| [01 - Vision and Objectives](01-vision-and-objectives.md) | Project vision, purpose and objectives. |
| [02 - Target Users](02-target-users.md) | Target users and user profiles. |
| [03 - Problems and Needs](03-problems-and-needs.md) | Identified problems and business needs. |
| [04 - Functional Scope](04-functional-scope.md) | Functional scope, limitations and exclusions. |
| [05 - Functional Requirements](05-functional-requirements.md) | Functional domains, features and functional requirements. |
| [06 - Business Rules](06-business-rules.md) | Fundamental business rules and their normative relationships. |
| [07 - Non-Functional Requirements](07-non-functional-requirements.md) | Quality, performance, security and reliability requirements. |
| [08 - Constraints and Dependencies](08-constraints-and-dependencies.md) | Constraints, dependencies and risks. |
| [09 - MVP and Roadmap](09-mvp-and-roadmap.md) | Prioritization, MVP scope and development roadmap. |
| [10 - Traceability](10-traceability.md) | Relationships and traceability matrices. |
| [11 - Reference Register](11-reference-register.md) | Naming conventions, identifiers and reference systems. |
| [12 - Glossary](12-glossary.md) | Functional definitions and terminology. |

## 4. Founding Principles

The design of MAYOMABO is based on twelve founding principles:

1. Preservation.
2. User sovereignty.
3. Confidentiality.
4. Organizational freedom.
5. Decision-making prudence.
6. Controlled autonomy.
7. Anticipation.
8. Verification.
9. Traceability and reversibility.
10. Transparency.
11. Adaptability.
12. Independence.

These principles summarize the fundamental directions of the project.
They do not replace the detailed business rules.

## 5. Documentation Conventions

### 5.1. Identification

Elements of the functional reference documentation are assigned,
where necessary, unique and permanent identifiers within their
respective registers.

An identifier must never be reassigned to another element.

The complete naming conventions are defined in the
[Reference Register](11-reference-register.md).

### 5.2. Traceability

Problems, needs, requirements, features, business rules and future
tests must be linked to enable:

- Justification of features.
- Verification of business needs coverage.
- Identification of dependencies.
- Analysis of the consequences of changes.
- Requirements validation.

### 5.3. Evolution

The functional documentation evolves throughout the project lifecycle.

Any significant change must be documented and evaluated against
the affected requirements, business rules and dependencies.

Changes must preserve the consistency of the functional reference
documentation and the decision history.

### 5.4. Prioritization

Feature prioritization is based on the MoSCoW method:

- Must have: essential.
- Should have: important.
- Could have: desirable.
- Won't have: excluded from the scope of the release under consideration.

Applicable fundamental protections must not be excluded
for prioritization reasons.

## 6. Documentation Status

The functional documentation is currently being drafted
and consolidated.

Provisional quantitative targets must be confirmed through
technical evaluations and testing.

Completion of this documentation does not constitute evidence
of application compliance, as the application has yet to be developed.

## 7. Related Documents

- [General Documentation](../../README.md)
- [Specifications](../README.md)
- [Software Architecture](../../architecture/README.md)
- [Database Design](../../database/README.md)
- [Design and User Experience](../../design/README.md)
- [Architecture Decision Records](../../decisions/README.md)
- [Research and Experimentation](../../research/README.md)
- [Security and Privacy](../../security/README.md)
- [Project Overview](../../../README.md)
- [Contribution Guidelines](../../../CONTRIBUTING.md)
- [Changelog](../../../CHANGELOG.md)
