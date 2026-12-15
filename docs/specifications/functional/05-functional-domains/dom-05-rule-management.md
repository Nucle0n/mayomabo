# MAYOMABO - DOM-05 - Rule Management

[Functional Requirements](../05-functional-requirements.md)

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
[Non-Functional Requirements](../07-non-functional-requirements.md)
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
[Traceability](../10-traceability.md) document.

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
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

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

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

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

