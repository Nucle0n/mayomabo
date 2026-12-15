# MAYOMABO - DOM-07 - Simulation and Planning

[Functional Requirements](../05-functional-requirements.md)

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
in the [Business Rules](../06-business-rules.md) document.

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
in the [Business Rules](../06-business-rules.md) document.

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
[Traceability](../10-traceability.md) document.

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
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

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

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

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

