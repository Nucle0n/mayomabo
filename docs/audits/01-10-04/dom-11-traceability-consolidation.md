# DOM-11 — Feature-centered need mapping

Sources: [domain catalog](../../specifications/functional/05-functional-domains/dom-11-traceability-and-restoration.md), [business needs](../../specifications/functional/03-problems-and-needs.md).

Provisional group-level associations. Multiple needs apply collectively, not to every feature. Secondary links and historical equivalence remain open.

| Features | Need | Contribution | Rationale |
| --- | --- | --- | --- |
| FCT-1004 to FCT-1018 | BSN-027, BSN-033, BSN-034 | Enabling | Collect significant events, including failures and blocked operations, as evidence for history and verification. |
| FCT-1019 to FCT-1021 | BSN-027, BSN-033, BSN-041 | Direct | Expose activity, decisions and security history through complementary logs. |
| FCT-1022 to FCT-1026 | BSN-033, BSN-034 | Enabling | Support diagnosis, correlation and mandatory traceability despite configurable detail. |
| FCT-1027 | BSN-038, BSN-033 | Direct | Adapt log views to user and diagnostic needs. |
| FCT-1028 | BSN-022 | Enabling | Isolate historical information by account. |
| FCT-1029 to FCT-1040 | BSN-027, BSN-033 | Enabling | Identify operations, origins, actors and applicable versions and authorizations. |
| FCT-1041 | BSN-041 | Enabling | Preserve authorized decision evidence. |
| FCT-1042 to FCT-1046 | BSN-032, BSN-033, BSN-034 | Enabling | Distinguish intent, actual changes and verified outcomes and reconstruct dependencies. |
| FCT-1047 to FCT-1054 | BSN-032 | Enabling | Preserve and identify reference states at appropriate scopes. |
| FCT-1055 to FCT-1056 | BSN-009, BSN-032 | Enabling | Preserve initial associations and statuses for restoration. |
| FCT-1057 to FCT-1059 | BSN-032, BSN-034 | Enabling | Record dependencies and verify reference sufficiency and integrity. |
| FCT-1060 | BSN-022 | Enabling | Minimize reference information. |
| FCT-1061 | BSN-032 | Enabling | Verify availability before dependent operations. |
| FCT-1062 to FCT-1071 | BSN-032, BSN-029 | Direct | Select, adjust and exclude restoration targets at different scopes. |
| FCT-1072 to FCT-1073 | BSN-032, BSN-028 | Direct | Expose eligibility and limitations before restoration. |
| FCT-1074 to FCT-1076 | BSN-032, BSN-034 | Enabling | Identify actual changes, current state and possible inverse operations. |
| FCT-1077 to FCT-1081 | BSN-032, BSN-009 | Mixed | Prepare inverse association, status and structural changes and restore validated configuration versions. |
| FCT-1082 to FCT-1085 | BSN-026, BSN-032 | Enabling | Preserve unrelated changes and prepare only necessary, safe inverse operations. |
| FCT-1086 | BSN-032, BSN-030 | Direct | Initiate admissible authorized restoration through execution mechanisms. |
| FCT-1087 | BSN-034 | Direct | Verify actual restoration results. |
| FCT-1088 | BSN-033 | Enabling | Preserve original history after restoration. |
| FCT-1089 to FCT-1095 | BSN-028, BSN-032 | Mixed | Simulate restoration and assess prerequisites, consequences, risk and feasibility. |
| FCT-1096 to FCT-1098 | BSN-032 | Enabling | Construct ordered and progressive inverse operation plans. |
| FCT-1099 | BSN-029, BSN-030 | Direct | Request required restoration authorization. |
| FCT-1100 to FCT-1101 | BSN-034, BSN-032 | Enabling | Check plan validity and compare verified results with intended outcomes. |
| FCT-1102 to FCT-1109 | BSN-032, BSN-034 | Enabling | Detect conflicts, subsequent changes, missing information and authorization conflicts. |
| FCT-1110 to FCT-1112 | BSN-028, BSN-029, BSN-032 | Mixed | Present conflicts and enable individual or previously authorized resolution. |
| FCT-1113 to FCT-1115 | BSN-026, BSN-032 | Mixed | Continue only safe independent work, abstain on unresolved conflicts and report impossibility. |
| FCT-1116 to FCT-1118 | BSN-026, BSN-042 | Mixed | Explain backup requirements and guide independent backup preparation. |
| FCT-1119 to FCT-1125 | BSN-026, BSN-034 | Mixed | Register backup references and assess accessible artifacts, scope, age, integrity and verification limits. |
| FCT-1126 | BSN-028, BSN-032 | Direct | Explain the distinction between independent backups and logical restoration. |
| FCT-1127 to FCT-1132 | BSN-033, BSN-034 | Enabling | Protect history, preserve corrections and detect alterations or logging gaps. |
| FCT-1133 to FCT-1135 | BSN-032, BSN-033 | Enabling | Block dependent or sensitive operations when required evidence cannot be preserved. |
| FCT-1136 | BSN-022 | Enabling | Restrict sensitive historical access. |
| FCT-1137 to FCT-1138 | BSN-034, BSN-033 | Mixed | Report integrity anomalies and associate restoration with original history. |
| FCT-1139 to FCT-1144 | BSN-022, BSN-024 | Enabling | Minimize logging and restrict sensitive content and authentication secrets. |
| FCT-1145 to FCT-1147 | BSN-022, BSN-032 | Mixed | Configure retention and identify dependencies on retained evidence. |
| FCT-1148 to FCT-1149 | BSN-028, BSN-032 | Direct | Explain purge consequences and possible loss of restoration capability. |
| FCT-1150 to FCT-1153 | BSN-022, BSN-030, BSN-032 | Mixed | Apply authorized purge and retention policies and reassess restoration feasibility. |
| FCT-1154 to FCT-1160 | BSN-033, BSN-027, BSN-041 | Direct | Provide centralized authorized history consultation, search and related-event exploration. |
| FCT-1161 to FCT-1163 | BSN-032, BSN-034 | Direct | Present restoration possibilities, limitations and verified restoration history. |
| FCT-1164 to FCT-1165 | BSN-033, BSN-032 | Enabling | Export authorized history and reference information; no general configuration portability guarantee. |
| FCT-1166 | BSN-032 | Direct | Initiate controlled restoration preparation from history. |

## Review reservations

- Logical restoration is conditional and is not an independent backup. Backup checks do not establish full recoverability.
- Restoration preparation and authorization remain distinct from execution through DOM-08.
- Historical export alone does not establish BSN-054 (rule and preference portability). Classification restoration alone does not establish prevention of recurring errors (BSN-035). These original group candidates remain available for further review.
- Retention and authorized purge may reduce restoration feasibility; history integrity does not imply indefinite retention.

Coverage check: 163 feature identifiers, 43 rows, no missing or duplicate feature identifiers; all referenced needs exist.
