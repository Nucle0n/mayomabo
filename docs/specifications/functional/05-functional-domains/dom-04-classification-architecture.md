# MAYOMABO - DOM-04 - Classification Architecture

[Functional Requirements](../05-functional-requirements.md)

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
[Traceability](../10-traceability.md) document.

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
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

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

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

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

