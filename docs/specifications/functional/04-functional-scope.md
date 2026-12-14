# MAYOMABO - Functional Scope

## 1. Document Purpose

This document defines the overall functional scope of MAYOMABO.

It identifies:

- The functional domains of the application.
- The primary functional scope.
- The complementary functional scope.
- Potential long-term developments.
- Functional exclusions.
- Boundaries applicable to sensitive operations.

The functional scope describes the intended capabilities
of the product as a whole.

It must not be confused with the scope of the Minimum Viable
Product (MVP), which represents a restricted subset of
these capabilities.

The MVP scope and development priorities are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

## 2. Functional Scope Principles

The functional scope of MAYOMABO is based on the following
principles:

- Preservation of existing information.
- User sovereignty.
- Organizational freedom.
- Confidentiality and security.
- Configurable autonomy.
- Controlled execution of operations.
- Traceability and reversibility whenever possible.
- Technological independence.
- Progressive functional evolution.

The application must remain capable of evolving without
compromising its fundamental protections.

The inclusion of a capability within the overall functional
scope does not constitute a commitment to implement it
in the initial release.

## 3. Functional Domains

### 3.1. Domain Identification

The functional scope is organized into sixteen functional
domains derived from the identified user needs.

Each functional domain is assigned a permanent identifier
belonging to the DOM register.

| ID | Functional Domain | Purpose |
| --- | --- | --- |
| DOM-01 | Account and Connection Management | Connect and manage email accounts. |
| DOM-02 | Inventory | Catalog accessible messages, conversations, labels, folders and metadata. |
| DOM-03 | Audit and Diagnosis | Analyze the state and organization of a mailbox. |
| DOM-04 | Classification Architecture | Design, import, customize and evolve an organization. |
| DOM-05 | Rule Management | Define, test and maintain management and classification rules. |
| DOM-06 | Intelligent Classification | Determine relevant message classifications. |
| DOM-07 | Simulation and Planning | Prepare operations and assess their consequences before execution. |
| DOM-08 | Migration and Reorganization | Apply a new or modified organization. |
| DOM-09 | Continuous Maintenance | Maintain the organization as new messages arrive. |
| DOM-10 | Supervision and Authorization | Control, authorize, suspend and reject operations. |
| DOM-11 | Traceability and Restoration | Log, verify and undo changes whenever possible. |
| DOM-12 | Statistics and Reporting | Measure mailbox state, evolution and operation results. |
| DOM-13 | Search and Exploration | Explore mailbox data and analysis results. |
| DOM-14 | Configuration and Customization | Adapt MAYOMABO's behavior to user preferences. |
| DOM-15 | Security and Confidentiality | Control access, processing and data protection. |
| DOM-16 | Portability and Interoperability | Facilitate configuration reuse and support for different providers. |

### 3.2. Domain Relationships

Functional domains represent complementary areas of
responsibility within the application.

They must not be considered isolated or mutually
independent systems.

A feature may interact with multiple functional domains.

Each feature must nevertheless belong to a primary
functional domain to ensure consistent identification
and traceability.

Shared capabilities may be reused across multiple domains
without unnecessarily duplicating their definitions.

Security, confidentiality, authorization and data preservation
requirements apply across all relevant functional domains.

### 3.3. Domain Identification Stability

Functional domain identifiers must remain stable throughout
the project lifecycle.

The addition, modification or evolution of a functional domain
must preserve the consistency of existing references.

Detailed feature definitions are maintained in the
[Functional Requirements](05-functional-requirements.md)
document.

## 4. Scope Categories

The overall functional scope is divided into four categories.

| Category | Description |
| --- | --- |
| Primary scope | Capabilities directly contributing to the main purpose of MAYOMABO. |
| Complementary scope | Additional capabilities extending or improving the primary scope. |
| Long-term scope | Potential developments extending the positioning of the application. |
| Excluded scope | Capabilities that MAYOMABO is not intended or permitted to provide. |

These categories describe the functional positioning
of the product.

They do not replace release prioritization or the
MoSCoW prioritization method.

A capability belonging to the primary scope may be
introduced after the MVP.

A capability belonging to the complementary scope may
be prioritized earlier when justified by user needs,
dependencies or applicable protections.

## 5. Primary Functional Scope

The primary functional scope encompasses the capabilities
required to understand, organize, reorganize and sustainably
maintain a mailbox.

### 5.1. Account and Connection Management

- Connection to supported email service providers.
- Management of email account connections.
- Management of access authorizations.
- Disconnection of email accounts.
- Identification of available provider capabilities.

### 5.2. Mailbox Inventory and Analysis

- Inventory of accessible mailbox structures.
- Inventory of messages and associated metadata.
- Identification of existing organizational structures.
- Structural, quantitative and qualitative analysis.
- Identification of inconsistencies and anomalies.
- Identification of sources of message accumulation.
- Assessment of the existing organization.

### 5.3. Organizational Architecture

- Definition of customized organizational architectures.
- Creation and management of classification categories.
- Definition of classification dimensions.
- Support for different organizational models.
- Adaptation of existing organizational structures.
- Progressive evolution of the organization.

### 5.4. Classification and Rule Management

- Definition of user-specific classification rules.
- Definition of conditions, exceptions and priorities.
- Analysis of available and authorized information.
- Context-dependent message classification.
- Multi-criteria classification.
- Identification of uncertain or incomplete classifications.
- User correction of classification proposals.
- Controlled evolution of classification rules.

### 5.5. Simulation and Planning

- Simulation of proposed organizational changes.
- Identification of affected messages and structures.
- Assessment of foreseeable consequences.
- Identification of conflicts and risks.
- Preparation of execution plans.
- Presentation of proposed operations for validation.

### 5.6. Migration and Reorganization

- Deployment of authorized organizational structures.
- Application of validated classifications.
- Modification of message associations.
- Progressive migration between organizational structures.
- Controlled execution of large-scale operations.
- Verification of operation results.
- Preservation of unrelated information and associations.

### 5.7. Mailbox Maintenance

- Identification of new messages.
- Incremental classification.
- Application of authorized management rules.
- Detection of organizational inconsistencies.
- Maintenance of the existing organization.
- Identification of opportunities for improvement.
- Support for occasional or continuous assistance.

### 5.8. Supervision and User Control

- Presentation of proposed operations.
- Validation and rejection of proposals.
- Management of operation authorizations.
- Configuration of autonomy levels.
- Monitoring of ongoing operations.
- Interruption and suspension of operations.
- Presentation of operation results and limitations.

### 5.9. Traceability and Restoration

- Recording of significant operations.
- Identification of affected elements.
- Preservation of necessary reference information.
- Verification of applied changes.
- Identification of unsuccessful or uncertain operations.
- Restoration of changes whenever possible.
- Access to operation history.

### 5.10. Statistics, Search and Exploration

- Presentation of mailbox indicators.
- Analysis of message distribution.
- Comparison of mailbox states.
- Measurement of operation results.
- Search within accessible information.
- Exploration of classification and analysis results.

### 5.11. Configuration and Customization

- Configuration of application behavior.
- Customization of organizational preferences.
- Configuration of classification mechanisms.
- Configuration of autonomy levels.
- Management of confidentiality preferences.
- Configuration of available processing resources.

### 5.12. Import, Export and Portability

- Export of organizational architectures.
- Export of classification rules and preferences.
- Export of relevant analysis results and reports.
- Import of compatible organizational architectures.
- Import of compatible rules and configurations.
- Preservation and reuse of configuration work.

### 5.13. Security and Confidentiality

Security and confidentiality constitute cross-functional
capabilities of the primary scope.

They include:

- Protection of access credentials.
- Control of data access and processing.
- Prevention of unauthorized operations.
- Control of external data transmission.
- Protection of locally retained information.
- Preservation of mailbox integrity.
- Management of security-related events.

These capabilities are subject to the fundamental protections
defined in the [Business Rules](06-business-rules.md) and
[Non-Functional Requirements](07-non-functional-requirements.md)
documents.

## 6. Complementary Functional Scope

The complementary scope includes capabilities that extend
the usefulness, flexibility and effectiveness of MAYOMABO.

### 6.1. Multiple Accounts and Providers

- Management of multiple email accounts.
- Support for additional email service providers.
- Consolidated analysis of multiple accounts.
- Reuse and adaptation of organizational architectures
  across compatible accounts.

### 6.2. Advanced Message Analysis

- Identification of potentially redundant messages.
- Advanced analysis of message content.
- Attachment analysis.
- Extraction of relevant information from authorized data.
- Identification of relationships between messages
  and communications.

The identification of redundancy must not be interpreted
as authorization to delete messages.

### 6.3. Subscription Management

- Identification of recurring communications.
- Identification of newsletters and subscriptions.
- Assistance in evaluating the relevance of subscriptions.
- Assistance with unsubscribe operations.

Unsubscribe operations remain subject to applicable
authorization, security and external interaction requirements.

### 6.4. Organizational Optimization

- Recommendations for organizational improvements.
- Identification of redundant or obsolete categories.
- Recommendations for classification rule improvements.
- Controlled learning from user corrections and preferences.
- Assessment of organizational effectiveness.

Learning mechanisms must not independently extend
application authorizations or bypass validation requirements.

### 6.5. Advanced Reporting

- Detailed analysis reports.
- Customized indicators.
- Advanced comparisons between mailbox states.
- Longitudinal analysis.
- Evaluation of organizational and productivity benefits.

### 6.6. Organizational Templates

- Provision of optional organizational templates.
- Customization of existing templates.
- Import and export of compatible templates.
- Reuse of organizational configurations.

Templates must remain optional and adaptable.

### 6.7. Priority and Action Management

- Identification of priority communications.
- Identification of messages requiring attention.
- Identification of potential pending actions.
- Assistance with communication follow-up.
- Configurable notifications and reminders.

These capabilities must distinguish verified information
from inferred priorities or suggested actions.

## 7. Potential Long-Term Functional Scope

MAYOMABO may progressively evolve beyond its initial
positioning as a complementary email management application.

Potential long-term developments include the following.

### 7.1. Full-Featured Email Client

- Reading messages.
- Composing messages.
- Sending messages.
- Replying to and forwarding messages.
- Managing drafts.
- Managing everyday email communications.

These capabilities would enable MAYOMABO to become
a full-featured email client.

They are not required for the initial product positioning.

### 7.2. Advanced Communication Assistance

- Writing assistance.
- Message summarization.
- Translation assistance.
- Contextual communication assistance.

These capabilities remain subject to applicable
confidentiality and authorization requirements.

### 7.3. Collaborative and Organizational Use

- Collaborative mailbox management.
- Shared mailbox management.
- Multi-user environments.
- Centralized configuration.
- Role and permission management.
- Administrative supervision.
- Shared organizational policies.

### 7.4. External Integrations

- Integration with compatible third-party applications.
- Integration with existing information systems.
- Exchange of authorized information with external tools.

External integrations must comply with the same applicable
protections as native application capabilities.

### 7.5. Development Commitment

The identification of these potential capabilities
does not constitute a commitment to implement them.

Their development will depend on:

- Confirmed user needs.
- Technical feasibility.
- Regulatory constraints.
- Available development resources.
- Project priorities.
- Security and confidentiality requirements.

## 8. Excluded Functional Scope

The following capabilities are excluded from the intended
functional scope of MAYOMABO.

### 8.1. Email Service Hosting

MAYOMABO is not intended to become an email service provider.

The following capabilities are excluded:

- Hosting an independent email service.
- Operating an SMTP server as an email service.
- Operating an IMAP server as an email service.
- Providing independent email hosting infrastructure.

This exclusion does not prevent the use of standard
email protocols or official provider interfaces
to access supported email services.

### 8.2. Replacement of Specialized Security Systems

MAYOMABO is not intended to replace:

- Antivirus software.
- Dedicated antispam systems.
- Specialized email security infrastructure.

The application must nevertheless implement the protections
necessary for its own operation.

### 8.3. Mass Marketing

MAYOMABO is not intended to provide:

- Bulk marketing campaign management.
- Mass promotional email distribution.
- Dedicated email marketing automation.

### 8.4. Unauthorized Surveillance

The application must not provide capabilities intended
to enable unauthorized monitoring or surveillance
of email communications.

Access to email accounts and associated information
must remain subject to legitimate authorizations
and applicable legal requirements.

### 8.5. Commercial Exploitation of Personal Data

MAYOMABO must not commercially exploit personal data
obtained through mailbox access or analysis.

The following practices are excluded:

- Sale of personal data.
- Unauthorized commercial use of correspondence.
- Unauthorized exploitation of mailbox information.

### 8.6. Permanent Message Deletion

Permanent message deletion by MAYOMABO is prohibited.

The application must not provide operations that:

- Permanently delete messages.
- Empty the trash.
- Circumvent provider mechanisms intended to prevent
  irreversible message deletion.

This prohibition applies to all autonomy levels
and all releases of MAYOMABO.

Moving messages to the trash is a distinct operation
subject to the conditions defined in Section 9.

## 9. Archiving, Trash and Data Preservation

### 9.1. General Principles

Mailbox organization and clutter reduction must not
systematically result in message deletion.

MAYOMABO must distinguish between:

- Message classification.
- Modification of organizational associations.
- Removal of an organizational association.
- Archiving.
- Moving a message to the trash.
- Permanent message deletion.

These operations have different consequences and must
not be presented as equivalent.

### 9.2. Archiving

Archiving may be supported as a mailbox management operation.

Archiving must:

- Preserve the message and its attachments.
- Respect applicable authorizations.
- Account for provider-specific behavior.
- Preserve unrelated organizational information.
- Remain subject to applicable verification
  and restoration requirements.

Large-scale archiving must be subject to mandatory
simulation and applicable validation requirements.

### 9.3. Moving Messages to the Trash

Moving messages to the trash belongs to the overall
functional scope under strict conditions.

The selected functional direction permits:

- Explicit manual trash operations.
- Trash operations proposed by the application
  and validated by the user.
- Automated trash operations within explicitly authorized
  and restricted policies.

Automated trash operations must be disabled by default.

Their availability does not imply authorization
to perform them.

### 9.4. Conditions Applicable to Trash Operations

Trash operations must remain subject to:

- Explicit and applicable authorization.
- Clearly defined operation scope.
- Applicable protection and exclusion rules.
- Assessment of foreseeable consequences.
- Mandatory simulation for large-scale or automated operations.
- Applicable validation requirements.
- Operation limits and safeguards.
- Traceability of performed changes.
- Verification of actual results.
- Restoration capabilities whenever available.

The application must not bypass these protections
by dividing a large-scale operation into smaller operations.

The application must abstain from performing an operation
when its mandatory protection conditions cannot be satisfied.

### 9.5. Provider Retention and Automatic Purging

Email service providers may automatically and permanently
delete messages after a retention period in the trash.

Moving a message to the trash may therefore result
in irreversible message loss at a later time.

MAYOMABO must account for known provider retention
and automatic purging policies.

The user must be informed of applicable consequences
and restoration limitations.

An operation must not be presented as indefinitely reversible
when the provider does not guarantee such reversibility.

Trash operations must be blocked when their consequences
are incompatible with applicable mandatory protections.

### 9.6. Relationship with the MVP

Trash operations are excluded from the MVP.

Archiving and advanced mailbox cleanup capabilities
will be introduced according to the priorities defined
in the [MVP and Roadmap](09-mvp-and-roadmap.md) document.

Permanent message deletion and emptying the trash
remain prohibited regardless of future developments.

## 10. Autonomy and Authorization Boundaries

### 10.1. Supported Autonomy Levels

The overall functional scope accounts for the four
autonomy levels defined for MAYOMABO.

| Level | Mode |
| --- | --- |
| N1 | Manual Mode |
| N2 | Assisted Mode |
| N3 | Semi-Autonomous Mode |
| N4 | Autonomous Mode |

These levels describe the degree of user intervention
required during operations.

They do not independently determine the operations
the application is authorized to perform.

### 10.2. Authorization Independence

The availability of a feature must not constitute
authorization to use it.

The application must distinguish between:

- Functional availability.
- Provider capabilities.
- User authorizations.
- Operation validation.
- Autonomy level.
- Applicable protection conditions.

An operation may only be performed when all mandatory
conditions applicable to that operation are satisfied.

### 10.3. Fundamental Protection Boundaries

Fundamental protections apply independently of:

- User profile.
- Technical skill level.
- Selected organizational architecture.
- Classification method.
- Autonomy level.
- Artificial intelligence engine.
- Email service provider.

No functional capability may bypass these protections.

Detailed normative conditions are defined in the
[Business Rules](06-business-rules.md) document.

## 11. Artificial Intelligence Boundaries

Artificial intelligence may contribute to analysis,
classification, recommendations and assistance.

Its use must remain optional.

Fundamental application capabilities must not depend
on the availability of an artificial intelligence engine.

Artificial intelligence mechanisms must remain subject to:

- Authorized data access.
- Authorized processing.
- Confidentiality requirements.
- Resource and cost limitations.
- Independent result validation.
- Applicable business rules.
- Operation authorization requirements.

An artificial intelligence engine must not independently
perform uncontrolled mailbox modifications.

The inclusion of AI-assisted capabilities within the
functional scope does not impose a particular engine,
provider or implementation technology.

## 12. Provider and Environment Boundaries

MAYOMABO must account for differences between supported
email service providers.

These differences may concern:

- Available information.
- Organizational models.
- Supported operations.
- Authorization mechanisms.
- Provider-specific restrictions.
- Retention policies.
- Restoration capabilities.
- Interface limitations.

A capability included within the overall functional scope
may not be available for every provider or environment.

The application must identify relevant limitations
and must not silently substitute an operation with
a semantically different or less protective operation.

The initial development scope prioritizes Gmail,
local execution and individual use on Windows and Linux.

Support for additional providers and environments
will be introduced progressively.

Detailed constraints and dependencies are defined in the
[Constraints and Dependencies](08-constraints-and-dependencies.md)
document.

## 13. Relationship with the MVP and Roadmap

The overall functional scope represents the intended
long-term positioning of MAYOMABO.

The MVP represents a restricted implementation scope
intended to deliver a coherent and usable initial product.

The following distinctions must be preserved:

- Functional scope does not define implementation order.
- Functional domain membership does not define priority.
- Primary scope does not imply immediate implementation.
- Complementary scope does not imply low priority.
- Potential long-term scope does not constitute
  a delivery commitment.
- Excluded capabilities must not be introduced
  through ordinary feature prioritization.

Applicable fundamental protections must not be excluded
from a release for prioritization reasons.

Release-specific capabilities, priorities and acceptance
criteria are defined in the
[MVP and Roadmap](09-mvp-and-roadmap.md) document.

## 14. Scope Evolution and Validation

### 14.1. Scope Evolution

The functional scope may evolve throughout
the project lifecycle.

Significant changes must be documented and evaluated
with regard to:

- Identified user needs.
- Functional domain responsibilities.
- Existing requirements.
- Fundamental business rules.
- Security and confidentiality.
- Technical and regulatory constraints.
- Development priorities.
- Traceability relationships.

The addition of a capability must not silently invalidate
previously established protections or exclusions.

### 14.2. Validation Status

The following elements were validated during the
functional scope definition phase:

- The sixteen functional domains.
- The primary functional scope.
- The complementary functional scope.
- The potential long-term functional scope.
- The functional exclusions.
- The conditional inclusion of trash operations.

Subsequent functional definition phases refined
the applicable protections, operational conditions,
constraints and release priorities.

This document consolidates these validated directions.

It does not constitute evidence of technical feasibility
or implementation compliance.

### 14.3. Subsequent Documentation

Detailed capabilities and requirements are maintained
in their respective functional reference documents.

The consistency of the functional scope with user needs,
features, business rules and release priorities must be
verified during the final functional documentation audit.

## 15. Related Documents

- [Functional Documentation Overview](README.md)
- [Vision and Objectives](01-vision-and-objectives.md)
- [Target Users](02-target-users.md)
- [Problems and Needs](03-problems-and-needs.md)
- [Functional Requirements](05-functional-requirements.md)
- [Business Rules](06-business-rules.md)
- [Non-Functional Requirements](07-non-functional-requirements.md)
- [Constraints and Dependencies](08-constraints-and-dependencies.md)
- [MVP and Roadmap](09-mvp-and-roadmap.md)
- [Traceability](10-traceability.md)
- [Reference Register](11-reference-register.md)
- [Glossary](12-glossary.md)
