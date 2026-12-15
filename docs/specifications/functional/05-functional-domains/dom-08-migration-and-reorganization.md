# MAYOMABO - DOM-08 - Migration and Reorganization

[Functional Requirements](../05-functional-requirements.md)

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
[Traceability](../10-traceability.md) document.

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
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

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

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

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

