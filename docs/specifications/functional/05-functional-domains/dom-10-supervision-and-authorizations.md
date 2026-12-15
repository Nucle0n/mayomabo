# MAYOMABO - DOM-10 - Supervision and Authorizations

[Functional Requirements](../05-functional-requirements.md)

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
[Business Rules](../06-business-rules.md) document.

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
the [Business Rules](../06-business-rules.md) document.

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
in the [Traceability](../10-traceability.md) document.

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
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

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

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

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

