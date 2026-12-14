# MAYOMABO - MVP and Roadmap

## 1. Prioritization

The validated approach B is a functional MVP that enables actual controlled reorganization of a large Gmail mailbox, not merely a technical demonstration. The minimalist alternative lacked remote modifications and restoration; the extended alternative added AI, automatic maintenance and multiple accounts at excessive initial complexity.

| Priority | Meaning |
| --- | --- |
| M | Must have: essential to the MVP |
| S | Should have: important, if reasonable effort permits, otherwise immediately after MVP |
| C | Could have: desirable if resources permit |
| W | Won't have: excluded from MVP, potentially later |

Evaluate user value, necessity, security, dependencies, complexity and risk. No complex numerical scoring is required. Applicable fundamental protections are mandatory from the introduction of each capability; protections specific to deferred features must be implemented before those features become available.

## 2. MVP boundaries

Local individual application, Gmail only, one active account, Windows and Linux, customizable organization, deterministic classification, fully functional without AI or mandatory paid infrastructure. Autonomy N1 and N2 only. Controlled bulk reorganization centered on labels and associations, without label deletion or trash operations. Maintenance manually triggered, without a permanent background service. Full mail client deferred.

## 3. Must have

| Domain | Selected capabilities |
| --- | --- |
| DOM-01 | Gmail connection, authentication, authorization management, disconnection |
| DOM-02 | Label and metadata inventory, full and differential synchronization |
| DOM-03 | Structural, quantitative and qualitative audit using authorized metadata |
| DOM-04 | Custom architecture, hierarchy, dimensions and category dictionary |
| DOM-05 | Create, edit, validate and activate deterministic rules |
| DOM-06 | Multi-criteria classification, proposals, manual corrections and uncertainty management |
| DOM-07 | Preview modifications, detect conflicts and estimate consequences |
| DOM-08 | Create labels, add and remove associations, batch processing, interruption and resumption |
| DOM-09 | Manually triggered differential refresh and reclassification |
| DOM-10 | Operation validation, authorization management and stopping processing |
| DOM-11 | History, reference states, verification and differential restoration |
| DOM-12 | Dashboard, organization statistics and before/after comparison |
| DOM-13 | Textual metadata search and multi-criteria filters |
| DOM-14 | Essential settings, preferences and resource management |
| DOM-15 | All protections applicable to MVP scope |
| DOM-16 | Export reports, architectures, rules and essential histories |

All 16 domains are represented with deliberately reduced scope.

## 4. Should have

| Capability | Domain |
| --- | --- |
| Authorized message body analysis | Inventory and classification |
| Local AI-assisted classification | Classification |
| Remote AI-assisted classification | Classification |
| Predefined organization templates | Organization |
| Advanced visual rule editor | Rules |
| Import exported architectures and rules | Portability |
| Advanced organization anomaly detection | Audit |
| Controlled label merging and deletion | Organization |
| Controlled message archiving | Execution |
| Customizable reports | Statistics |

The validated initial MVP simplification excludes label deletion; the Should have entry is retained as a deferred candidate, not an authorization to override that boundary.

## 5. Could have

| Capability | Domain |
| --- | --- |
| Compare multiple AI engines | Classification |
| Semantic search | Search |
| Natural language search | Search |
| Attachment analysis | Inventory |
| Fully customizable dashboards | Statistics |
| Rule improvement recommendations | Rules |
| Learning from user corrections | Classification |

## 6. Won't have within MVP

| Capability | Orientation |
| --- | --- |
| Simultaneous multiple accounts | Later version |
| Providers other than Gmail | Later version |
| Scheduled automatic maintenance | Later version |
| Continuous monitoring | Later version |
| N3 and N4 autonomy | Later version |
| Move to trash | Later version |
| Full mail client | Later version |
| Mobile application | Potential evolution |
| Remote hosting | Potential evolution |
| Collaboration | Potential evolution |

Permanent message deletion and emptying trash remain prohibited across all versions under the fundamental business rules.

## 7. Main workflow and acceptance

Connect Gmail and authorize necessary access → inventory messages and labels → audit organization → design custom architecture → configure classification rules → propose associations → simulate consequences → approve operations → execute progressively → verify and restore if necessary.

Acceptance criteria:

- Securely connect one Gmail account.
- Inventory a mailbox containing 25,000 messages.
- Produce an actionable audit.
- Define a custom organizational architecture.
- Classify messages using deterministic rules.
- Simulate reorganization without modifying Gmail.
- Apply explicitly authorized modifications.
- Interrupt and resume a large processing job.
- Verify actual modifications.
- Restore modified associations where possible.
- Export results and operation history.
- Comply with applicable business rules and mandatory requirements.

These criteria have not yet been tested.

## 8. Release roadmap

| Version | Scope | Expected outcome |
| --- | --- | --- |
| v0.1.0 | Gmail authentication, local storage, message and label inventory, synchronization | Read-only application |
| v0.2.0 | Dashboard, statistics, search, diagnosis and custom architecture design | Analysis and design without remote modification |
| v0.3.0 | Deterministic engine, rule editor, classification, corrections and simulation | Fully simulatable reorganization |
| v0.4.0 | Authorizations, Gmail modifications, batches, verification, logging and restoration | Actual controlled reorganization |
| v0.5.0 | Manual maintenance, exports, usability, accessibility, optimization and overall validation | Complete MVP |
| v0.6.x | Content analysis and AI-assisted classification | Post-MVP evolution |
| v0.7.x | Advanced organization, imports, label merging and controlled archiving | Post-MVP evolution |
| v0.8.x | Automated maintenance and progressive autonomy | Post-MVP evolution |
| v0.9.x | Multiple accounts, additional providers and consolidation | Post-MVP evolution |
| v1.0.0 | First stable major release | Stable MAYOMABO |
| v1.x | Advanced search, learning, enriched analysis and optimization | Further evolution |
| v2.x and later | Potential full mail client | Optional long-term evolution |

Post-MVP numbering and scope are indicative and may evolve with feedback and implementation difficulties. Use Semantic Versioning.

## 9. Release gates and status

Before progressing: planned capabilities operational and tested; applicable fundamental protections verified; no known unresolved critical defects; no blocking regressions; documentation current; version identified and reproducible. Do not defer protections until v0.5.0 when the corresponding feature is introduced earlier.

Stage 01.09 validated MoSCoW, approach B, the reduced 16-domain scope and five MVP development versions. Individual FCT, RMB and REQ priorities and release mappings remain pending. Development effort and dates have not been estimated. No technical stack is selected by this roadmap.

Related: [Functional Requirements](05-functional-requirements.md), [Business Rules](06-business-rules.md), [Non-Functional Requirements](07-non-functional-requirements.md), [Constraints and Dependencies](08-constraints-and-dependencies.md), [Traceability](10-traceability.md).
