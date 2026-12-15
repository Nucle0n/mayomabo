# DOM-10 — Feature-centered need mapping

Sources: [domain catalog](../../specifications/functional/05-functional-domains/dom-10-supervision-and-authorizations.md), [business needs](../../specifications/functional/03-problems-and-needs.md).

Provisional group-level associations. Multiple needs apply collectively, not to every feature. Direct and enabling contributions may coexist. Secondary links and historical equivalence remain open.

| Features | Need | Contribution | Rationale |
| --- | --- | --- | --- |
| FCT-843 to FCT-853 | BSN-023, BSN-030 | Enabling | Evaluate cumulative permissions and block unresolved or conflicting authorization conditions. |
| FCT-854 | BSN-041 | Direct | Explain authorization decisions. |
| FCT-855 to FCT-857 | BSN-030 | Direct | Configure account, operation and category restrictions. |
| FCT-858 | BSN-024 | Direct | Control accessible data categories. |
| FCT-859 | BSN-025 | Direct | Restrict transmission destinations. |
| FCT-860 to FCT-863 | BSN-030 | Direct | Restrict rules, quantities, time and risk conditions. |
| FCT-864 | BSN-040 | Direct | Restrict autonomy by context. |
| FCT-865 to FCT-869 | BSN-024, BSN-025, BSN-030 | Mixed | Restrict purposes and processing activities, combine policies and verify permissions. |
| FCT-870 to FCT-877 | BSN-040, BSN-021 | Mixed | Configure and determine effective autonomy levels. |
| FCT-878 to FCT-879 | BSN-029, BSN-040 | Mixed | Identify human intervention and enable autonomy changes. |
| FCT-880 | BSN-028 | Direct | Present consequences of autonomy changes. |
| FCT-881 | BSN-030 | Enabling | Prevent default automatic remote write grants. |
| FCT-882 to FCT-896 | BSN-029, BSN-030, BSN-023 | Mixed | Create, scope, activate, modify, renew and inspect authorizations. |
| FCT-897 to FCT-900 | BSN-029 | Mixed | Create, organize and inspect requests for human decisions. |
| FCT-901 to FCT-904 | BSN-028, BSN-041 | Direct | Present consequences, reasons, risks and restoration limitations. |
| FCT-905 to FCT-911 | BSN-029, BSN-030 | Direct | Validate, authorize, reject, defer or modify proposals within applicable restrictions. |
| FCT-912 to FCT-913 | BSN-029, BSN-034 | Enabling | Detect stale proposals and track distinct decision states. |
| FCT-914 to FCT-920 | BSN-023, BSN-027, BSN-030 | Mixed | Inspect configured and effective permissions, origins and scopes. |
| FCT-921 to FCT-925 | BSN-023, BSN-028, BSN-030, BSN-041 | Mixed | Configure and compare permissions, explain restrictions and verify consistency. |
| FCT-926 to FCT-932 | BSN-027, BSN-044 | Mixed | Present operational and account status, pending decisions and active rules. |
| FCT-933 to FCT-934 | BSN-034 | Direct | Surface anomalies and critical alerts. |
| FCT-935 to FCT-939 | BSN-027, BSN-030 | Mixed | Inspect progress, processing scope, authorization and limits. |
| FCT-940 to FCT-949 | BSN-031 | Direct | Provide intervention controls and block new operations within suspended scope. |
| FCT-950 to FCT-951 | BSN-031, BSN-034 | Enabling | Identify and reconcile in-flight operations after suspension. |
| FCT-952 to FCT-954 | BSN-031, BSN-030 | Mixed | Preserve suspension and verify authorized resumption. |
| FCT-955 to FCT-956 | BSN-023 | Direct | Revoke selected authorizations. |
| FCT-957 to FCT-964 | BSN-023, BSN-030 | Enabling | Detect expiration and reassess conditions, permissions and limits. |
| FCT-965 to FCT-968 | BSN-023, BSN-030, BSN-027 | Mixed | Identify affected operations, block unauthorized initiation and prevent implicit restoration of revoked permissions. |
| FCT-969 to FCT-974 | BSN-023, BSN-030, BSN-040 | Enabling | Prevent self-granted privileges or autonomy through AI, learning, imports or configuration. |
| FCT-975 to FCT-977 | BSN-040, BSN-028, BSN-029 | Mixed | Recommend and explain changes while requiring explicit approval. |
| FCT-978 | BSN-034 | Direct | Report detected escalation attempts. |
| FCT-979 to FCT-989 | BSN-033, BSN-023 | Mixed | Preserve and inspect authorization and decision history, associate operations and export authorized records; not a complete operation history. |
| FCT-990 to FCT-995 | BSN-039, BSN-040 | Mixed | Offer optional permission and autonomy profiles, including custom settings. |
| FCT-996 to FCT-1000 | BSN-028, BSN-029, BSN-040 | Mixed | Preview, compare, customize and explicitly accept profile changes without bypassing authorization. |
| FCT-1001 to FCT-1002 | BSN-042, BSN-038 | Direct | Guide users and explain permission concepts in understandable terms. |
| FCT-1003 | BSN-034, BSN-030 | Enabling | Identify inconsistent or excessively permissive configurations. |

## Review boundaries

- Technical capability, provider permission, internal authorization, contextual restrictions, execution authorization and operational admissibility remain distinct. All applicable controls must be satisfied.
- Proposal validation is not execution authorization. Suspension is not restoration; in-flight operations require reconciliation.
- Profiles and reconnection cannot implicitly grant privileges.
- Authorization history is not equivalent to a complete operation history.
- This mapping is a proposed refinement of section 4.10.28, not a replacement of historical associations. No individual secondary-link completeness is claimed.

Coverage check: 161 unique feature identifiers in 36 rows; all catalog feature identifiers covered.
