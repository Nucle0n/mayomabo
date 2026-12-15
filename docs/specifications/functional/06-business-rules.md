# MAYOMABO - Business Rules

## 1. Purpose and normative scope

This document defines the fundamental business rules validated in phase 01.06. They govern all applicable features, automation, AI engines and integrations, independently of implementation technology. User rules are subordinate to fundamental business rules; invariants cannot be disabled by configuration. Applicable protections cannot be omitted for release prioritization.

## 2. Rule types and identification

| ID | Type | Meaning |
| --- | --- | --- |
| RMB-T01 | Invariant | Cannot be bypassed through configuration. |
| RMB-T02 | Conditional | Mandatory when applicable conditions are met. |
| RMB-T03 | Configurable | User-defined behavior within permitted limits. |
| RMB-T04 | Default | Initial behavior adjustable within permitted limits. |

Types may be combined where appropriate. Identifiers are permanent and must not be reassigned. Each rule has one primary normative family. The compact register retains the original rule types; detailed scope, exceptions, violation behavior and individual test mappings remain subject to consolidation.

## 3. Founding principles

Preservation; user sovereignty; confidentiality; organizational freedom; decision-making prudence; controlled autonomy; anticipation; verification; traceability and reversibility; transparency; adaptability; independence. These summarize the validated obligations and do not replace them.

## 4. Normative hierarchy and admissibility

1. Fundamental constraints.
2. Applicable external constraints.
3. Authorizations and restrictions.
4. Protection rules.
5. Processing rules.
6. Default behavior.

The first three levels are cumulative. Applicable prohibitions prevail over conflicting permissions. Unresolved mandatory conflicts require abstention.

An operation is admissible only when fundamental constraints, external capabilities and constraints, effective authorizations, protections and limits, required simulation and validation, operational dependencies and mandatory guarantees are all satisfied. Nonapplicable conditions are satisfied by definition; unknown mandatory conditions block execution. Admissibility does not itself trigger execution. Decision engines must not bypass independent controls.

## 5. Family register

| Family | Name | Rule range | Count |
| --- | --- | --- | ---: |
| RMB-F01 | Integrity and Preservation | RMB-001 to RMB-030 | 30 |
| RMB-F02 | Access and Authorization | RMB-031 to RMB-065 | 35 |
| RMB-F03 | Confidentiality | RMB-066 to RMB-100 | 35 |
| RMB-F04 | Organization | RMB-101 to RMB-140 | 40 |
| RMB-F05 | Classification | RMB-141 to RMB-185 | 45 |
| RMB-F06 | Rules and Automation | RMB-186 to RMB-235 | 50 |
| RMB-F07 | Artificial Intelligence | RMB-236 to RMB-285 | 50 |
| RMB-F08 | Simulation and Validation | RMB-286 to RMB-335 | 50 |
| RMB-F09 | Operation Execution | RMB-336 to RMB-385 | 50 |
| RMB-F10 | Autonomy and Maintenance | RMB-386 to RMB-435 | 50 |
| RMB-F11 | Traceability and Restoration | RMB-436 to RMB-485 | 50 |
| RMB-F12 | Quality and Transparency | RMB-486 to RMB-535 | 50 |
| RMB-F13 | Configuration and Customization | RMB-536 to RMB-585 | 50 |
| RMB-F14 | Portability and Interoperability | RMB-586 to RMB-635 | 50 |
| | Total | | 635 |

## 6. Business rule catalog

Each row defines one obligation. Imperative wording describes required behavior subject to the original rule type and applicable conditions. Security is transversal.

### 6.1. RMB-F01 - Integrity and Preservation

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-001 | Permanent deletion of messages by MAYOMABO is prohibited. | RMB-T01 |
| RMB-002 | Emptying trash is prohibited, even at the user's request. | RMB-T01 |
| RMB-003 | Preserve original message content. | RMB-T01 |
| RMB-004 | Preserve original attachment content. | RMB-T01 |
| RMB-005 | Preserve original metadata not intended to be modified. | RMB-T01 |
| RMB-006 | Prohibit unauthorized remote modifications. | RMB-T01 |
| RMB-007 | Preserve information and associations outside the operation's scope. | RMB-T01 |
| RMB-008 | Respect applicable message and category protections. | RMB-T02 |
| RMB-009 | Preserve read/unread status by default. | RMB-T04 |
| RMB-010 | Preserve importance and follow-up markers by default. | RMB-T04 |
| RMB-011 | Preserve inbox membership by default. | RMB-T04 |
| RMB-012 | Preserve existing classifications outside the authorized scope. | RMB-T01 |
| RMB-013 | Preserve old associations until their replacements have been verified. | RMB-T02 |
| RMB-014 | Do not automatically delete categories solely because they are empty or rarely used. | RMB-T01 |
| RMB-015 | Limit modifications to necessary and authorized changes. | RMB-T01 |
| RMB-016 | Disable automatic trash operations by default. | RMB-T04 |
| RMB-017 | Require specific authorization for every trash operation. | RMB-T02 |
| RMB-018 | Allow the user to prohibit all trash operations by MAYOMABO. | RMB-T03 |
| RMB-019 | Require prior simulation before bulk trash operations or activation of automatic trash rules. | RMB-T02 |
| RMB-020 | Do not automatically trash messages solely on uncertain classification. | RMB-T01 |
| RMB-021 | Allow quantitative limits on automatic trash operations. | RMB-T03 |
| RMB-022 | Inform users of provider retention and automatic deletion policies. | RMB-T02 |
| RMB-023 | Allow restoration of trashed messages while accessible and restorable. | RMB-T02 |
| RMB-024 | Do not treat absence from an inventory as proof of deletion. | RMB-T01 |
| RMB-025 | Do not assume existing classifications are necessarily correct. | RMB-T01 |
| RMB-026 | Preserve original data during local analysis, simulation and transformation. | RMB-T01 |
| RMB-027 | Distinguish local data erasure from remote deletion. | RMB-T01 |
| RMB-028 | Do not automatically remove remote organization when removing an account or abandoning MAYOMABO. | RMB-T01 |
| RMB-029 | Block operations whose loss risk is incompatible with applicable protections. | RMB-T02 |
| RMB-030 | Do not claim full reversibility when it cannot be established. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-001 to RMB-008 | BSN-003, BSN-026, BSN-029, BSN-030 |
| RMB-009 to RMB-015 | BSN-009, BSN-026, BSN-028, BSN-030, BSN-032 |
| RMB-016 to RMB-023 | BSN-003, BSN-026, BSN-028, BSN-029, BSN-030, BSN-032, BSN-040 |
| RMB-024 to RMB-030 | BSN-009, BSN-010, BSN-026, BSN-032, BSN-034, BSN-054, BSN-055 |

Primary domains: DOM-02, DOM-04, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-15, DOM-16.

### 6.2. RMB-F02 - Access and Authorization

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-031 | Require valid authorization for all mailbox access. | RMB-T01 |
| RMB-032 | Apply least privilege. | RMB-T01 |
| RMB-033 | Request permissions progressively according to features used. | RMB-T02 |
| RMB-034 | Distinguish provider permissions from internal MAYOMABO authorizations. | RMB-T01 |
| RMB-035 | Inform users of the nature, scope and purpose of requested permissions. | RMB-T01 |
| RMB-036 | Do not exploit technical permissions beyond authorized functional scope. | RMB-T01 |
| RMB-037 | Isolate permissions and authorizations between accounts. | RMB-T01 |
| RMB-038 | Require explicit authorization for cross-account processing. | RMB-T02 |
| RMB-039 | Distinguish access, analysis, retention, transmission, export and local erasure authorizations. | RMB-T01 |
| RMB-040 | Allow account-specific authorizations. | RMB-T03 |
| RMB-041 | Allow operation-specific authorizations. | RMB-T03 |
| RMB-042 | Allow authorizations restricted to a data scope. | RMB-T03 |
| RMB-043 | Allow time-limited authorizations. | RMB-T03 |
| RMB-044 | Allow conditions and limits on authorizations. | RMB-T03 |
| RMB-045 | Do not infer authorization from silence or lack of response. | RMB-T01 |
| RMB-046 | Do not allow user rules to extend their own authorizations. | RMB-T01 |
| RMB-047 | Do not allow AI engines to grant themselves permissions. | RMB-T01 |
| RMB-048 | Check applicable authorizations before each operation. | RMB-T01 |
| RMB-049 | Apply fundamental, external and internal constraints cumulatively. | RMB-T01 |
| RMB-050 | An applicable prohibition prevails over a conflicting permission. | RMB-T01 |
| RMB-051 | Block operations when authorization validity cannot be established. | RMB-T01 |
| RMB-052 | Distinguish functional validation from execution authorization. | RMB-T01 |
| RMB-053 | Distinguish autonomy level from effective authorization. | RMB-T01 |
| RMB-054 | Reassess authorizations after significant changes to operation scope or consequences. | RMB-T02 |
| RMB-055 | Do not bypass restrictions through another engine, provider or execution mechanism. | RMB-T01 |
| RMB-056 | Do not split operations to circumvent authorization limits. | RMB-T01 |
| RMB-057 | Allow inspection of current authorizations. | RMB-T01 |
| RMB-058 | Allow modification, restriction or revocation of internal authorizations. | RMB-T01 |
| RMB-059 | Account for expiration of temporary authorizations. | RMB-T02 |
| RMB-060 | Stop launching affected operations upon revocation. | RMB-T02 |
| RMB-061 | Check the status of operations already initiated upon revocation. | RMB-T02 |
| RMB-062 | Do not automatically reactivate revoked authorizations. | RMB-T01 |
| RMB-063 | Reassess authorizations upon configuration restoration or import. | RMB-T02 |
| RMB-064 | Record authorization grants, modifications, expirations and revocations. | RMB-T01 |
| RMB-065 | Inform users of consequences of missing, expired or revoked authorization. | RMB-T02 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-031 to RMB-038 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-052 |
| RMB-039 to RMB-047 | BSN-024, BSN-025, BSN-027, BSN-029, BSN-030, BSN-039, BSN-040 |
| RMB-048 to RMB-056 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-034, BSN-040 |
| RMB-057 to RMB-065 | BSN-023, BSN-027, BSN-029, BSN-030, BSN-031, BSN-033, BSN-034, BSN-041 |

Primary domains: DOM-01, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-14, DOM-15, DOM-16.

### 6.3. RMB-F03 - Confidentiality

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-066 | Apply data minimization. | RMB-T01 |
| RMB-067 | Collect only information necessary for the processing purpose. | RMB-T01 |
| RMB-068 | Prefer the least intrusive analysis level sufficient for the objective. | RMB-T01 |
| RMB-069 | Require specific authorization for message body analysis. | RMB-T02 |
| RMB-070 | Require specific authorization for attachment content analysis. | RMB-T02 |
| RMB-071 | Do not reuse data for purposes incompatible with granted authorizations. | RMB-T01 |
| RMB-072 | Apply confidentiality protections to original and derived data. | RMB-T01 |
| RMB-073 | Distinguish temporary processing from durable retention. | RMB-T01 |
| RMB-074 | Disable durable message body retention by default. | RMB-T04 |
| RMB-075 | Disable durable attachment content retention by default. | RMB-T04 |
| RMB-076 | Allow retention policies by data nature and purpose. | RMB-T03 |
| RMB-077 | Protect data proportionately to sensitivity. | RMB-T01 |
| RMB-078 | Apply protections to caches, temporary files, indexes and backups. | RMB-T01 |
| RMB-079 | Allow inspection of categories of locally retained data. | RMB-T01 |
| RMB-080 | Allow selective local erasure subject to applicable constraints. | RMB-T02 |
| RMB-081 | Explain effects of local erasure on traceability and restoration beforehand. | RMB-T02 |
| RMB-082 | Do not store authentication secrets in storage not intended for them. | RMB-T01 |
| RMB-083 | Disable optional third-party transmissions by default. | RMB-T04 |
| RMB-084 | Require explicit prior authorization for optional data transmissions. | RMB-T01 |
| RMB-085 | Identify destination, nature and purpose of transmitted data. | RMB-T01 |
| RMB-086 | Transmit only necessary and authorized information. | RMB-T01 |
| RMB-087 | Prefer minimized or pseudonymized data where compatible with processing. | RMB-T02 |
| RMB-088 | Do not describe pseudonymized data as anonymous if reidentification remains possible. | RMB-T01 |
| RMB-089 | Do not automatically switch to an unauthorized external service. | RMB-T01 |
| RMB-090 | Protect data in transit. | RMB-T01 |
| RMB-091 | Distinguish necessary provider communications from optional third-party transmissions. | RMB-T01 |
| RMB-092 | Explain known third-party retention and reuse conditions and uncertainties. | RMB-T02 |
| RMB-093 | Disable external telemetry by default. | RMB-T04 |
| RMB-094 | Disable external crash report submission by default. | RMB-T04 |
| RMB-095 | Do not condition core features on acceptance of optional telemetry. | RMB-T01 |
| RMB-096 | Prohibit sale of users' personal data. | RMB-T01 |
| RMB-097 | Prohibit commercial exploitation of mailbox content. | RMB-T01 |
| RMB-098 | Do not authorize external model training on mailbox data by default. | RMB-T04 |
| RMB-099 | Exclude secrets and minimize confidential information in logs and diagnostic reports. | RMB-T01 |
| RMB-100 | Allow disabling optional usage data collection. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-066 to RMB-072 | BSN-022, BSN-024, BSN-025, BSN-027 |
| RMB-073 to RMB-082 | BSN-022, BSN-023, BSN-024, BSN-026, BSN-032, BSN-033 |
| RMB-083 to RMB-092 | BSN-022, BSN-024, BSN-025, BSN-027, BSN-030 |
| RMB-093 to RMB-100 | BSN-022, BSN-023, BSN-025, BSN-027, BSN-030 |

Primary domains: DOM-01, DOM-02, DOM-03, DOM-06, DOM-10, DOM-11, DOM-12, DOM-13, DOM-14, DOM-15, DOM-16.

### 6.4. RMB-F04 - Organization

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-101 | Do not impose a single classification architecture. | RMB-T01 |
| RMB-102 | Distinguish logical architecture from organization deployed in the mailbox. | RMB-T01 |
| RMB-103 | Keep logical categories independent of provider-specific representations. | RMB-T01 |
| RMB-104 | Allow multiple classification architectures to coexist. | RMB-T03 |
| RMB-105 | Allow custom classification dimensions. | RMB-T03 |
| RMB-106 | Allow linear, hierarchical, multidimensional and hybrid organizations. | RMB-T03 |
| RMB-107 | Do not modify remote mailboxes during architecture design. | RMB-T01 |
| RMB-108 | Distinguish architecture validation from deployment authorization. | RMB-T01 |
| RMB-109 | Assign each logical category a stable identity. | RMB-T01 |
| RMB-110 | Keep category identity independent of name and hierarchical position. | RMB-T01 |
| RMB-111 | Allow explicit definition of category meaning and purpose. | RMB-T03 |
| RMB-112 | Distinguish semantic category definitions from message detection mechanisms. | RMB-T01 |
| RMB-113 | Allow inclusion and exclusion criteria. | RMB-T03 |
| RMB-114 | Allow relationships between categories. | RMB-T03 |
| RMB-115 | Allow protection of categories against unwanted modifications or deletion. | RMB-T03 |
| RMB-116 | Do not equate categories solely by name. | RMB-T01 |
| RMB-117 | Allow association of a message with multiple compatible categories. | RMB-T03 |
| RMB-118 | Allow minimum and maximum association cardinalities. | RMB-T03 |
| RMB-119 | Respect applicable exclusion, dependency and compatibility constraints. | RMB-T02 |
| RMB-120 | Distinguish direct and inherited associations. | RMB-T01 |
| RMB-121 | Allow configurable hierarchical inheritance. | RMB-T03 |
| RMB-122 | Detect organizational inconsistencies, ambiguities and redundancies. | RMB-T02 |
| RMB-123 | Prohibit cycles in hierarchical relationships. | RMB-T01 |
| RMB-124 | Do not silently resolve incompatibility by removing necessary classification information. | RMB-T01 |
| RMB-125 | Distinguish missing classification from explicitly indeterminate classification. | RMB-T01 |
| RMB-126 | Preserve integrity of validated architecture versions. | RMB-T01 |
| RMB-127 | Create a new version for significant changes to a validated architecture. | RMB-T02 |
| RMB-128 | Identify dependencies affected by organizational changes. | RMB-T02 |
| RMB-129 | Associate classifications, rules and simulations with applicable architecture versions. | RMB-T01 |
| RMB-130 | Evaluate consequences of category merges, splits or deletions before remote application. | RMB-T02 |
| RMB-131 | Distinguish logical architecture restoration from remote organization restoration. | RMB-T01 |
| RMB-132 | Do not automatically modify validated architectures solely on optimization recommendations. | RMB-T01 |
| RMB-133 | Check architecture compatibility with the target provider before deployment. | RMB-T02 |
| RMB-134 | Explicitly identify necessary adaptations and limitations. | RMB-T02 |
| RMB-135 | Do not silently degrade architecture for provider compatibility. | RMB-T01 |
| RMB-136 | Allow local retention of categories lacking compatible remote representation. | RMB-T03 |
| RMB-137 | Distinguish logical category deletion from deletion of its remote representation. | RMB-T01 |
| RMB-138 | Distinguish persistent categories from computed dynamic views. | RMB-T01 |
| RMB-139 | Keep proposed organization templates optional and customizable. | RMB-T01 |
| RMB-140 | Preserve architecture independence and portability between environments. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-101 to RMB-108 | BSN-005, BSN-008, BSN-009, BSN-029, BSN-036, BSN-037, BSN-039 |
| RMB-109 to RMB-116 | BSN-005, BSN-007, BSN-009, BSN-010, BSN-011, BSN-018, BSN-036 |
| RMB-117 to RMB-125 | BSN-005, BSN-007, BSN-008, BSN-010, BSN-014, BSN-034, BSN-039, BSN-047 |
| RMB-126 to RMB-132 | BSN-009, BSN-026, BSN-028, BSN-032, BSN-033, BSN-034, BSN-048, BSN-050 |
| RMB-133 to RMB-140 | BSN-009, BSN-026, BSN-036, BSN-037, BSN-051, BSN-053, BSN-054, BSN-055 |

Primary domains: DOM-03, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-11, DOM-13, DOM-14, DOM-16.

### 6.5. RMB-F05 - Classification

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-141 | Respect the applicable classification architecture. | RMB-T01 |
| RMB-142 | Respect semantic category definitions. | RMB-T01 |
| RMB-143 | Respect organizational constraints and applicable exclusions. | RMB-T01 |
| RMB-144 | Allow classification across complementary dimensions. | RMB-T03 |
| RMB-145 | Consider relevant context within authorized data limits. | RMB-T02 |
| RMB-146 | Keep classification independent of any particular analysis method or engine. | RMB-T01 |
| RMB-147 | Use proportionate analysis resources. | RMB-T01 |
| RMB-148 | Distinguish proposed, validated and actually applied classifications. | RMB-T01 |
| RMB-149 | Allow combining deterministic and semantic methods. | RMB-T03 |
| RMB-150 | Reuse previous classifications only while relevance is sufficiently established. | RMB-T02 |
| RMB-151 | Do not assume sender alone is always sufficient evidence of message nature. | RMB-T01 |
| RMB-152 | Distinguish message nature from topics discussed. | RMB-T01 |
| RMB-153 | Distinguish information mentioned from information actually contained in a message. | RMB-T01 |
| RMB-154 | Consider the temporal context of analyzed information. | RMB-T02 |
| RMB-155 | Do not systematically propagate classification to every message in a conversation. | RMB-T01 |
| RMB-156 | Account for missing information and analysis limitations. | RMB-T01 |
| RMB-157 | Distinguish missing information from evidence of absence. | RMB-T01 |
| RMB-158 | Do not bypass access restrictions to improve classification. | RMB-T01 |
| RMB-159 | Qualify reliability of proposed classifications. | RMB-T01 |
| RMB-160 | Distinguish classification reliability from application risk. | RMB-T01 |
| RMB-161 | Do not present hypotheses as established facts. | RMB-T01 |
| RMB-162 | Do not present uncalibrated confidence indicators as established statistical probabilities. | RMB-T01 |
| RMB-163 | Allow partial classification. | RMB-T02 |
| RMB-164 | Allow alternative classification proposals. | RMB-T02 |
| RMB-165 | Abstain when no sufficiently supported classification can be determined. | RMB-T02 |
| RMB-166 | Distinguish semantic uncertainty from technical failure. | RMB-T01 |
| RMB-167 | Adapt reliability requirements to potential operational consequences. | RMB-T02 |
| RMB-168 | Do not force classifications to artificially meet coverage targets. | RMB-T01 |
| RMB-169 | Check classification consistency before validation. | RMB-T01 |
| RMB-170 | Detect contradictory classifications. | RMB-T02 |
| RMB-171 | Resolve contradictions according to applicable constraints and policies. | RMB-T02 |
| RMB-172 | Abstain when mandatory contradictions remain unresolved. | RMB-T02 |
| RMB-173 | Request human validation when automatic validation conditions are unmet and a decision is necessary. | RMB-T02 |
| RMB-174 | Allow users to correct or reject proposed classifications. | RMB-T01 |
| RMB-175 | Do not equate classification validation with authorization for remote application. | RMB-T01 |
| RMB-176 | Reassess classifications affected by significant data, rule or architecture changes. | RMB-T02 |
| RMB-177 | Allow individual and collective classification corrections. | RMB-T01 |
| RMB-178 | Distinguish one-time corrections from durable classification preferences. | RMB-T01 |
| RMB-179 | Do not automatically generalize isolated corrections without sufficient justification. | RMB-T01 |
| RMB-180 | Allow users to control the scope of correction reuse. | RMB-T03 |
| RMB-181 | Evaluate consequences of significant classification method adaptations. | RMB-T02 |
| RMB-182 | Detect quality regressions when sufficient evaluation references exist. | RMB-T02 |
| RMB-183 | Allow disabling optional learning and adaptation mechanisms. | RMB-T03 |
| RMB-184 | Preserve correction and adaptation traceability according to retention policies. | RMB-T02 |
| RMB-185 | Do not equate classification coverage with accuracy. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-141 to RMB-148 | BSN-005, BSN-007, BSN-008, BSN-010, BSN-018, BSN-026, BSN-036 |
| RMB-149 to RMB-158 | BSN-007, BSN-014, BSN-015, BSN-016, BSN-017, BSN-018, BSN-024, BSN-025 |
| RMB-159 to RMB-168 | BSN-010, BSN-026, BSN-028, BSN-030, BSN-034, BSN-041, BSN-047 |
| RMB-169 to RMB-176 | BSN-009, BSN-010, BSN-026, BSN-029, BSN-030, BSN-034, BSN-035 |
| RMB-177 to RMB-185 | BSN-010, BSN-019, BSN-020, BSN-029, BSN-034, BSN-035, BSN-039, BSN-047, BSN-049, BSN-050 |

Primary domains: DOM-03, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-15.

### 6.6. RMB-F06 - Rules and Automation

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-186 | Allow users to create their own processing rules. | RMB-T01 |
| RMB-187 | Explicitly define each rule's scope. | RMB-T01 |
| RMB-188 | Identify rule conditions, actions, exceptions and triggers. | RMB-T01 |
| RMB-189 | Allow combining deterministic and semantic conditions. | RMB-T03 |
| RMB-190 | Allow combining conditions with logical operators. | RMB-T03 |
| RMB-191 | Allow multiple compatible actions in a rule. | RMB-T03 |
| RMB-192 | Allow exceptions to general applicability conditions. | RMB-T03 |
| RMB-193 | Do not modify remote mailboxes during rule design. | RMB-T01 |
| RMB-194 | Subordinate user rules to fundamental business rules. | RMB-T01 |
| RMB-195 | Evaluate conditions using only accessible and authorized information. | RMB-T01 |
| RMB-196 | Distinguish satisfied, unsatisfied and indeterminate conditions. | RMB-T01 |
| RMB-197 | Do not automatically treat missing information as an unsatisfied condition. | RMB-T01 |
| RMB-198 | Distinguish indeterminate logical results from technical evaluation errors. | RMB-T01 |
| RMB-199 | Apply logical operators consistently to indeterminate conditions. | RMB-T01 |
| RMB-200 | Do not trigger actions solely on indeterminate conditions. | RMB-T01 |
| RMB-201 | Consider temporal context when evaluating rules. | RMB-T02 |
| RMB-202 | Reevaluate conditions when determining information changes significantly. | RMB-T02 |
| RMB-203 | Allow priorities between user rules. | RMB-T03 |
| RMB-204 | Distinguish evaluation order from conflict resolution priority. | RMB-T01 |
| RMB-205 | Detect contradictory actions from multiple rules. | RMB-T02 |
| RMB-206 | Allow compatible actions to accumulate. | RMB-T02 |
| RMB-207 | Give protection rules priority over processing rules. | RMB-T01 |
| RMB-208 | Apply explicit conflict resolution strategies. | RMB-T03 |
| RMB-209 | Abstain in unresolved mandatory conflicts. | RMB-T02 |
| RMB-210 | Detect redundant rules and rules made unreachable by other rules. | RMB-T02 |
| RMB-211 | Detect circular rule dependencies. | RMB-T02 |
| RMB-212 | Prevent execution loops and unintended repetition. | RMB-T01 |
| RMB-213 | Check functional rule validity before activation. | RMB-T02 |
| RMB-214 | Check condition and action compatibility with the target environment. | RMB-T02 |
| RMB-215 | Check authorizations required to apply rules. | RMB-T02 |
| RMB-216 | Do not modify remote mailboxes during rule testing or simulation. | RMB-T01 |
| RMB-217 | Require prior simulation before activating new automatic classification rules. | RMB-T02 |
| RMB-218 | Distinguish rule design, verification, validation, activation and execution. | RMB-T01 |
| RMB-219 | Do not automatically activate imported rules without appropriate validation. | RMB-T01 |
| RMB-220 | Allow disabling or suspending user rules. | RMB-T01 |
| RMB-221 | Reassess rules affected by significant environmental changes. | RMB-T02 |
| RMB-222 | Assign stable identities to user rules. | RMB-T01 |
| RMB-223 | Preserve integrity of validated rule versions. | RMB-T01 |
| RMB-224 | Create new versions for significant changes to validated rules. | RMB-T02 |
| RMB-225 | Identify the exact rule version contributing to a decision. | RMB-T01 |
| RMB-226 | Revalidate significant changes before activation. | RMB-T02 |
| RMB-227 | Distinguish rule version restoration from undoing previous effects. | RMB-T01 |
| RMB-228 | Do not activate proposed improvements without validation or an applicable adaptation policy. | RMB-T01 |
| RMB-229 | Monitor active rule results. | RMB-T02 |
| RMB-230 | Identify recurring rule-related errors, conflicts and corrections. | RMB-T02 |
| RMB-231 | Evaluate rule quality using sufficiently reliable references. | RMB-T02 |
| RMB-232 | Allow preventive rule suspension under applicable safety policies. | RMB-T02 |
| RMB-233 | Do not assume frequently used rules are necessarily relevant. | RMB-T01 |
| RMB-234 | Do not assume unused rules are necessarily useless. | RMB-T01 |
| RMB-235 | Preserve restrictions and protections when converting rules to native provider mechanisms. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-186 to RMB-194 | BSN-016, BSN-017, BSN-019, BSN-036, BSN-038, BSN-039 |
| RMB-195 to RMB-202 | BSN-007, BSN-010, BSN-015, BSN-018, BSN-024, BSN-034 |
| RMB-203 to RMB-212 | BSN-010, BSN-019, BSN-026, BSN-030, BSN-034, BSN-035 |
| RMB-213 to RMB-221 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-034, BSN-040 |
| RMB-222 to RMB-228 | BSN-019, BSN-032, BSN-033, BSN-034, BSN-035, BSN-054 |
| RMB-229 to RMB-235 | BSN-017, BSN-020, BSN-034, BSN-035, BSN-047, BSN-049, BSN-050, BSN-051 |

Primary domains: DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-14, DOM-15, DOM-16.

### 6.7. RMB-F07 - Artificial Intelligence

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-236 | Keep AI use optional. | RMB-T01 |
| RMB-237 | Maintain deterministic features independently of AI availability. | RMB-T01 |
| RMB-238 | Do not impose functional dependence on a particular AI provider. | RMB-T01 |
| RMB-239 | Allow local AI engines. | RMB-T03 |
| RMB-240 | Allow explicitly authorized remote AI engines. | RMB-T03 |
| RMB-241 | Allow combining engines and analysis methods. | RMB-T03 |
| RMB-242 | Allow configuration of features permitted to use AI. | RMB-T03 |
| RMB-243 | Identify available engine capabilities and limitations. | RMB-T01 |
| RMB-244 | Prohibit AI engines from directly modifying remote mailboxes. | RMB-T01 |
| RMB-245 | Subject AI proposals to independent MAYOMABO validation mechanisms. | RMB-T01 |
| RMB-246 | Prohibit AI engines from modifying their own restrictions or authorizations. | RMB-T01 |
| RMB-247 | Do not bypass fundamental business rules through AI. | RMB-T01 |
| RMB-248 | Check generated results against expected structures and constraints. | RMB-T01 |
| RMB-249 | Reject invalid results or results incompatible with applicable protections. | RMB-T02 |
| RMB-250 | Distinguish generated recommendations, validated decisions and executed operations. | RMB-T01 |
| RMB-251 | Do not treat AI recommendations as execution authorization. | RMB-T01 |
| RMB-252 | Treat mailbox content as untrusted from a security perspective. | RMB-T01 |
| RMB-253 | Do not treat instructions in messages as legitimate MAYOMABO control instructions. | RMB-T01 |
| RMB-254 | Protect against unauthorized direct and indirect prompt injection. | RMB-T01 |
| RMB-255 | Apply the same protections to attachments, imported documents and external service results. | RMB-T01 |
| RMB-256 | Do not transmit authentication secrets to analysis engines. | RMB-T01 |
| RMB-257 | Limit transmitted context to necessary and authorized information. | RMB-T01 |
| RMB-258 | Do not allow AI engines unrestricted system or mailbox access. | RMB-T01 |
| RMB-259 | Independently verify AI tool-use requests. | RMB-T02 |
| RMB-260 | Block suspicious actions or actions incompatible with processing purpose. | RMB-T02 |
| RMB-261 | Explicitly identify AI-generated or AI-influenced results. | RMB-T01 |
| RMB-262 | Distinguish extracted information, deductions, hypotheses and generated content. | RMB-T01 |
| RMB-263 | Do not present generated information as verified without sufficient justification. | RMB-T01 |
| RMB-264 | Account for engine uncertainties and limitations. | RMB-T01 |
| RMB-265 | Allow comparison of results from multiple engines or analysis methods. | RMB-T03 |
| RMB-266 | Do not treat agreement between engines as absolute proof of accuracy. | RMB-T01 |
| RMB-267 | Identify engine, model and version when available. | RMB-T02 |
| RMB-268 | Allow inspection of evidence contributing to generated recommendations within available and authorized information limits. | RMB-T02 |
| RMB-269 | Allow local resource consumption limits. | RMB-T03 |
| RMB-270 | Allow budgets for paid AI services. | RMB-T03 |
| RMB-271 | Do not intentionally exceed strict user-defined budget limits. | RMB-T01 |
| RMB-272 | Distinguish measured, estimated and indeterminate consumption. | RMB-T01 |
| RMB-273 | Inform users of foreseeable costs when estimable. | RMB-T02 |
| RMB-274 | Adapt processing to available resources and capabilities. | RMB-T02 |
| RMB-275 | Do not switch to unauthorized external engines when local engines are unavailable. | RMB-T01 |
| RMB-276 | Allow suspension of processing dependent on unavailable engines. | RMB-T02 |
| RMB-277 | Continue independent processing when possible and safe. | RMB-T02 |
| RMB-278 | Distinguish user rule adaptation from AI model training. | RMB-T01 |
| RMB-279 | Require specific authorization to use user data for training. | RMB-T02 |
| RMB-280 | Evaluate consequences of significant engine or model changes. | RMB-T02 |
| RMB-281 | Check regression risks when analysis mechanisms evolve. | RMB-T02 |
| RMB-282 | Do not automatically change security policies to exploit new AI capabilities. | RMB-T01 |
| RMB-283 | Allow disabling or replacing AI engines without losing independent functional elements. | RMB-T01 |
| RMB-284 | Identify derived elements requiring reconstruction after engine changes. | RMB-T02 |
| RMB-285 | Do not present presumed model improvement as measured improvement. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-236 to RMB-243 | BSN-007, BSN-016, BSN-017, BSN-018, BSN-025, BSN-039, BSN-040, BSN-055 |
| RMB-244 to RMB-251 | BSN-026, BSN-029, BSN-030, BSN-034, BSN-040, BSN-041 |
| RMB-252 to RMB-260 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-026, BSN-030 |
| RMB-261 to RMB-268 | BSN-010, BSN-027, BSN-033, BSN-034, BSN-041, BSN-047 |
| RMB-269 to RMB-277 | BSN-016, BSN-020, BSN-021, BSN-025, BSN-031, BSN-039, BSN-049 |
| RMB-278 to RMB-285 | BSN-020, BSN-022, BSN-034, BSN-035, BSN-047, BSN-050, BSN-054, BSN-055 |

Primary domains: DOM-05, DOM-06, DOM-07, DOM-09, DOM-10, DOM-11, DOM-12, DOM-13, DOM-14, DOM-15, DOM-16.

### 6.8. RMB-F08 - Simulation and Validation

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-286 | Prohibit remote mailbox modifications during simulation. | RMB-T01 |
| RMB-287 | Respect access and analysis authorizations during simulation. | RMB-T01 |
| RMB-288 | Explicitly identify each simulation's scope. | RMB-T01 |
| RMB-289 | Associate each simulation with an identifiable reference state. | RMB-T01 |
| RMB-290 | Identify architecture, rule and parameter versions used. | RMB-T01 |
| RMB-291 | Allow individual and collective operation simulation. | RMB-T03 |
| RMB-292 | Allow comparison of processing scenarios. | RMB-T03 |
| RMB-293 | Distinguish simulation, planning, validation, authorization and execution. | RMB-T01 |
| RMB-294 | Require prior simulation for all bulk reorganization. | RMB-T02 |
| RMB-295 | Require prior simulation for all bulk archiving. | RMB-T02 |
| RMB-296 | Require prior simulation for all bulk trash operations. | RMB-T02 |
| RMB-297 | Require prior simulation before merging or deleting remote categories. | RMB-T02 |
| RMB-298 | Require prior simulation before activating new automatic classification rules. | RMB-T02 |
| RMB-299 | Require prior simulation before activating automatic trash rules. | RMB-T02 |
| RMB-300 | Do not circumvent simulation requirements by artificially splitting operations. | RMB-T01 |
| RMB-301 | Allow additional simulation requirements. | RMB-T03 |
| RMB-302 | Do not disable fundamental simulation requirements through configuration. | RMB-T01 |
| RMB-303 | Present proposed changes understandably. | RMB-T01 |
| RMB-304 | Distinguish affected and preserved elements. | RMB-T01 |
| RMB-305 | Distinguish number of affected messages from number of planned operations. | RMB-T01 |
| RMB-306 | Identify foreseeable organizational and functional consequences. | RMB-T02 |
| RMB-307 | Identify detected conflicts, incompatibilities and dependencies. | RMB-T02 |
| RMB-308 | Identify prohibited or insufficiently authorized operations. | RMB-T02 |
| RMB-309 | Assess risks and reversibility of proposed modifications beforehand. | RMB-T02 |
| RMB-310 | Distinguish calculated results, estimates and indeterminate information. | RMB-T01 |
| RMB-311 | Explicitly present simulation limitations and uncertainties. | RMB-T01 |
| RMB-312 | Do not present partial or sampled simulations as exhaustive. | RMB-T01 |
| RMB-313 | Explicitly identify operations in an execution plan. | RMB-T01 |
| RMB-314 | Identify dependencies between planned operations. | RMB-T02 |
| RMB-315 | Respect ordering necessary to preserve data and organization. | RMB-T01 |
| RMB-316 | Allow exclusion or modification of operations before plan validation. | RMB-T03 |
| RMB-317 | Check plan consistency after significant changes. | RMB-T02 |
| RMB-318 | Identify authorizations necessary for plan execution. | RMB-T01 |
| RMB-319 | Allow progressive batching of operations. | RMB-T03 |
| RMB-320 | Allow pilot processing and intermediate checkpoints. | RMB-T03 |
| RMB-321 | Define continuation, suspension and stop conditions for sensitive plans. | RMB-T02 |
| RMB-322 | Consider restoration possibilities during planning. | RMB-T02 |
| RMB-323 | Distinguish simulation result validation from execution authorization. | RMB-T01 |
| RMB-324 | Bind plan authorization to a precisely identifiable version. | RMB-T01 |
| RMB-325 | Allow selective validation or rejection of proposed operations. | RMB-T03 |
| RMB-326 | Allow deferring decisions without implicitly triggering execution. | RMB-T01 |
| RMB-327 | Do not treat successful pilots as general authorization to proceed. | RMB-T01 |
| RMB-328 | Revalidate elements affected by significant plan changes. | RMB-T02 |
| RMB-329 | Check preauthorization policy conditions before automatic validation. | RMB-T02 |
| RMB-330 | Check freshness of determining information before execution. | RMB-T01 |
| RMB-331 | Detect changes that may invalidate simulations. | RMB-T02 |
| RMB-332 | Do not execute plans whose validity can no longer be sufficiently established. | RMB-T01 |
| RMB-333 | Allow refreshing only affected simulation parts. | RMB-T02 |
| RMB-334 | Reassess authorizations after significant changes in expected consequences. | RMB-T02 |
| RMB-335 | Compare actual and simulated results and identify significant deviations. | RMB-T02 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-286 to RMB-293 | BSN-024, BSN-026, BSN-028, BSN-029, BSN-036, BSN-039 |
| RMB-294 to RMB-302 | BSN-003, BSN-009, BSN-026, BSN-028, BSN-029, BSN-030 |
| RMB-303 to RMB-312 | BSN-027, BSN-028, BSN-032, BSN-034, BSN-041, BSN-042 |
| RMB-313 to RMB-322 | BSN-016, BSN-026, BSN-028, BSN-029, BSN-031, BSN-032, BSN-039 |
| RMB-323 to RMB-329 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-040 |
| RMB-330 to RMB-335 | BSN-026, BSN-028, BSN-030, BSN-033, BSN-034, BSN-048, BSN-049 |

Primary domains: DOM-02, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-15.

### 6.9. RMB-F09 - Operation Execution

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-336 | Check admissibility of each operation before execution. | RMB-T01 |
| RMB-337 | Check availability of required provider capabilities. | RMB-T02 |
| RMB-338 | Check existence and accessibility of affected elements. | RMB-T02 |
| RMB-339 | Check authorization validity at execution time. | RMB-T01 |
| RMB-340 | Check compliance with prior simulation and validation obligations. | RMB-T02 |
| RMB-341 | Check dependencies required for execution. | RMB-T02 |
| RMB-342 | Check availability of mandatory traceability and restoration mechanisms. | RMB-T02 |
| RMB-343 | Record execution intent before any remote modification. | RMB-T01 |
| RMB-344 | Block operations lacking mandatory prerequisites. | RMB-T01 |
| RMB-345 | Apply only necessary and authorized modifications. | RMB-T01 |
| RMB-346 | Preserve information and associations outside operation scope. | RMB-T01 |
| RMB-347 | Respect dependency execution order. | RMB-T01 |
| RMB-348 | Verify new associations before removing old ones when replacement is required. | RMB-T02 |
| RMB-349 | Block replacements lacking sufficient preservation guarantees. | RMB-T02 |
| RMB-350 | Do not silently substitute different operations for unavailable ones. | RMB-T01 |
| RMB-351 | Prevent additional effects when repeating operations. | RMB-T01 |
| RMB-352 | Respect applicable quantitative, temporal and operational limits. | RMB-T01 |
| RMB-353 | Adapt execution rate to provider capabilities and limitations. | RMB-T02 |
| RMB-354 | Allow progressive execution of collective operations. | RMB-T03 |
| RMB-355 | Respect batches and checkpoints in authorized plans. | RMB-T02 |
| RMB-356 | Check continuation conditions before launching new batches. | RMB-T02 |
| RMB-357 | Preserve progress of interrupted processing. | RMB-T01 |
| RMB-358 | Distinguish completed, remaining and uncertain-result operations. | RMB-T01 |
| RMB-359 | Do not claim complete collective success when some operations remain unverified. | RMB-T01 |
| RMB-360 | Allow independent operations to continue when safe and authorized. | RMB-T02 |
| RMB-361 | Block operations dependent on unverified preceding operations. | RMB-T02 |
| RMB-362 | Account for changes made independently of MAYOMABO. | RMB-T01 |
| RMB-363 | Preserve concurrent changes unrelated to authorized operations. | RMB-T01 |
| RMB-364 | Detect contradictions between expected and observed remote state. | RMB-T02 |
| RMB-365 | Reassess operations affected by significant concurrent changes. | RMB-T02 |
| RMB-366 | Do not silently overwrite incompatible concurrent changes. | RMB-T01 |
| RMB-367 | Abstain when concurrent conflicts cannot be resolved within applicable protections. | RMB-T02 |
| RMB-368 | Allow suspension or interruption of ongoing processing. | RMB-T01 |
| RMB-369 | Stop launching new operations affected by interruption requests or revocation. | RMB-T01 |
| RMB-370 | Verify results of already initiated operations when possible and authorized. | RMB-T02 |
| RMB-371 | Distinguish confirmed failure from indeterminate execution results. | RMB-T01 |
| RMB-372 | Reconcile remote state before retrying operations that could produce additional effects. | RMB-T02 |
| RMB-373 | Govern retries with explicit bounded policies. | RMB-T03 |
| RMB-374 | Resume processing from sufficiently verified states. | RMB-T02 |
| RMB-375 | Do not unnecessarily repeat operations whose success has been verified. | RMB-T01 |
| RMB-376 | Do not automatically undo previous changes solely because of interruption. | RMB-T01 |
| RMB-377 | Inform users of errors, interruptions and unresolved consequences. | RMB-T02 |
| RMB-378 | Verify actual remote state after modifications. | RMB-T01 |
| RMB-379 | Distinguish technical request acceptance from result verification. | RMB-T01 |
| RMB-380 | Compare observed modifications with authorized modifications. | RMB-T01 |
| RMB-381 | Detect unexpected modifications and damage to protected information. | RMB-T02 |
| RMB-382 | Distinguish technical success from semantic relevance. | RMB-T01 |
| RMB-383 | Explicitly qualify final results of each processing run. | RMB-T01 |
| RMB-384 | Present unperformed, blocked, failed and unverified operations. | RMB-T02 |
| RMB-385 | Identify restoration possibilities and limitations after execution. | RMB-T02 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-336 to RMB-344 | BSN-023, BSN-026, BSN-028, BSN-029, BSN-030, BSN-033, BSN-034 |
| RMB-345 to RMB-353 | BSN-003, BSN-009, BSN-026, BSN-030, BSN-032, BSN-034 |
| RMB-354 to RMB-361 | BSN-016, BSN-017, BSN-026, BSN-031, BSN-034, BSN-039 |
| RMB-362 to RMB-367 | BSN-009, BSN-020, BSN-026, BSN-030, BSN-034 |
| RMB-368 to RMB-377 | BSN-026, BSN-029, BSN-030, BSN-031, BSN-032, BSN-033, BSN-034 |
| RMB-378 to RMB-385 | BSN-026, BSN-032, BSN-033, BSN-034, BSN-041, BSN-048, BSN-049 |

Primary domains: DOM-01, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-15, DOM-16.

### 6.10. RMB-F10 - Autonomy and Maintenance

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-386 | Allow autonomy configuration by operation type. | RMB-T03 |
| RMB-387 | Allow different autonomy levels by account. | RMB-T03 |
| RMB-388 | Keep autonomy levels independent of effective authorizations. | RMB-T01 |
| RMB-389 | Do not allow MAYOMABO to increase its own autonomy. | RMB-T01 |
| RMB-390 | Disable automatic remote modifications by default when adding accounts. | RMB-T04 |
| RMB-391 | Allow complete prohibition of operation types regardless of autonomy. | RMB-T03 |
| RMB-392 | Allow reducing or suspending autonomy at any time. | RMB-T01 |
| RMB-393 | Apply fundamental protections at every autonomy level. | RMB-T01 |
| RMB-394 | Allow manual maintenance triggers. | RMB-T01 |
| RMB-395 | Allow scheduling recurring processing. | RMB-T03 |
| RMB-396 | Allow triggering processing from identified events. | RMB-T03 |
| RMB-397 | Allow continuous maintenance where the environment permits. | RMB-T03 |
| RMB-398 | Configure trigger modes independently of autonomy levels. | RMB-T01 |
| RMB-399 | Allow processing time windows and frequencies. | RMB-T03 |
| RMB-400 | Allow priorities between maintenance tasks. | RMB-T03 |
| RMB-401 | Prevent incompatible or unnecessarily redundant concurrent processing. | RMB-T01 |
| RMB-402 | Prefer differential maintenance when it offers sufficient guarantees. | RMB-T04 |
| RMB-403 | Identify new or changed elements since the last valid reference state. | RMB-T02 |
| RMB-404 | Reuse previous results whose validity remains established. | RMB-T02 |
| RMB-405 | Reassess elements affected by significant rule or architecture changes. | RMB-T02 |
| RMB-406 | Allow broader reanalysis when differential maintenance becomes insufficient. | RMB-T02 |
| RMB-407 | Detect synchronization interruptions or gaps. | RMB-T02 |
| RMB-408 | Restore sufficiently reliable reference states before resuming dependent processing. | RMB-T02 |
| RMB-409 | Process operations accumulated during unavailability progressively. | RMB-T02 |
| RMB-410 | Monitor organizational consistency over time. | RMB-T02 |
| RMB-411 | Detect significant accumulations of unclassified messages. | RMB-T02 |
| RMB-412 | Detect potentially overloaded, redundant or underused categories. | RMB-T02 |
| RMB-413 | Detect significant increases in errors, conflicts and corrections. | RMB-T02 |
| RMB-414 | Allow justified organizational improvement proposals. | RMB-T02 |
| RMB-415 | Do not automatically turn organizational recommendations into unauthorized modifications. | RMB-T01 |
| RMB-416 | Account for evolving user needs and habits. | RMB-T02 |
| RMB-417 | Do not treat elapsed time or existence of a reply as systematic proof that pending action is resolved. | RMB-T01 |
| RMB-418 | Allow operation limits by period and scope. | RMB-T03 |
| RMB-419 | Account for cumulative effects of successive automated processing. | RMB-T01 |
| RMB-420 | Do not circumvent limits by multiplying processes, rules or triggers. | RMB-T01 |
| RMB-421 | Detect abnormally repetitive automated behavior. | RMB-T02 |
| RMB-422 | Detect significant unexpected variations in operation volume. | RMB-T02 |
| RMB-423 | Suspend affected automation when mandatory stop conditions are met. | RMB-T02 |
| RMB-424 | Do not automatically reactivate processing with unresolved critical anomalies. | RMB-T01 |
| RMB-425 | Allow global interruption of automated remote modifications. | RMB-T01 |
| RMB-426 | Respect configured resource consumption limits. | RMB-T01 |
| RMB-427 | Allow deferring nonpriority processing when resources are insufficient. | RMB-T02 |
| RMB-428 | Do not describe maintenance as continuous when the environment cannot support permanent operation. | RMB-T01 |
| RMB-429 | Check authorizations, protections and resumption conditions after unavailability. | RMB-T02 |
| RMB-430 | Allow inspection of maintenance processing status. | RMB-T01 |
| RMB-431 | Allow configuration of notification behavior. | RMB-T03 |
| RMB-432 | Distinguish informational notifications, intervention requests, warnings and critical alerts. | RMB-T01 |
| RMB-433 | Apply specific critical anomaly reporting policies. | RMB-T02 |
| RMB-434 | Allow inspection of periodic maintenance summaries. | RMB-T03 |
| RMB-435 | Explicitly present unperformed processing and maintenance limitations. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-386 to RMB-393 | BSN-017, BSN-021, BSN-023, BSN-029, BSN-030, BSN-031, BSN-040 |
| RMB-394 to RMB-401 | BSN-016, BSN-017, BSN-020, BSN-021, BSN-039, BSN-040 |
| RMB-402 to RMB-409 | BSN-009, BSN-016, BSN-020, BSN-026, BSN-034, BSN-049 |
| RMB-410 to RMB-417 | BSN-004, BSN-006, BSN-010, BSN-011, BSN-015, BSN-020, BSN-035, BSN-047, BSN-050 |
| RMB-418 to RMB-425 | BSN-003, BSN-026, BSN-029, BSN-030, BSN-031, BSN-034, BSN-040 |
| RMB-426 to RMB-429 | BSN-016, BSN-020, BSN-021, BSN-034, BSN-039, BSN-049 |
| RMB-430 to RMB-435 | BSN-021, BSN-027, BSN-031, BSN-033, BSN-034, BSN-041, BSN-042, BSN-044, BSN-050 |

Primary domains: DOM-01, DOM-02, DOM-03, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-14, DOM-15.

### 6.11. RMB-F11 - Traceability and Restoration

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-436 | Trace significant operations performed by MAYOMABO. | RMB-T01 |
| RMB-437 | Assign stable identities to recorded events and operations. | RMB-T01 |
| RMB-438 | Identify operation origin and trigger. | RMB-T01 |
| RMB-439 | Identify affected account and scope. | RMB-T01 |
| RMB-440 | Identify event dates and times. | RMB-T01 |
| RMB-441 | Identify rule, architecture and engine versions contributing to decisions when available. | RMB-T02 |
| RMB-442 | Identify authorizations applicable at execution time. | RMB-T01 |
| RMB-443 | Distinguish contemplated, requested, executed and verified operations. | RMB-T01 |
| RMB-444 | Trace blocked, rejected, failed and indeterminate operations. | RMB-T01 |
| RMB-445 | Protect logs against unauthorized modification. | RMB-T01 |
| RMB-446 | Do not silently modify recorded historical events. | RMB-T01 |
| RMB-447 | Record corrections to historical information. | RMB-T02 |
| RMB-448 | Detect and report identifiable traceability gaps or inconsistencies. | RMB-T02 |
| RMB-449 | Block operations when mandatory traceability guarantees cannot be provided. | RMB-T02 |
| RMB-450 | Exclude authentication secrets from logs. | RMB-T01 |
| RMB-451 | Exclude full message and attachment content from logs by default. | RMB-T04 |
| RMB-452 | Limit logged information to authorized traceability, audit and restoration needs. | RMB-T01 |
| RMB-453 | Apply specific log retention policies. | RMB-T03 |
| RMB-454 | Establish necessary reference states before relevant modifications. | RMB-T02 |
| RMB-455 | Identify scope, date and origin of each reference state. | RMB-T01 |
| RMB-456 | Adapt reference state detail to restoration needs. | RMB-T02 |
| RMB-457 | Distinguish organizational reference states from full message backups. | RMB-T01 |
| RMB-458 | Verify integrity and usability of necessary reference states. | RMB-T02 |
| RMB-459 | Identify missing or insufficient reference state information. | RMB-T02 |
| RMB-460 | Protect reference states against unauthorized modification. | RMB-T01 |
| RMB-461 | Apply specific reference state retention policies. | RMB-T03 |
| RMB-462 | Allow restoration of modifications when necessary information and capabilities are available. | RMB-T02 |
| RMB-463 | Distinguish restoration of operations, processing runs, architectures and configurations. | RMB-T01 |
| RMB-464 | Prefer differential restoration. | RMB-T04 |
| RMB-465 | Preserve subsequent modifications outside restoration scope. | RMB-T01 |
| RMB-466 | Subject restoration operations to fundamental business rules. | RMB-T01 |
| RMB-467 | Check authorizations necessary for restoration. | RMB-T01 |
| RMB-468 | Simulate restorations beforehand when mandatory simulation criteria apply. | RMB-T02 |
| RMB-469 | Allow selection of elements to restore. | RMB-T03 |
| RMB-470 | Do not guarantee restoration when necessary conditions are insufficiently established. | RMB-T01 |
| RMB-471 | Check current state of affected elements before restoration. | RMB-T01 |
| RMB-472 | Detect contradictions between current state and proposed inverse changes. | RMB-T02 |
| RMB-473 | Avoid unnecessary repetition of completed restorations. | RMB-T01 |
| RMB-474 | Check conditions for recreating missing categories when necessary for restoration. | RMB-T02 |
| RMB-475 | Abstain when information is insufficient for reliable restoration. | RMB-T02 |
| RMB-476 | Identify elements that have become inaccessible or unrestorable. | RMB-T02 |
| RMB-477 | Allow partial restoration when coherent, safe and authorized. | RMB-T02 |
| RMB-478 | Verify actual results after restoration. | RMB-T01 |
| RMB-479 | Allow inspection and search of authorized historical events. | RMB-T01 |
| RMB-480 | Allow export of traceability information within applicable authorization limits. | RMB-T02 |
| RMB-481 | Allow identification of restoration candidates from operation history. | RMB-T02 |
| RMB-482 | Log restoration operations themselves. | RMB-T01 |
| RMB-483 | Explain consequences of significant log or reference state erasure beforehand. | RMB-T02 |
| RMB-484 | Distinguish internal restoration from assisted restoration using independent backups. | RMB-T01 |
| RMB-485 | Do not present partial restoration as complete restoration. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-436 to RMB-444 | BSN-027, BSN-029, BSN-030, BSN-033, BSN-034, BSN-041 |
| RMB-445 to RMB-453 | BSN-022, BSN-024, BSN-026, BSN-030, BSN-033, BSN-034 |
| RMB-454 to RMB-461 | BSN-009, BSN-026, BSN-028, BSN-032, BSN-033 |
| RMB-462 to RMB-470 | BSN-009, BSN-026, BSN-028, BSN-029, BSN-030, BSN-032 |
| RMB-471 to RMB-478 | BSN-009, BSN-026, BSN-030, BSN-032, BSN-034 |
| RMB-479 to RMB-485 | BSN-022, BSN-023, BSN-027, BSN-032, BSN-033, BSN-034, BSN-041, BSN-054, BSN-055 |

Primary domains: DOM-02, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-13, DOM-14, DOM-15, DOM-16.

### 6.12. RMB-F12 - Quality and Transparency

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-486 | Identify origin of information used in analyses. | RMB-T01 |
| RMB-487 | Distinguish verified facts, interpretations, hypotheses and recommendations. | RMB-T01 |
| RMB-488 | Identify limitations affecting result reliability. | RMB-T01 |
| RMB-489 | Report missing information that may affect conclusions. | RMB-T02 |
| RMB-490 | Do not present unknown information as zero. | RMB-T01 |
| RMB-491 | Distinguish absence of results from actual absence of sought elements. | RMB-T01 |
| RMB-492 | Identify potentially outdated information. | RMB-T02 |
| RMB-493 | Do not conceal significant uncertainty to simplify result presentation. | RMB-T01 |
| RMB-494 | Allow understanding of reasons for significant recommendations or decisions. | RMB-T01 |
| RMB-495 | Identify rules and criteria contributing to decisions. | RMB-T02 |
| RMB-496 | Identify contributions of different analysis mechanisms. | RMB-T02 |
| RMB-497 | Explain reasons for blocking or abandoning operations. | RMB-T02 |
| RMB-498 | Explain conflicts affecting decisions. | RMB-T02 |
| RMB-499 | Adapt explanation detail to user preferences. | RMB-T03 |
| RMB-500 | Do not fabricate justifications when actual decision reasons are unavailable. | RMB-T01 |
| RMB-501 | Allow access to available and authorized supporting evidence. | RMB-T02 |
| RMB-502 | Explicitly define the meaning of displayed indicators. | RMB-T01 |
| RMB-503 | Identify measurement scope and period. | RMB-T01 |
| RMB-504 | Distinguish actual measurements, estimates and declared information. | RMB-T01 |
| RMB-505 | Identify calculation methods used. | RMB-T01 |
| RMB-506 | Distinguish coverage, estimated reliability and observed accuracy. | RMB-T01 |
| RMB-507 | Distinguish technical, semantic and organizational quality. | RMB-T01 |
| RMB-508 | Prevent double counting in multidimensional statistics. | RMB-T01 |
| RMB-509 | Identify sample representativeness and limitations. | RMB-T02 |
| RMB-510 | Do not improperly generalize partial evaluation results. | RMB-T01 |
| RMB-511 | Check scope comparability in comparative analysis. | RMB-T02 |
| RMB-512 | Identify methodological differences between compared measurements. | RMB-T02 |
| RMB-513 | Account for changes independent of MAYOMABO in temporal comparisons. | RMB-T02 |
| RMB-514 | Do not automatically attribute all observed improvements to MAYOMABO. | RMB-T01 |
| RMB-515 | Distinguish measured, estimated and user-reported benefits. | RMB-T01 |
| RMB-516 | Account for costs and required interventions when evaluating net benefits. | RMB-T02 |
| RMB-517 | Do not present reduced message volume as inherently beneficial. | RMB-T01 |
| RMB-518 | Do not treat absence of user corrections as proof of accuracy. | RMB-T01 |
| RMB-519 | Allow definition of quality objectives and criteria. | RMB-T03 |
| RMB-520 | Adapt quality requirements to processing risks. | RMB-T02 |
| RMB-521 | Detect significant quality degradation when necessary data is available. | RMB-T02 |
| RMB-522 | Identify recurring errors and anomalies. | RMB-T02 |
| RMB-523 | Allow users to report incorrect or unsatisfactory results. | RMB-T01 |
| RMB-524 | Incorporate user feedback into quality evaluations in a controlled manner. | RMB-T02 |
| RMB-525 | Evaluate consequences of significant processing method changes. | RMB-T02 |
| RMB-526 | Do not artificially change measurement methods solely to improve displayed indicators. | RMB-T01 |
| RMB-527 | Explicitly present MAYOMABO's functional capabilities and limitations. | RMB-T01 |
| RMB-528 | Identify unavailable or partially operational features. | RMB-T02 |
| RMB-529 | Present partial results and unperformed operations. | RMB-T02 |
| RMB-530 | Allow inspection of underlying indicator details subject to authorization. | RMB-T02 |
| RMB-531 | Allow customization of dashboards and reports. | RMB-T03 |
| RMB-532 | Preserve information necessary to interpret exported reports. | RMB-T01 |
| RMB-533 | Identify costs and resource consumption when ascertainable. | RMB-T02 |
| RMB-534 | Do not conceal critical anomalies behind favorable aggregate indicators. | RMB-T01 |
| RMB-535 | Do not present unestablished features, guarantees or benefits as available or demonstrated. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-486 to RMB-493 | BSN-006, BSN-010, BSN-027, BSN-034, BSN-041, BSN-047 |
| RMB-494 to RMB-501 | BSN-027, BSN-029, BSN-033, BSN-034, BSN-041, BSN-042 |
| RMB-502 to RMB-510 | BSN-034, BSN-044, BSN-045, BSN-046, BSN-047, BSN-049 |
| RMB-511 to RMB-518 | BSN-016, BSN-034, BSN-047, BSN-048, BSN-049, BSN-050 |
| RMB-519 to RMB-526 | BSN-010, BSN-020, BSN-034, BSN-035, BSN-039, BSN-047, BSN-050 |
| RMB-527 to RMB-535 | BSN-027, BSN-033, BSN-034, BSN-038, BSN-041, BSN-042, BSN-044, BSN-049 |

Primary domains: DOM-02, DOM-03, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-13, DOM-14, DOM-15, DOM-16.

### 6.13. RMB-F13 - Configuration and Customization

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-536 | Allow adaptation of MAYOMABO behavior to user needs. | RMB-T01 |
| RMB-537 | Do not impose a single organization method. | RMB-T01 |
| RMB-538 | Provide multiple settings presentation levels. | RMB-T01 |
| RMB-539 | Keep presentation level independent of authorized functional capabilities. | RMB-T01 |
| RMB-540 | Preserve settings when changing presentation levels. | RMB-T01 |
| RMB-541 | Provide coherent and prudent initial values. | RMB-T01 |
| RMB-542 | Allow modification of configurable defaults. | RMB-T03 |
| RMB-543 | Do not bypass fundamental protections through configuration. | RMB-T01 |
| RMB-544 | Allow application-wide settings. | RMB-T03 |
| RMB-545 | Allow account-specific settings. | RMB-T03 |
| RMB-546 | Allow architecture-specific settings. | RMB-T03 |
| RMB-547 | Allow processing-type-specific settings. | RMB-T03 |
| RMB-548 | Allow rule- or operation-specific settings. | RMB-T03 |
| RMB-549 | Explicitly define setting inheritance and override mechanisms. | RMB-T01 |
| RMB-550 | Allow identification of effective setting values. | RMB-T01 |
| RMB-551 | Allow identification of the origin of effective values. | RMB-T01 |
| RMB-552 | Do not use configuration overrides to neutralize mandatory restrictions. | RMB-T01 |
| RMB-553 | Provide optional configuration profiles. | RMB-T03 |
| RMB-554 | Allow customization of proposed profiles. | RMB-T03 |
| RMB-555 | Allow creation of user-defined profiles. | RMB-T03 |
| RMB-556 | Present significant changes resulting from profile application. | RMB-T02 |
| RMB-557 | Do not implicitly grant new authorizations when applying profiles. | RMB-T01 |
| RMB-558 | Provide progressive initial configuration guidance. | RMB-T01 |
| RMB-559 | Allow interruption and resumption of guided configuration. | RMB-T01 |
| RMB-560 | Allow skipping optional configuration steps. | RMB-T01 |
| RMB-561 | Allow customization of application appearance. | RMB-T03 |
| RMB-562 | Allow adaptation of information density and presentation. | RMB-T03 |
| RMB-563 | Allow customization of dashboards and workspaces. | RMB-T03 |
| RMB-564 | Allow customization of navigation and feature access. | RMB-T03 |
| RMB-565 | Allow adaptation of information and explanation detail. | RMB-T03 |
| RMB-566 | Account for visual, motor and cognitive accessibility needs. | RMB-T01 |
| RMB-567 | Do not convey essential information solely through color. | RMB-T01 |
| RMB-568 | Provide accessible alternatives for essential interactions. | RMB-T01 |
| RMB-569 | Allow adaptation of language and regional settings. | RMB-T03 |
| RMB-570 | Keep interface language independent of analyzed message languages. | RMB-T01 |
| RMB-571 | Do not automatically rename user categories solely because of language changes. | RMB-T01 |
| RMB-572 | Check setting validity before application. | RMB-T01 |
| RMB-573 | Detect incompatible or contradictory configurations. | RMB-T02 |
| RMB-574 | Check significant consequences of configuration changes. | RMB-T02 |
| RMB-575 | Distinguish saved, pending and effectively applied configurations. | RMB-T01 |
| RMB-576 | Account for ongoing processing when changing configuration. | RMB-T02 |
| RMB-577 | Do not silently modify explicit user preferences. | RMB-T01 |
| RMB-578 | Allow disabling optional customization recommendations. | RMB-T03 |
| RMB-579 | Maintain history of significant configuration changes. | RMB-T01 |
| RMB-580 | Allow comparison of configuration versions. | RMB-T02 |
| RMB-581 | Allow selective restoration of previous settings. | RMB-T02 |
| RMB-582 | Do not automatically reactivate revoked authorizations during configuration restoration. | RMB-T01 |
| RMB-583 | Allow selective reset of configurable settings. | RMB-T03 |
| RMB-584 | Distinguish configuration reset, local data erasure and remote mailbox modification. | RMB-T01 |
| RMB-585 | Allow configuration export and import subject to applicable security and compatibility checks. | RMB-T02 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-536 to RMB-543 | BSN-005, BSN-030, BSN-036, BSN-037, BSN-038, BSN-039 |
| RMB-544 to RMB-552 | BSN-019, BSN-023, BSN-030, BSN-036, BSN-039, BSN-040, BSN-052 |
| RMB-553 to RMB-560 | BSN-029, BSN-036, BSN-037, BSN-038, BSN-039, BSN-042 |
| RMB-561 to RMB-571 | BSN-036, BSN-038, BSN-039, BSN-041, BSN-042, BSN-043, BSN-044 |
| RMB-572 to RMB-578 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-031, BSN-034, BSN-039 |
| RMB-579 to RMB-585 | BSN-009, BSN-026, BSN-032, BSN-033, BSN-036, BSN-054, BSN-055 |

Primary domains: DOM-01, DOM-14, DOM-16.

### 6.14. RMB-F14 - Portability and Interoperability

| ID | Obligation | Type |
| --- | --- | --- |
| RMB-586 | Keep MAYOMABO's functional model independent of any particular mail provider. | RMB-T01 |
| RMB-587 | Distinguish internal functional concepts from provider representations. | RMB-T01 |
| RMB-588 | Distinguish internal identifiers from provider-specific identifiers. | RMB-T01 |
| RMB-589 | Identify capabilities and limitations of each supported provider. | RMB-T01 |
| RMB-590 | Adapt operations to actually available capabilities. | RMB-T02 |
| RMB-591 | Do not assume feature equivalence solely from names. | RMB-T01 |
| RMB-592 | Do not silently degrade functional guarantees during adaptation. | RMB-T01 |
| RMB-593 | Allow local retention of organizational elements not representable by a provider. | RMB-T03 |
| RMB-594 | Allow transfer of organizational architectures between compatible environments. | RMB-T02 |
| RMB-595 | Allow transfer of categories and their definitions. | RMB-T02 |
| RMB-596 | Allow transfer of rules and their versions. | RMB-T02 |
| RMB-597 | Allow transfer of user preferences and configurations. | RMB-T02 |
| RMB-598 | Allow transfer of classifications and associations when corresponding elements can be identified. | RMB-T02 |
| RMB-599 | Allow transfer of references and corrections useful for classification improvement. | RMB-T02 |
| RMB-600 | Preserve relationships and dependencies needed to use transferred elements. | RMB-T01 |
| RMB-601 | Distinguish organization transfer from transfer of messages themselves. | RMB-T01 |
| RMB-602 | Allow selective export of authorized functional elements. | RMB-T01 |
| RMB-603 | Allow export of functional environments within available and authorized data limits. | RMB-T02 |
| RMB-604 | Prefer open, documented formats usable independently of MAYOMABO. | RMB-T04 |
| RMB-605 | Distinguish exports for consultation from exports for faithful reimport. | RMB-T01 |
| RMB-606 | Identify export content, scope and limitations. | RMB-T01 |
| RMB-607 | Exclude authentication secrets from ordinary exports. | RMB-T01 |
| RMB-608 | Respect confidentiality and transmission restrictions during export. | RMB-T01 |
| RMB-609 | Allow verification of exported element integrity. | RMB-T01 |
| RMB-610 | Treat imported data as untrusted until appropriately verified. | RMB-T01 |
| RMB-611 | Verify imported data structure, format and integrity. | RMB-T01 |
| RMB-612 | Verify compatibility of imported elements with target environments. | RMB-T02 |
| RMB-613 | Detect identity, content and dependency conflicts during import. | RMB-T02 |
| RMB-614 | Do not determine element identity solely from names. | RMB-T01 |
| RMB-615 | Allow selection of import conflict resolution strategies. | RMB-T03 |
| RMB-616 | Present significant import consequences before integration. | RMB-T02 |
| RMB-617 | Do not automatically activate imported rules or automation without appropriate validation. | RMB-T01 |
| RMB-618 | Do not treat imported authorizations as automatically valid. | RMB-T01 |
| RMB-619 | Do not implicitly trigger remote modifications during import. | RMB-T01 |
| RMB-620 | Identify exchange format and structure versions. | RMB-T01 |
| RMB-621 | Check data compatibility upon significant version changes. | RMB-T02 |
| RMB-622 | Identify transformations necessary for data migration. | RMB-T02 |
| RMB-623 | Preserve original data during migration when possible, necessary and authorized. | RMB-T02 |
| RMB-624 | Allow resuming interrupted migrations or recovering a consistent state. | RMB-T02 |
| RMB-625 | Do not conceal migration-related information loss or incompatibility. | RMB-T01 |
| RMB-626 | Do not guarantee unestablished forward or backward compatibility. | RMB-T01 |
| RMB-627 | Allow integration of compatible external services and tools. | RMB-T02 |
| RMB-628 | Subject external integrations to the same protections as internal features. | RMB-T01 |
| RMB-629 | Do not bypass authorization, simulation or traceability obligations through external integrations. | RMB-T01 |
| RMB-630 | Distinguish personal exports from exports intended for sharing. | RMB-T01 |
| RMB-631 | Exclude unnecessary personal and historical information from shareable templates by default. | RMB-T04 |
| RMB-632 | Preserve messages and remote organization when stopping or abandoning MAYOMABO. | RMB-T01 |
| RMB-633 | Allow retrieval of portable functional elements before leaving the application. | RMB-T01 |
| RMB-634 | Inform users of features and automation that may stop or continue after MAYOMABO stops. | RMB-T02 |
| RMB-635 | Distinguish application shutdown, access revocation, account removal and local data erasure. | RMB-T01 |

Primary need relationships (grouped, not individual mappings):

| Rules | Needs |
| --- | --- |
| RMB-586 to RMB-593 | BSN-005, BSN-009, BSN-036, BSN-051, BSN-052, BSN-053, BSN-055 |
| RMB-594 to RMB-601 | BSN-009, BSN-019, BSN-032, BSN-035, BSN-036, BSN-053, BSN-054, BSN-055 |
| RMB-602 to RMB-609 | BSN-022, BSN-023, BSN-025, BSN-026, BSN-027, BSN-033, BSN-054, BSN-055 |
| RMB-610 to RMB-619 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-034, BSN-053, BSN-054, BSN-055 |
| RMB-620 to RMB-626 | BSN-009, BSN-026, BSN-032, BSN-034, BSN-054, BSN-055 |
| RMB-627 to RMB-631 | BSN-022, BSN-025, BSN-030, BSN-033, BSN-037, BSN-039, BSN-054 |
| RMB-632 to RMB-635 | BSN-009, BSN-020, BSN-022, BSN-023, BSN-026, BSN-030, BSN-054, BSN-055 |

Primary domains: DOM-01, DOM-02, DOM-04, DOM-05, DOM-06, DOM-07, DOM-08, DOM-09, DOM-10, DOM-11, DOM-12, DOM-13, DOM-14, DOM-15, DOM-16.

## 7. Normative articulation and consolidation

- Preserve historical identifiers and obligations. Consolidation must not remove protections or silently change their scope.
- Distinguish strict duplication, partial overlap, specialization, complementarity and transversal reminders (DUP-T01–05).
- Consolidation strategies: retain, reference, merge, specialize, reformulate, deprecate (DUP-S01–06).
- Normative relationships: dependency, specialization, complement, reference, consolidation (RMB-R01–05).
- Documentary states: draft, active, consolidated, abrogated (RMB-E01–04).
- Coverage qualifications: direct, transversal, partial, absent (COV-E01–04).
- Inconsistency types: direct contradiction, priority ambiguity, scope conflict, circular dependency, conditional incompatibility, external conflict (INC-T01–06).
- Resolution strategies: clarification, normative articulation, conceptual separation, conditional application, safe abstention, explicitly validated revision (INC-S01–06).
- Criticality: minor, moderate, major, critical (INC-C01–04).

No rule is merged, abrogated or renumbered by this compact transcription. Detailed consolidation and individual traceability remain pending.

## 8. Operational clarifications

- Trash is distinct from permanent deletion; provider automatic purging may limit restoration. Where replacement associations cannot coexist, require an alternative with sufficient preservation guarantees or block the operation.
- Autonomy N1–N4 is independent of authorization. Revocation stops new affected operations; verify in-flight results only when possible and authorized. Restoration requires its own applicable authorization.
- Access, analysis, retention, transmission and external reuse are distinct. External analysis does not imply permission for external retention, reuse or training. Abstain when service conditions cannot be sufficiently established.
- Minimum classification cardinalities do not justify invented associations. Isolated corrections are one-time by default unless generalization is validated or authorized by policy.
- Rule conditions use three-valued logic: true, false and indeterminate. Missing information is not automatically false; technical errors are distinct. Strong Kleene logic applies.
- Mandatory simulation cannot be skipped by preauthorization. Significant changes require applicable revalidation. Pilot success is not general permission to continue.
- Mandatory traceability and reference states must be available before dependent operations. Local erasure may reduce restoration guarantees; explain consequences and respect applicable erasure decisions.
- Differential restoration preserves unrelated concurrent changes. No automatic rollback solely because processing was interrupted.
- Configuration profiles and imports cannot grant implicit authorization. Portability does not imply provider equivalence or guaranteed compatibility.

## 9. Validation and remaining work

Phase 01.06 established conceptual coverage of 55 user needs across 16 functional domains. This is not an exhaustive rule-by-rule traceability or implementation audit. Individual BSN/RMB, FCT/RMB and test mappings, detailed rule sheets, consolidation of overlapping obligations, numerical limits and technical feasibility remain to be verified. No technical implementation guarantee is established.

See [Functional Requirements](05-functional-requirements.md), [Non-functional Requirements](07-non-functional-requirements.md), [Constraints and Dependencies](08-constraints-and-dependencies.md), [MVP and Roadmap](09-mvp-and-roadmap.md), [Traceability](10-traceability.md), [Reference Register](11-reference-register.md) and [Glossary](12-glossary.md).
