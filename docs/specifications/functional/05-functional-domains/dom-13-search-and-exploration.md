# MAYOMABO - DOM-13 - Search and Exploration

[Functional Requirements](../05-functional-requirements.md)

### 4.13. DOM-13 - Search and Exploration

#### 4.13.1. Purpose

Search and exploration enable users to exploit the
structured knowledge progressively acquired by
MAYOMABO.

These capabilities must extend beyond classification
and mailbox reorganization.

Users must be able to retrieve messages, documents,
information and historical events while exploring
their mailboxes through complementary perspectives.

The principal objectives of this domain are:

- Providing complementary search methods.
- Supporting advanced multi-criteria searches.
- Interpreting natural language requests.
- Searching across multiple element types.
- Searching authorized attachment information.
- Supporting multidimensional exploration.
- Providing saved searches and dynamic views.
- Supporting configurable result ordering.
- Enabling contextual and relational navigation.
- Combining local and remote information sources.
- Maintaining appropriate search indexes.
- Preserving mailbox information during searches.
- Reusing search results across functional domains.
- Communicating search coverage and limitations.

Search and exploration must remain subject to
applicable information access, confidentiality
and processing authorizations.

#### 4.13.2. Search Modes and Engines

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1339 | Textual Search | Search authorized information using words and expressions. |
| FCT-1340 | Structured Search | Search elements according to explicitly defined criteria. |
| FCT-1341 | Semantic Search | Identify potentially relevant elements according to their meaning. |
| FCT-1342 | Hybrid Search | Combine compatible textual, structured and semantic search methods. |
| FCT-1343 | Natural Language Search | Interpret freely formulated user search requests. |
| FCT-1344 | Similarity Search | Identify elements sharing relevant characteristics with reference elements. |
| FCT-1345 | Search Mode Selection | Enable users to select an appropriate search mode. |
| FCT-1346 | Search Mode Combination | Combine compatible search modes within a single search. |
| FCT-1347 | Search Capability Identification | Identify search capabilities available within the current environment. |
| FCT-1348 | Search Engine Selection | Select compatible and authorized search mechanisms. |
| FCT-1349 | AI-Independent Search | Preserve textual and structured search capabilities without artificial intelligence. |
| FCT-1350 | Search Mode Limitation Presentation | Explain unavailable or restricted search capabilities. |

#### 4.13.3. Multi-Criteria Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1351 | Sender Search | Search messages according to identifiable senders. |
| FCT-1352 | Recipient Search | Search messages according to accessible recipient information. |
| FCT-1353 | Domain Search | Search messages according to identifiable correspondent domains. |
| FCT-1354 | Subject Search | Search authorized message subject information. |
| FCT-1355 | Message Content Search | Search message body information when explicitly authorized. |
| FCT-1356 | Date-Based Search | Search elements according to relevant dates. |
| FCT-1357 | Period-Based Search | Search elements within specified temporal intervals. |
| FCT-1358 | Category-Based Search | Search messages according to classification associations. |
| FCT-1359 | Dimension-Based Search | Search elements according to classification dimensions. |
| FCT-1360 | Message Status Search | Search messages according to accessible message statuses. |
| FCT-1361 | Attachment Presence Search | Search messages according to attachment presence. |
| FCT-1362 | Size-Based Search | Search elements according to available size information. |
| FCT-1363 | Account-Based Search | Restrict searches to specified authorized accounts. |
| FCT-1364 | Conjunctive Search Conditions | Combine search conditions using logical AND operations. |
| FCT-1365 | Disjunctive Search Conditions | Combine search conditions using logical OR operations. |
| FCT-1366 | Negative Search Conditions | Exclude elements using logical NOT operations. |
| FCT-1367 | Nested Search Conditions | Support nested groups of compatible search conditions. |
| FCT-1368 | Search Criteria Modification | Enable modification of existing search criteria. |
| FCT-1369 | Search Criteria Reset | Enable removal of configured search criteria. |
| FCT-1370 | Search Criteria Validation | Identify invalid, incompatible or unsupported search conditions. |

#### 4.13.4. Natural Language Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1371 | Natural Language Request Input | Accept freely formulated search requests. |
| FCT-1372 | Search Intent Interpretation | Identify the information potentially requested by the user. |
| FCT-1373 | Search Criteria Extraction | Extract identifiable search criteria from natural language requests. |
| FCT-1374 | Temporal Expression Interpretation | Interpret relative and explicit temporal expressions. |
| FCT-1375 | Contextual Expression Interpretation | Interpret contextual references using authorized information. |
| FCT-1376 | Search Interpretation Presentation | Present the application's interpretation of a natural language request. |
| FCT-1377 | Search Interpretation Correction | Enable users to correct interpreted search criteria. |
| FCT-1378 | Search Ambiguity Detection | Identify significant ambiguities affecting search interpretation. |
| FCT-1379 | Search Clarification Request | Request clarification when ambiguity prevents reliable interpretation. |
| FCT-1380 | Alternative Search Interpretation Presentation | Present plausible alternative interpretations when appropriate. |
| FCT-1381 | Natural Language Search Translation | Translate interpreted requests into compatible search conditions. |
| FCT-1382 | Unsupported Search Intent Identification | Identify requests that cannot be reliably translated into supported searches. |
| FCT-1383 | Natural Language Search Authorization Enforcement | Restrict interpreted searches to authorized information and processing mechanisms. |

#### 4.13.5. Cross-Domain Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1384 | Message Search | Retrieve messages matching specified criteria. |
| FCT-1385 | Conversation Search | Retrieve identifiable conversations matching specified criteria. |
| FCT-1386 | Attachment Search | Retrieve attachment references matching authorized search criteria. |
| FCT-1387 | Correspondent Search | Retrieve identifiable correspondents matching specified criteria. |
| FCT-1388 | Category Search | Retrieve organizational categories matching specified criteria. |
| FCT-1389 | Architecture Search | Retrieve classification architectures and accessible versions. |
| FCT-1390 | Rule Search | Retrieve rules and accessible rule versions. |
| FCT-1391 | Classification Search | Retrieve classification decisions and associated information. |
| FCT-1392 | Operation and Event Search | Retrieve authorized operations and historical events. |
| FCT-1393 | Simulation and Plan Search | Retrieve accessible simulations and execution plans. |
| FCT-1394 | Report Search | Retrieve accessible reports. |
| FCT-1395 | Authorization Search | Retrieve authorized information concerning permissions and authorization history. |
| FCT-1396 | Global Search | Search across multiple supported element types. |
| FCT-1397 | Search Element Type Selection | Restrict searches to specified element types. |
| FCT-1398 | Search Result Type Identification | Identify the nature of each returned element. |
| FCT-1399 | Cross-Domain Search Authorization Enforcement | Apply information access restrictions independently to each searchable element type. |

#### 4.13.6. Attachment Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1400 | Attachment Presence Identification | Identify messages containing attachments. |
| FCT-1401 | Attachment Count Search | Search messages according to identifiable attachment counts. |
| FCT-1402 | Attachment Name Search | Search authorized attachment names. |
| FCT-1403 | Attachment Extension Search | Search attachments according to identifiable file extensions. |
| FCT-1404 | Attachment Format Search | Search attachments according to identifiable document formats. |
| FCT-1405 | Attachment Size Search | Search attachments according to available size information. |
| FCT-1406 | Attachment Text Extraction | Extract searchable text from supported and authorized documents. |
| FCT-1407 | Attachment Text Search | Search authorized text extracted from compatible attachments. |
| FCT-1408 | Attachment Semantic Search | Search supported attachment information according to its meaning. |
| FCT-1409 | Optical Character Recognition Search | Search text recognized within supported and authorized image-based documents. |
| FCT-1410 | Attachment Search Depth Selection | Select an appropriate authorized attachment search depth. |
| FCT-1411 | Attachment Format Compatibility Identification | Identify attachment formats supported by available analysis mechanisms. |
| FCT-1412 | Attachment Analysis Failure Identification | Identify attachments whose analysis could not be completed. |
| FCT-1413 | Attachment Search Coverage Presentation | Identify attachments excluded from content-based searches. |
| FCT-1414 | Attachment Search Authorization Enforcement | Verify applicable access and processing authorizations before attachment analysis. |
| FCT-1415 | Attachment Execution Prevention | Prevent attachment execution during search and analysis. |
| FCT-1416 | Attachment External Resource Protection | Prevent unauthorized external resource loading during attachment processing. |

#### 4.13.7. Multidimensional Exploration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1417 | Category Exploration | Explore messages associated with selected categories. |
| FCT-1418 | Hierarchical Exploration | Navigate through applicable category hierarchies. |
| FCT-1419 | Thematic Exploration | Explore messages according to thematic classifications. |
| FCT-1420 | Functional Exploration | Explore messages according to functional classifications. |
| FCT-1421 | Operational Exploration | Explore messages according to operational classifications. |
| FCT-1422 | Contextual Exploration | Explore messages according to identifiable contextual classifications. |
| FCT-1423 | Temporal Exploration | Explore elements according to relevant periods. |
| FCT-1424 | Custom Dimension Exploration | Explore elements using user-defined classification dimensions. |
| FCT-1425 | Cross-Dimensional Filtering | Combine exploration criteria across multiple dimensions. |
| FCT-1426 | Exploration Population Refinement | Progressively restrict the explored population. |
| FCT-1427 | Exploration Context Preservation | Preserve applicable criteria during progressive exploration. |
| FCT-1428 | Exploration Summary Presentation | Present relevant statistics describing the current exploration population. |
| FCT-1429 | Overlapping Population Identification | Identify overlapping categories and populations during exploration. |
| FCT-1430 | Statistical Exploration Integration | Reuse applicable statistical information and drill-down capabilities from DOM-12. |

#### 4.13.8. Saved Searches and Dynamic Views

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1431 | Search Preservation | Preserve reusable search criteria. |
| FCT-1432 | Saved Search Naming | Assign identifiable names to saved searches. |
| FCT-1433 | Saved Search Consultation | Provide access to previously saved searches. |
| FCT-1434 | Saved Search Execution | Execute a previously saved search using current applicable information. |
| FCT-1435 | Saved Search Modification | Modify preserved search criteria. |
| FCT-1436 | Saved Search Duplication | Create a reusable copy of an existing saved search. |
| FCT-1437 | Saved Search Removal | Remove a saved search without modifying matching mailbox elements. |
| FCT-1438 | Relative Temporal Criteria Preservation | Preserve reusable temporal criteria whose effective periods evolve over time. |
| FCT-1439 | Dynamic View Creation | Create a view representing elements matching preserved criteria. |
| FCT-1440 | Dynamic View Configuration | Configure the criteria and presentation of a dynamic view. |
| FCT-1441 | Dynamic View Refresh | Update dynamic view results according to available current information. |
| FCT-1442 | Dynamic View Consultation | Provide access to elements matching dynamic view criteria. |
| FCT-1443 | Dynamic View Modification | Modify an existing dynamic view. |
| FCT-1444 | Dynamic View Removal | Remove a dynamic view without modifying its previously matching elements. |
| FCT-1445 | Dynamic View Freshness Presentation | Identify the reference state or refresh date of a dynamic view. |
| FCT-1446 | Remote Category and Dynamic View Distinction | Distinguish remotely persisted associations from dynamically calculated memberships. |

#### 4.13.9. Result Ordering and Relevance

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1447 | Chronological Result Ordering | Order results according to relevant dates. |
| FCT-1448 | Relevance-Based Result Ordering | Order results according to their estimated correspondence with search criteria. |
| FCT-1449 | Alphabetical Result Ordering | Order results according to applicable textual properties. |
| FCT-1450 | Importance-Based Result Ordering | Order results according to available configured importance criteria. |
| FCT-1451 | Reliability-Based Result Ordering | Order results according to available reliability qualifications. |
| FCT-1452 | Size-Based Result Ordering | Order results according to available size information. |
| FCT-1453 | Custom Result Ordering | Combine multiple compatible ordering criteria. |
| FCT-1454 | Ordering Direction Selection | Select ascending or descending ordering where applicable. |
| FCT-1455 | Result Relevance Evaluation | Evaluate correspondence between returned elements and applicable search criteria. |
| FCT-1456 | Result Relevance Explanation | Present available information explaining result relevance. |
| FCT-1457 | Relevance and Classification Reliability Distinction | Distinguish search relevance from classification reliability and correctness. |
| FCT-1458 | Ordering Limitation Presentation | Identify unavailable information affecting result ordering. |

#### 4.13.10. Contextual and Relational Navigation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1459 | Related Conversation Navigation | Navigate from a message to its identifiable conversation. |
| FCT-1460 | Related Correspondent Navigation | Explore communications associated with identifiable correspondents. |
| FCT-1461 | Related Category Navigation | Explore categories associated with selected elements. |
| FCT-1462 | Related Attachment Navigation | Explore accessible attachments associated with selected messages. |
| FCT-1463 | Related Classification Navigation | Explore classification decisions associated with selected messages. |
| FCT-1464 | Related Rule Navigation | Explore identifiable rules associated with classification decisions. |
| FCT-1465 | Related Operation Navigation | Explore historical operations associated with selected elements. |
| FCT-1466 | Similar Element Exploration | Explore elements presenting relevant similarities. |
| FCT-1467 | Contextual Relationship Identification | Identify relationships supported by available authorized information. |
| FCT-1468 | Inferred Relationship Qualification | Distinguish inferred relationships from established relationships. |
| FCT-1469 | Relationship Justification Presentation | Present available evidence supporting identified relationships. |
| FCT-1470 | Relational Navigation Context Preservation | Preserve relevant navigation context during relational exploration. |
| FCT-1471 | Relational Access Authorization Enforcement | Verify applicable information access restrictions during relational navigation. |

#### 4.13.11. Local and Remote Search

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1472 | Local Inventory Search | Search information available within authorized local inventories. |
| FCT-1473 | Remote Mailbox Search | Search information through supported mailbox provider capabilities. |
| FCT-1474 | Hybrid Information Source Search | Combine compatible local and remote search results. |
| FCT-1475 | Offline Search | Search locally available information without a remote connection. |
| FCT-1476 | Search Source Selection | Enable selection of compatible information sources. |
| FCT-1477 | Search Source Availability Verification | Determine whether intended information sources are accessible. |
| FCT-1478 | Search Source Capability Verification | Identify criteria supported by available information sources. |
| FCT-1479 | Provider Search Translation | Translate compatible search criteria into supported provider search mechanisms. |
| FCT-1480 | Cross-Source Result Reconciliation | Reconcile compatible results originating from different sources. |
| FCT-1481 | Duplicate Search Result Prevention | Prevent unintended duplication of identical elements across information sources. |
| FCT-1482 | Local and Remote Divergence Identification | Identify relevant discrepancies between local and remote information. |
| FCT-1483 | Search Result Source Identification | Identify the information sources contributing to search results. |
| FCT-1484 | Local Search Freshness Presentation | Identify the reference date of locally searched information. |
| FCT-1485 | Remote Search Limitation Presentation | Explain provider restrictions, connection failures and unsupported criteria. |

#### 4.13.12. Indexing and Information Refresh

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1486 | Selective Information Indexing | Index only information covered by applicable authorizations. |
| FCT-1487 | Search Index Creation | Create appropriate indexes for supported search capabilities. |
| FCT-1488 | Incremental Index Refresh | Preferentially update indexes using newly available or modified information. |
| FCT-1489 | Obsolete Index Entry Removal | Remove index entries that no longer correspond to eligible information. |
| FCT-1490 | Index Coverage Evaluation | Determine the scope of information represented by an index. |
| FCT-1491 | Index Freshness Evaluation | Determine whether indexed information remains sufficiently current. |
| FCT-1492 | Index Inconsistency Detection | Identify discrepancies affecting search index reliability. |
| FCT-1493 | Index Reconstruction | Reconstruct an index when necessary and authorized. |
| FCT-1494 | Index Removal | Enable authorized removal of search indexes. |
| FCT-1495 | Index Authorization Reassessment | Reassess indexed information following relevant authorization changes. |
| FCT-1496 | Derived Information Protection | Apply confidentiality restrictions to indexed and derived information. |
| FCT-1497 | Semantic Representation Protection | Protect semantic representations according to applicable information processing requirements. |
| FCT-1498 | Index Storage Monitoring | Monitor storage occupied by search indexes. |
| FCT-1499 | Index Resource Limitation | Respect applicable resource and storage limits during indexing. |
| FCT-1500 | Index Status Presentation | Present relevant index availability, completeness and freshness information. |

#### 4.13.13. Information Preservation During Searches

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1501 | Read-Only Search Execution | Perform searches without unintended remote mailbox modifications. |
| FCT-1502 | Message Read Status Preservation | Preserve message read status during searches and read-only exploration. |
| FCT-1503 | Classification Association Preservation | Preserve existing classification associations during searches. |
| FCT-1504 | Category Structure Preservation | Preserve remote organizational structures during exploration. |
| FCT-1505 | Message Content Preservation | Prevent unintended message content modifications during search activities. |
| FCT-1506 | Attachment Content Preservation | Prevent unintended attachment modifications during searches. |
| FCT-1507 | Safe HTML Consultation | Apply appropriate protections when consulting HTML message content. |
| FCT-1508 | Unauthorized External Resource Loading Prevention | Prevent unauthorized loading of external resources during consultation. |
| FCT-1509 | Active Content Execution Prevention | Prevent untrusted message and attachment content from being executed. |
| FCT-1510 | Search Data Transmission Control | Apply applicable authorizations to information transmitted by search mechanisms. |
| FCT-1511 | Search and Modification Separation | Keep information retrieval distinct from mailbox modification operations. |
| FCT-1512 | Unintended Search Side Effect Prevention | Prevent search mechanisms from introducing unauthorized remote side effects. |

#### 4.13.14. Search Result Reuse

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1513 | Search Result Selection | Enable selection of individual or multiple search results. |
| FCT-1514 | Search Population Definition | Define a processing scope using selected search results. |
| FCT-1515 | Targeted Audit Preparation | Reuse selected search results as an audit scope. |
| FCT-1516 | Targeted Classification Preparation | Reuse selected search results as a classification scope. |
| FCT-1517 | Targeted Simulation Preparation | Reuse selected search results as a simulation scope. |
| FCT-1518 | Rule Creation Assistance | Reuse relevant search criteria when preparing classification or processing rules. |
| FCT-1519 | Search Result Export Preparation | Prepare authorized exports of selected search results. |
| FCT-1520 | Targeted Reorganization Preparation | Reuse selected search results when preparing reorganization operations. |
| FCT-1521 | Search Population Reference Preservation | Preserve identifiable search scope information for subsequent processing. |
| FCT-1522 | Search Population Validity Reassessment | Reassess search-derived processing populations when relevant conditions change. |
| FCT-1523 | Search Result Processing Authorization Enforcement | Apply domain-specific protections before subsequent processing. |
| FCT-1524 | Search Result and Execution Separation | Prevent search result selection from independently authorizing execution. |

#### 4.13.15. Result Qualification and Coverage

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1525 | Search Scope Presentation | Identify accounts, element types and information sources covered by a search. |
| FCT-1526 | Search Criteria Presentation | Identify criteria effectively applied during search execution. |
| FCT-1527 | Search Coverage Presentation | Identify the information population effectively explored. |
| FCT-1528 | Incomplete Inventory Warning | Inform users when incomplete inventory information limits search coverage. |
| FCT-1529 | Outdated Information Warning | Inform users when searched information may be obsolete. |
| FCT-1530 | Excluded Information Identification | Identify relevant information excluded from the search scope. |
| FCT-1531 | Authorization Limitation Presentation | Explain how insufficient authorizations restrict search coverage. |
| FCT-1532 | Unsupported Criteria Presentation | Identify search criteria that could not be applied. |
| FCT-1533 | Semantic Match Qualification | Distinguish potential semantic matches from established exact matches. |
| FCT-1534 | Search Uncertainty Presentation | Present relevant uncertainties affecting search results. |
| FCT-1535 | Partial Search Result Identification | Identify results originating from partially completed searches. |
| FCT-1536 | Search Failure Identification | Distinguish technical search failures from successful searches without matches. |
| FCT-1537 | Empty Search Result Presentation | Explain that no matching elements were found within the effectively explored scope. |
| FCT-1538 | Search Result Completeness Qualification | Qualify search completeness according to available information and processing conditions. |
| FCT-1539 | Unsupported Absence Conclusion Prevention | Prevent absence of search results from being presented as proof that the requested information does not exist. |

#### 4.13.16. Fundamental Functional Orientations

The following fourteen orientations govern search
and exploration capabilities.

| ID | Orientation |
| --- | --- |
| SRC-O01 | Multiple complementary search modes. |
| SRC-O02 | Advanced multi-criteria search. |
| SRC-O03 | Natural language search with verifiable interpretation. |
| SRC-O04 | Cross-domain search across multiple element types. |
| SRC-O05 | Attachment search using multiple authorized analysis depths. |
| SRC-O06 | Multidimensional exploration. |
| SRC-O07 | Saved searches and dynamic views. |
| SRC-O08 | Customizable result ordering. |
| SRC-O09 | Contextual and relational navigation. |
| SRC-O10 | Local, remote and hybrid search. |
| SRC-O11 | Selective and refreshable indexing. |
| SRC-O12 | Non-intrusive search without unintended remote modifications. |
| SRC-O13 | Search result reuse by other functional domains. |
| SRC-O14 | Transparency concerning search coverage, relevance and limitations. |

#### 4.13.17. Complementary Search Modes

MAYOMABO distinguishes six principal search modes.

| ID | Mode | Description |
| --- | --- | --- |
| SRC-M01 | Textual | Search using words or expressions. |
| SRC-M02 | Structured | Search using explicitly defined criteria. |
| SRC-M03 | Semantic | Search according to the meaning of information. |
| SRC-M04 | Hybrid | Combine complementary search methods. |
| SRC-M05 | Natural Language | Interpret freely formulated search requests. |
| SRC-M06 | Similarity | Identify elements sharing relevant characteristics. |

These modes may be combined whenever compatible.

##### Search Mode Independence

Textual and structured search must remain usable
without artificial intelligence.

Artificial intelligence may provide additional
search capabilities but must not constitute
a mandatory dependency for fundamental search
operations.

##### Search Mode and Information Source Distinction

Search modes describe how information is searched.

Information sources describe where the searched
information originates.

For example, a structured search may operate
against:

- A local inventory.
- A remote mailbox.
- A combination of both sources.

Hybrid search methods and hybrid information
sources constitute distinct functional concepts.

#### 4.13.18. Advanced Multi-Criteria Search

Users must be capable of constructing advanced
searches without requiring knowledge of a
technical query language.

Search criteria may include:

- Sender.
- Recipient.
- Correspondent domain.
- Message subject.
- Authorized message content.
- Date or period.
- Category.
- Classification dimension.
- Message status.
- Attachment presence.
- Attachment characteristics.
- Message size.
- Account.

##### Illustrative Search

| Criterion | Value |
| --- | --- |
| Sender Domain | amazon.fr |
| Subject | Invoice |
| Start Date | 2026-01-01 |
| End Date | 2026-12-31 |
| Attachment Presence | Required |

This example represents a fictional search
configuration.

It does not constitute a real mailbox query.

##### Logical Search Conditions

Search conditions must support:

- Logical AND.
- Logical OR.
- Logical NOT.
- Exclusions.
- Nested condition groups.

An illustrative logical expression is:

    Sender Domain = amazon.fr
    AND
    (
        Subject Contains "Invoice"
        OR
        Category = Invoices
    )
    AND
    Attachment Present = True

This expression describes functional search
semantics rather than a definitive query syntax.

##### Missing Information

Missing or inaccessible information must not
automatically be interpreted as evidence that
a condition is false.

Search results must account for unavailable
information and unsupported criteria.

Applicable condition evaluation principles
must remain consistent with the fundamental
business rules.

#### 4.13.19. Natural Language Search

Users must be capable of expressing search
requests without manually constructing every
search condition.

##### Illustrative Requests

| User Request | Potential Interpretation |
| --- | --- |
| Find my computer hardware invoices from this year. | Document type, computing topic and current year. |
| Which organizations am I still waiting to respond to? | Pending actions, correspondents and communication context. |
| Find correspondence concerning my application to a company. | Identified organization and application context. |
| Find messages similar to this newsletter. | Similarity search using a reference message. |

These examples represent possible interpretations.

They do not establish that the requested
information exists or can be reliably retrieved.

##### Verifiable Interpretation

MAYOMABO must enable users to inspect and
correct interpreted search criteria.

The application must identify significant
ambiguities affecting search interpretation.

An ambiguous request must not be silently
translated into an excessively restrictive
search.

When necessary, MAYOMABO may:

- Request clarification.
- Present alternative interpretations.
- Identify uncertain criteria.
- Present a broader search with explicit limitations.

##### Authorization Boundaries

Natural language requests must not independently
authorize:

- Additional information access.
- Message body analysis.
- Attachment analysis.
- External information transmission.
- Remote mailbox modifications.

Interpreting a request must remain distinct
from authorizing the processing required
to satisfy it.

#### 4.13.20. Searchable Element Types

Search capabilities must extend beyond electronic
messages.

Twelve principal searchable element types
are distinguished.

| ID | Element Type |
| --- | --- |
| SRC-T01 | Messages |
| SRC-T02 | Conversations |
| SRC-T03 | Attachments |
| SRC-T04 | Correspondents |
| SRC-T05 | Categories |
| SRC-T06 | Architectures |
| SRC-T07 | Rules |
| SRC-T08 | Classifications |
| SRC-T09 | Operations and Events |
| SRC-T10 | Simulations and Plans |
| SRC-T11 | Reports |
| SRC-T12 | Authorizations |

A global search may cover multiple element
types simultaneously.

##### Cross-Domain Responsibilities

Each functional domain remains responsible for
the information it produces and manages.

DOM-13 provides shared search and exploration
capabilities.

It must not unnecessarily duplicate domain-specific
information storage or management mechanisms.

##### Searchable Information Restrictions

The existence of a searchable element does not
independently authorize access to all information
associated with that element.

Search results must remain restricted to
authorized information.

Authentication secrets must never become
searchable application content.

#### 4.13.21. Attachment Search Depths

MAYOMABO distinguishes four attachment search
depths.

| ID | Depth | Information Used |
| --- | --- | --- |
| SRC-P01 | Structural | Attachment presence and count. |
| SRC-P02 | Descriptive | Names, extensions, formats and sizes. |
| SRC-P03 | Textual | Text extracted from compatible documents. |
| SRC-P04 | Enriched | Semantic analysis, optical character recognition and other compatible analyses. |

These depths describe the information exploited
during attachment searches.

They do not independently grant access or
processing authorizations.

##### Attachment Analysis Requirements

SRC-P03 and SRC-P04 require appropriate
authorizations.

Applicable requirements may include:

- Attachment content access authorization.
- Attachment analysis authorization.
- Local retention authorization.
- External transmission authorization.
- Resource consumption restrictions.

Authorization to inspect attachment metadata
must not automatically authorize attachment
content analysis.

##### Compatibility and Coverage

Attachment content search depends on:

- Available attachment information.
- Supported document formats.
- Available analysis mechanisms.
- Document accessibility.
- Applicable authorizations.
- Resource availability.

Unsupported, inaccessible or unanalyzed
attachments must remain identifiable as
limitations affecting search coverage.

##### Safe Attachment Processing

Searching attachments must not cause:

- Attachment execution.
- Macro execution.
- Unauthorized external resource loading.
- Unauthorized external transmission.
- Unintended mailbox modifications.

Extracted and derived information must remain
subject to applicable confidentiality and
retention requirements.

#### 4.13.22. Multidimensional Exploration

Users must be capable of exploring their
mailboxes without necessarily formulating
an initial search request.

Exploration may combine:

- Thematic dimensions.
- Functional dimensions.
- Operational dimensions.
- Contextual dimensions.
- Temporal criteria.
- User-defined dimensions.

##### Illustrative Exploration

Selected category: Digital.

| Indicator | Value |
| --- | ---: |
| Unique Messages | 2,400 |
| Unread Messages | 184 |
| Messages With Attachments | 312 |
| Distinct Correspondents | 86 |
| Pending Actions | 12 |

Illustrative functional distribution:

| Functional Category | Associations |
| --- | ---: |
| Documents | 480 |
| Transactions | 620 |
| Notifications | 890 |
| Promotions | 310 |
| Newsletters | 240 |

These values are fictional.

Functional categories may overlap.

Their association counts must not automatically
be interpreted as distinct message counts.

##### Progressive Exploration

Users may progressively refine the selected
population by combining additional criteria.

For example:

    Digital
        AND Documents
        AND Received During the Current Year
        AND Attachment Present

The resulting population may subsequently
be explored using additional criteria.

Applicable statistical indicators must reuse
the calculation and qualification mechanisms
defined within DOM-12.

#### 4.13.23. Saved Searches and Dynamic Views

Frequently used searches must be reusable.

##### Illustrative Saved Searches

| Saved Search | Criteria |
| --- | --- |
| Current Year Invoices | Documents / Invoices and current year. |
| Pending Applications | Education and Career and awaiting response. |
| Recent Administrative Documents | Administration, Documents and last 30 days. |
| Messages Requiring Review | Uncertain classifications. |
| Recent Automated Activity | Automated operations and last 7 days. |

These searches are illustrative.

They do not impose predefined user preferences.

##### Relative Search Criteria

Saved searches may contain relative criteria
whose effective values evolve over time.

For example, a search using the last 30 days
must be capable of calculating the relevant
period when executed again.

The effective search scope must remain
identifiable.

##### Dynamic View Definition

A dynamic view represents a population of
elements matching preserved criteria.

Its membership may evolve as the underlying
information changes.

A dynamic view does not necessarily require
the creation of a remote category or the
modification of remote message associations.

##### Remote Category and Dynamic View Comparison

| Characteristic | Remote Category | Dynamic View |
| --- | --- | --- |
| Membership | Persisted remote associations. | Calculated according to preserved criteria. |
| Membership Update | May require remote modification. | May be calculated without remote modification. |
| Provider Dependency | Depends on provider organization capabilities. | May operate using authorized local information. |
| Removal | May affect remote organizational information. | Removes the view definition without inherently modifying matching messages. |

##### Illustrative Membership

Remote category:

- Message A.
- Message B.
- Message C.

Dynamic view:

- Message A.
- Message C.
- Message D.

The two populations may differ because they
represent different organizational concepts.

##### Dynamic View Boundaries

Creating, modifying or removing a dynamic
view must not independently:

- Create a remote category.
- Add remote classification associations.
- Remove remote classification associations.
- Move messages.
- Modify message statuses.

Dynamic views may reduce the need to create
additional remote categories.

Their use must remain optional.

#### 4.13.24. Search Result Ordering and Relevance

Users must be capable of selecting how search
results are ordered.

| Ordering Mode | Description |
| --- | --- |
| Chronological | Ascending or descending date order. |
| Relevance | Estimated correspondence with search criteria. |
| Alphabetical | Ordering according to applicable textual properties. |
| Importance | Ordering according to configured importance criteria. |
| Reliability | Ordering according to available result qualifications. |
| Size | Ordering according to message or attachment size. |
| Custom | Combination of compatible ordering criteria. |

Available ordering modes may depend on the
searched element type and accessible information.

##### Relevance and Classification Quality

Search relevance must remain distinct from:

- Classification reliability.
- Classification correctness.
- Message importance.
- Operational priority.

A message may be highly relevant to a search
while having been incorrectly classified.

Similarly, a correctly classified message
may have little relevance to a particular
search request.

##### Result Qualification

Search relevance assessments must not be
presented as verified facts when they rely
on uncertain interpretations.

Unavailable ordering information must not
be silently assigned arbitrary values.

The definitive relevance algorithms remain
subject to subsequent specification.

#### 4.13.25. Contextual and Relational Navigation

MAYOMABO must enable users to navigate between
elements presenting identifiable relationships.

##### Illustrative Navigation Around an Invoice

A selected invoice may provide access to:

- The associated conversation.
- Communications with the supplier.
- Related orders.
- Associated attachments.
- Similar documents.
- Classification decisions.
- Rules contributing to its classification.
- Historical modifications affecting the message.

These relationships may originate from different
functional domains.

##### Relationship Qualification

MAYOMABO must distinguish:

- Explicitly established relationships.
- Relationships supported by available evidence.
- Inferred or potential relationships.
- Relationships that cannot be established.

For example, two messages belonging to the
same provider conversation may have an
explicitly established relationship.

Two documents containing similar information
may have only an inferred relationship.

Similarity must not independently establish
that two elements concern the same transaction
or event.

##### Relational Navigation Boundaries

Navigation must remain subject to applicable
information access authorizations.

Access to one element must not automatically
grant access to every related element.

#### 4.13.26. Local, Remote and Hybrid Search

MAYOMABO must support complementary information
sources.

| Source | Advantages | Limitations |
| --- | --- | --- |
| Local Inventory | Responsiveness and control over retained information. | May be incomplete or outdated. |
| Remote Mailbox | Access to information currently available through the provider. | Depends on connectivity, permissions and provider capabilities. |
| Hybrid Sources | Complementary exploitation of local and remote information. | Requires discrepancy and duplicate management. |

##### Local Search

Local search may remain available without
an internet connection.

Its capabilities depend on:

- Locally available information.
- Inventory completeness.
- Information freshness.
- Applicable authorizations.
- Available local search mechanisms.

Offline search must not be presented as a
complete search of the current remote mailbox
unless that completeness can be established.

##### Remote Search

Remote search must use supported and authorized
provider capabilities.

Provider search restrictions must remain
identifiable.

Unsupported criteria must not be silently
discarded.

##### Hybrid Search

Hybrid search may combine local and remote
information.

MAYOMABO must account for:

- Duplicate representations.
- Information freshness differences.
- Missing local information.
- Missing remote information.
- Conflicting information.
- Provider-specific identifiers.

The origin of search results must remain
identifiable.

Local and remote representations of the same
message must not be counted as independent
messages merely because they originate from
different sources.

#### 4.13.27. Indexing and Information Refresh

MAYOMABO may use search indexes to avoid
repeatedly examining the entire information
population.

##### Indexing Principles

Indexing mechanisms must:

- Index only authorized information.
- Preferentially update new or modified information.
- Identify incomplete indexes.
- Identify obsolete indexes.
- Support authorized index reconstruction.
- Support authorized index removal.
- Protect indexed and derived information.
- Respect applicable resource limits.
- Respect applicable storage limits.

##### Derived Information

Search indexes may contain information derived
from original mailbox elements.

Such information may include:

- Extracted text.
- Normalized search terms.
- Searchable metadata.
- Semantic representations.
- Relationships between elements.

Derived information must not automatically
be considered non-sensitive.

Semantic representations must remain subject
to applicable confidentiality, retention and
information processing restrictions.

##### Authorization Changes

When relevant authorizations change, MAYOMABO
must reassess affected search indexes.

Previously indexed information must not remain
accessible solely because it was collected
before an authorization was revoked.

Applicable retention and removal requirements
must remain effective.

##### Indexing Implementation Boundaries

The functional requirements do not impose:

- A specific search engine.
- A specific indexing library.
- A vector database.
- A particular semantic representation.
- A specific indexing architecture.

The selected mechanisms must remain compatible
with applicable performance, security and
resource requirements.

#### 4.13.28. Non-Intrusive Search and Exploration

Search and exploration must not unintentionally
modify the mailbox.

| Action | Expected Behavior |
| --- | --- |
| Search an Unread Message | Preserve its read status. |
| Consult Message Metadata | Preserve existing classifications. |
| Search an Attachment | Prevent execution of its content. |
| Explore a Category | Preserve existing associations. |
| Consult an HTML Message | Prevent unauthorized external resource loading. |
| Perform Semantic Search | Respect information transmission authorizations. |

##### Search and Modification Separation

Information retrieval must remain distinct
from operations that modify:

- Message statuses.
- Classification associations.
- Category structures.
- Remote message locations.
- Message content.
- Attachments.

A subsequent modification must use the
applicable functional execution mechanisms.

##### Provider Side Effects

Provider-specific search and consultation
mechanisms may exhibit different behaviors.

MAYOMABO must identify and prevent unintended
remote side effects whenever possible.

A mechanism that cannot preserve applicable
fundamental protections must not be used
as an unrestricted read-only search mechanism.

#### 4.13.29. Search Result Reuse

Search results may constitute the starting
point of other functional operations.

##### Illustrative Search Population

Search criteria:

- Communication type: Newsletter.
- Reception date: Before 2025.

Illustrative result:

- 1,240 matching messages.

This population may subsequently be used
to prepare:

| Operation | Responsible Domain |
| --- | --- |
| Targeted Audit | DOM-03 |
| Rule Creation | DOM-05 |
| Classification | DOM-06 |
| Simulation | DOM-07 |
| Reorganization | DOM-08 |
| Export | DOM-16 |

The example does not constitute authorization
to perform any of these operations.

##### Processing Scope Preservation

When search results are reused as a processing
scope, MAYOMABO must preserve sufficient
information to identify the intended population.

The application must distinguish:

- A preserved search definition.
- A search result population obtained at a given time.
- A dynamically refreshed population.
- A population selected for a subsequent operation.

These concepts must not be treated as
automatically equivalent.

##### Population Changes

A search population may evolve between initial
search execution and subsequent processing.

Relevant changes must be considered when
evaluating:

- Simulation validity.
- Execution plan validity.
- Authorization scope.
- Quantitative limits.
- Operation dependencies.

A dynamically refreshed search must not
silently extend an authorization granted
for a previously identified population.

##### Execution Boundaries

Search results must not independently authorize
subsequent operations.

All applicable simulation, validation,
authorization and execution requirements
must remain effective.

#### 4.13.30. Search Transparency and Completeness

MAYOMABO must enable users to understand
the scope and limitations of search results.

| Situation | Expected Behavior |
| --- | --- |
| No Matching Results | Indicate that no matches were found within the explored scope. |
| Incomplete Inventory | Identify limitations affecting search coverage. |
| Outdated Information | Present the relevant information reference date. |
| Unanalyzed Attachments | Identify their exclusion from content-based searches. |
| Insufficient Authorizations | Identify restrictions affecting the search. |
| Uncertain Semantic Matches | Present results as potential matches. |
| Technical Failure | Distinguish search failure from absence of matching results. |
| Partially Completed Search | Identify the incomplete nature of returned results. |

##### Search Coverage Information

Relevant search information may include:

- Searched accounts.
- Searched element types.
- Information sources.
- Applied criteria.
- Excluded information.
- Inventory coverage.
- Index coverage.
- Information freshness.
- Unsupported search conditions.
- Processing errors.
- Relevant uncertainties.

##### Empty Results

An empty search result must not automatically
be interpreted as proof that the requested
information does not exist.

It may indicate that:

- No matching information exists within the explored scope.
- Relevant information was inaccessible.
- Search criteria were excessively restrictive.
- The inventory was incomplete.
- Search indexes were outdated.
- Attachment contents were not analyzed.
- A search mechanism failed.

MAYOMABO must communicate the established
result without producing unsupported
conclusions.

##### Completeness and Relevance

Search completeness and search relevance
constitute distinct characteristics.

A search may return highly relevant results
without covering the entire potentially
relevant information population.

Conversely, an exhaustive structured search
may return elements that are only weakly
relevant to the user's underlying objective.

The application must preserve these distinctions.

#### 4.13.31. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-13.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1339 to FCT-1350 | BSN-012, BSN-013, BSN-014, BSN-038, BSN-039 |
| FCT-1351 to FCT-1370 | BSN-012, BSN-013, BSN-014, BSN-015, BSN-039 |
| FCT-1371 to FCT-1383 | BSN-012, BSN-013, BSN-038, BSN-041, BSN-042 |
| FCT-1384 to FCT-1399 | BSN-012, BSN-013, BSN-014, BSN-027, BSN-033 |
| FCT-1400 to FCT-1416 | BSN-013, BSN-022, BSN-024, BSN-025, BSN-026 |
| FCT-1417 to FCT-1430 | BSN-008, BSN-012, BSN-014, BSN-044, BSN-045 |
| FCT-1431 to FCT-1446 | BSN-008, BSN-012, BSN-015, BSN-016, BSN-020, BSN-036 |
| FCT-1447 to FCT-1458 | BSN-002, BSN-012, BSN-015, BSN-039, BSN-041 |
| FCT-1459 to FCT-1471 | BSN-012, BSN-013, BSN-014, BSN-033, BSN-041 |
| FCT-1472 to FCT-1485 | BSN-012, BSN-013, BSN-022, BSN-051, BSN-055 |
| FCT-1486 to FCT-1500 | BSN-012, BSN-016, BSN-022, BSN-024, BSN-025 |
| FCT-1501 to FCT-1512 | BSN-022, BSN-024, BSN-025, BSN-026, BSN-030 |
| FCT-1513 to FCT-1524 | BSN-007, BSN-016, BSN-019, BSN-028, BSN-029, BSN-030 |
| FCT-1525 to FCT-1539 | BSN-012, BSN-013, BSN-027, BSN-034, BSN-041 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](../10-traceability.md) document.

#### 4.13.32. Relationships with Other Functional Domains

Search and exploration constitute a transversal
functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information, provider capabilities and connection status. |
| DOM-02 | Provides inventory information, synchronization references and information availability qualifications. |
| DOM-03 | Provides audit results and accepts search-derived audit populations. |
| DOM-04 | Provides classification architectures, dimensions and category relationships. |
| DOM-05 | Provides searchable rules and accepts search criteria as rule preparation inputs. |
| DOM-06 | Provides classification decisions, reliability qualifications and contextual information. |
| DOM-07 | Provides searchable simulations and accepts search-derived simulation scopes. |
| DOM-08 | Accepts authorized search-derived reorganization scopes. |
| DOM-09 | Provides maintenance events and searchable processing information. |
| DOM-10 | Provides applicable authorizations and supervision restrictions. |
| DOM-11 | Provides historical events, operation references and traceability information. |
| DOM-12 | Provides statistical indicators and complementary drill-down capabilities. |
| DOM-14 | Provides search, exploration and indexing configuration mechanisms. |
| DOM-15 | Establishes applicable confidentiality, information access and safe processing protections. |
| DOM-16 | Provides authorized export and portability capabilities for search-related information. |

DOM-13 must reuse information produced by other
functional domains.

Search mechanisms must not independently
replace domain-specific decision, authorization
or execution mechanisms.

#### 4.13.33. Scope and Implementation Boundaries

The features identified within DOM-13 describe
the overall target scope of search and
exploration.

They do not necessarily belong to the MVP.

The initial release must provide usable
textual and structured search capabilities
based on authorized information.

Advanced semantic search, natural language
interpretation, similarity search and enriched
attachment analysis remain subject to applicable
roadmap priorities.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Search criteria representation.
- Search condition evaluation mechanisms.
- Textual search algorithms.
- Semantic search algorithms.
- Similarity evaluation mechanisms.
- Natural language interpretation mechanisms.
- Relevance evaluation algorithms.
- Result ordering mechanisms.
- Search index representation.
- Index refresh mechanisms.
- Index reconstruction procedures.
- Supported attachment formats.
- Document text extraction mechanisms.
- Optical character recognition mechanisms.
- Semantic representation storage.
- Dynamic view representation.
- Dynamic view refresh policies.
- Local and remote result reconciliation.
- Provider-specific search capabilities.
- Search performance targets.
- Search result presentation mechanisms.

The applicable requirements and constraints are
defined in:

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific search engine, indexing
library, vector database, query language,
artificial intelligence engine or technical
search architecture.

#### 4.13.34. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Search Modes and Engines | FCT-1339 to FCT-1350 | 12 |
| Multi-Criteria Search | FCT-1351 to FCT-1370 | 20 |
| Natural Language Search | FCT-1371 to FCT-1383 | 13 |
| Cross-Domain Search | FCT-1384 to FCT-1399 | 16 |
| Attachment Search | FCT-1400 to FCT-1416 | 17 |
| Multidimensional Exploration | FCT-1417 to FCT-1430 | 14 |
| Saved Searches and Dynamic Views | FCT-1431 to FCT-1446 | 16 |
| Result Ordering and Relevance | FCT-1447 to FCT-1458 | 12 |
| Contextual and Relational Navigation | FCT-1459 to FCT-1471 | 13 |
| Local and Remote Search | FCT-1472 to FCT-1485 | 14 |
| Indexing and Information Refresh | FCT-1486 to FCT-1500 | 15 |
| Information Preservation During Searches | FCT-1501 to FCT-1512 | 12 |
| Search Result Reuse | FCT-1513 to FCT-1524 | 12 |
| Result Qualification and Coverage | FCT-1525 to FCT-1539 | 15 |
| **Total** | **FCT-1339 to FCT-1539** | **201** |

