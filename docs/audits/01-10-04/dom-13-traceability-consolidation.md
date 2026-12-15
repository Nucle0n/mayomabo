# DOM-13 — Feature-centered need mapping

Sources: [domain catalog](../../specifications/functional/05-functional-domains/dom-13-search-and-exploration.md), [business needs](../../specifications/functional/03-problems-and-needs.md).

Provisional group-level proposals based on current definitions. Multiple needs apply collectively, not to every feature. Direct, Enabling and Mixed describe group contributions, not historical validation.

| Features | Need | Contribution | Rationale |
| --- | --- | --- | --- |
| FCT-1339 to FCT-1346 | BSN-012, BSN-013, BSN-014 | Direct | Provide complementary search modes for retrieving messages and related information. |
| FCT-1347 to FCT-1350 | BSN-012, BSN-039 | Enabling | Identify and select supported mechanisms, including AI-independent search, and disclose limitations. |
| FCT-1351 to FCT-1363 | BSN-012, BSN-013, BSN-014 | Direct | Retrieve messages using explicit metadata, authorized content and account criteria. |
| FCT-1364 to FCT-1370 | BSN-012, BSN-039 | Mixed | Combine, modify and validate structured conditions. |
| FCT-1371 to FCT-1375 | BSN-012, BSN-013, BSN-038 | Mixed | Translate freely expressed requests into identifiable search intent and criteria. |
| FCT-1376 to FCT-1382 | BSN-012, BSN-038, BSN-042 | Mixed | Expose interpretations, permit corrections and clarify ambiguity or unsupported intent. |
| FCT-1383 | BSN-023, BSN-024, BSN-025 | Enabling | Enforce authorized information and processing mechanisms. |
| FCT-1384 to FCT-1388 | BSN-012, BSN-013, BSN-014 | Direct | Retrieve messages, conversations, attachments, correspondents and categories. |
| FCT-1389 to FCT-1391 | BSN-019, BSN-027 | Enabling | Retrieve architectures, rules and classification decisions for inspection; retrieval alone does not explain decisions. |
| FCT-1392 to FCT-1395 | BSN-027, BSN-033 | Mixed | Retrieve operations, plans, reports and authorization history for inspection. |
| FCT-1396 to FCT-1398 | BSN-012, BSN-039 | Mixed | Search across supported types and identify or restrict result types. |
| FCT-1399 | BSN-023, BSN-024 | Enabling | Enforce access restrictions independently for each element type. |
| FCT-1400 to FCT-1409 | BSN-013 | Mixed | Find attachments by metadata or authorized extracted content, including supported OCR. |
| FCT-1410 to FCT-1414 | BSN-013, BSN-024, BSN-027 | Mixed | Select analysis depth, disclose exclusions and verify processing authorization. |
| FCT-1415 to FCT-1416 | BSN-022, BSN-026 | Enabling | Prevent attachment execution and unauthorized external resource loading. |
| FCT-1417 to FCT-1427 | BSN-008, BSN-012, BSN-014 | Mixed | Navigate classifications and refine populations across dimensions without losing context. |
| FCT-1428 to FCT-1430 | BSN-044, BSN-045 | Mixed | Summarize explored populations, identify overlaps and reuse DOM-12 statistical capabilities. |
| FCT-1431 to FCT-1438 | BSN-012, BSN-016, BSN-039 | Mixed | Preserve reusable search criteria, including relative dates; removal does not modify messages. |
| FCT-1439 to FCT-1446 | BSN-012, BSN-015, BSN-036 | Mixed | Configure and consult dynamic views, distinguish calculated membership from remote categories and disclose freshness. |
| FCT-1447 to FCT-1454 | BSN-012, BSN-002, BSN-015, BSN-039 | Mixed | Order results using available criteria; importance ordering depends on configured criteria. |
| FCT-1455 to FCT-1458 | BSN-012, BSN-027 | Enabling | Qualify relevance and ordering limitations without equating relevance with classification correctness. |
| FCT-1459 to FCT-1466 | BSN-012, BSN-013, BSN-014, BSN-033 | Mixed | Navigate related messages, attachments, rules and operations. |
| FCT-1467 to FCT-1470 | BSN-014, BSN-027 | Mixed | Qualify inferred relationships, show evidence and preserve navigation context. |
| FCT-1471 | BSN-023, BSN-024 | Enabling | Enforce access restrictions during relational navigation. |
| FCT-1472 to FCT-1479 | BSN-012, BSN-013, BSN-051 | Mixed | Select and query supported local or remote sources; provider translation supports but does not guarantee portability. |
| FCT-1480 to FCT-1485 | BSN-012, BSN-027 | Enabling | Reconcile sources, avoid duplicates and disclose discrepancies, freshness and provider limitations. |
| FCT-1486 | BSN-024 | Enabling | Restrict indexing to authorized information. |
| FCT-1487 to FCT-1494 | BSN-012 | Enabling | Create, refresh, evaluate, reconstruct and remove search indexes. |
| FCT-1495 to FCT-1497 | BSN-022, BSN-023, BSN-024 | Enabling | Reassess authorization and protect indexed and derived information. |
| FCT-1498 to FCT-1500 | BSN-012, BSN-027 | Enabling | Monitor index resources and disclose index status. |
| FCT-1501 to FCT-1506 | BSN-009, BSN-026, BSN-030 | Enabling | Preserve remote state, read status, classification associations and content during search. |
| FCT-1507 to FCT-1509 | BSN-022, BSN-026 | Enabling | Protect consultation from untrusted active content and unauthorized external loading. |
| FCT-1510 | BSN-025 | Enabling | Enforce transmission authorizations. |
| FCT-1511 to FCT-1512 | BSN-026, BSN-030 | Enabling | Separate retrieval from modification and prevent unauthorized side effects. |
| FCT-1513 to FCT-1517 | BSN-006, BSN-007, BSN-028 | Enabling | Prepare selected populations for audit, classification or simulation, without executing them. |
| FCT-1518 | BSN-019 | Enabling | Reuse search criteria to prepare rules. |
| FCT-1519 to FCT-1520 | BSN-029, BSN-030 | Enabling | Prepare authorized export or reorganization scopes; preparation is not execution. |
| FCT-1521 to FCT-1524 | BSN-028, BSN-029, BSN-030 | Enabling | Preserve and reassess selected populations and enforce subsequent domain-specific authorizations. |
| FCT-1525 to FCT-1532 | BSN-012, BSN-013, BSN-027 | Mixed | Disclose effective search scope, criteria, coverage, freshness, exclusions and restrictions. |
| FCT-1533 to FCT-1539 | BSN-012, BSN-013, BSN-027 | Mixed | Qualify semantic matches, uncertainty, partial results and failures; empty results do not prove absence. |

## Review reservations

- Search relevance, completeness and classification correctness are distinct.
- Dynamic views are not remote categories; refreshed populations cannot silently extend prior authorizations.
- DOM-12 statistical exploration is reused, not redefined.
- BSN-055 is not established by local/remote search alone; BSN-041 is not established merely by explaining result relevance. These historical candidate associations remain preserved in the source catalog.
- Secondary links and historical equivalence remain open.
