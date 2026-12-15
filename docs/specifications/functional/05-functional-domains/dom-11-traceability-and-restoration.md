# MAYOMABO - DOM-11 - Traceability and Restoration

[Functional Requirements](../05-functional-requirements.md)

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
in the [Traceability](../10-traceability.md) document.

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
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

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

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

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

