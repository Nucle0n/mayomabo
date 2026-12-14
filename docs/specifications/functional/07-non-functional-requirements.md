# MAYOMABO - Non-Functional Requirements

## 1. Methodology

Requirements define quality and operating conditions independently of implementation. They should be clear, atomic, justified, measurable, verifiable, realistic, traceable, evolvable and technology-neutral. The 16 families are inspired by ISO/IEC 25010 without claiming conformity. Preserve permanent REQ-F001 and REQ-NF001 identifiers.

| Type | Meaning |
| --- | --- |
| ENF-T01 | Mandatory constraint |
| ENF-T02 | Measurable objective |
| ENF-T03 | Optimization objective |
| ENF-T04 | Conditional requirement |

Types may be combined. Quality levels: ENF-N01 minimum acceptable, ENF-N02 target, ENF-N03 optimal, ENF-N04 critical limit. Measurement scopes: ENF-M01 internal, ENF-M02 external, ENF-M03 overall. Record hardware, runtime, data volume, processing complexity, network, provider limits, AI model, concurrency and initial/cache state. External delays do not excuse inadequate internal handling.

Full requirement records should include ID, family, type, description, rationale, scope, indicator, target, measurement conditions, verification, associated BSN and RMB, priority and status. Individual records and mappings remain pending.

## 2. Reference environments

| Profile | CPU cores | System RAM | Storage | Dedicated GPU |
| --- | --- | --- | --- | --- |
| Minimum | 2 | 4 GB | HDD or SSD | Not required |
| Standard | 4–8 | 8–16 GB | SSD | Optional |
| Advanced | 8+ | 32+ GB | NVMe SSD | Usable |

Deterministic processing and optional remote AI are supported across profiles; local AI depends on available resources. Fundamental capabilities never require a GPU.

| Workload | Messages per account | Categories | User rules |
| --- | ---: | ---: | ---: |
| Light | 5,000 | 25 | 20 |
| Standard | 25,000 | 100 | 100 |
| Large | 100,000 | 500 | 500 |
| Intensive | 500,000 | 2,000 | 2,000 |

These are benchmark references, not usage limits. Test initial inventory, differential updates, bulk classification, search, reorganization, automatic maintenance, multiple accounts, concurrent processing, degraded networks and interruptions.

## 3. Requirement register

### 3.1. ENF-F01 - Performance and responsiveness

| ID | Requirement |
| --- | --- |
| REQ-NF001 | Maintain a responsive interface during large processing jobs. |
| REQ-NF002 | Provide rapid visual feedback after user interaction. |
| REQ-NF003 | Allow local data consultation without systematic remote requests. |
| REQ-NF004 | Prefer differential processing where appropriate. |
| REQ-NF005 | Limit redundant computations, requests and analyses. |
| REQ-NF006 | Measure internal performance separately from external service delays. |

### 3.2. ENF-F02 - Resource efficiency

| ID | Requirement |
| --- | --- |
| REQ-NF007 | Operate without a dedicated GPU for fundamental processing. |
| REQ-NF008 | Adapt memory consumption to available resources. |
| REQ-NF009 | Allow resource limits for intensive processing. |
| REQ-NF010 | Limit resource consumption while idle. |
| REQ-NF011 | Avoid unnecessary duplication of stored data. |
| REQ-NF012 | Control cache and temporary data volume. |
| REQ-NF013 | Optimize the number and volume of network exchanges. |
| REQ-NF014 | Optionally exploit available hardware acceleration. |
| REQ-NF015 | Respect paid service consumption budgets. |
| REQ-NF016 | Adapt or suspend processing when resources become insufficient. |

### 3.3. ENF-F03 - Capacity and scalability

| ID | Requirement |
| --- | --- |
| REQ-NF017 | Support the four validated workload profiles. |
| REQ-NF018 | Avoid loading an entire large mailbox into memory simultaneously. |
| REQ-NF019 | Allow progressive processing of large volumes. |
| REQ-NF020 | Support multiple accounts without disproportionate performance degradation. |
| REQ-NF021 | Control the growth of histories, logs and indexes. |
| REQ-NF022 | Detect and report reached capacity limits. |
| REQ-NF023 | Allow progressive capacity increases without a complete redesign. |

### 3.4. ENF-F04 - Reliability and robustness

| ID | Requirement |
| --- | --- |
| REQ-NF024 | Preserve data integrity during processing. |
| REQ-NF025 | Prevent uncontrolled error propagation between independent processes. |
| REQ-NF026 | Detect inconsistent states and invalid data. |
| REQ-NF027 | Handle unexpected or incomplete external service responses. |
| REQ-NF028 | Prevent undesirable effects of repeated executions. |
| REQ-NF029 | Control concurrent modifications. |
| REQ-NF030 | Prevent uncontrolled loops and repetitions. |
| REQ-NF031 | Preserve previously verified results during interruptions. |
| REQ-NF032 | Maintain a consistent state after failure or enable secure reconciliation. |
| REQ-NF033 | Never present an indeterminate result as verified success. |

### 3.5. ENF-F05 - Availability and resilience

| ID | Requirement |
| --- | --- |
| REQ-NF034 | Maintain compatible local capabilities without Internet connectivity. |
| REQ-NF035 | Handle temporary provider outages. |
| REQ-NF036 | Allow secure resumption of interrupted processing. |
| REQ-NF037 | Durably retain information necessary for resumption. |
| REQ-NF038 | Limit automatic reconnection and retry attempts. |
| REQ-NF039 | Allow degraded operation when some capabilities are unavailable. |
| REQ-NF040 | Isolate account-specific or engine-specific failures as far as possible. |
| REQ-NF041 | Verify security and consistency conditions before resumption. |
| REQ-NF042 | Inform users of unavailable capabilities and their consequences. |

### 3.6. ENF-F06 - Security

| ID | Requirement |
| --- | --- |
| REQ-NF043 | Prefer official provider authentication mechanisms. |
| REQ-NF044 | Secure storage of credentials, access tokens and secrets. |
| REQ-NF045 | Encrypt communications containing sensitive data. |
| REQ-NF046 | Protect locally stored sensitive data. |
| REQ-NF047 | Systematically check authorizations before protected operations. |
| REQ-NF048 | Ensure isolation of accounts and their data. |
| REQ-NF049 | Protect against data and command injection. |
| REQ-NF050 | Protect AI engines against malicious prompt injection. |
| REQ-NF051 | Secure HTML message rendering and attachment handling. |
| REQ-NF052 | Check integrity and validity of imported data. |
| REQ-NF053 | Detect known vulnerabilities in software dependencies. |
| REQ-NF054 | Verify update integrity and origin. |
| REQ-NF055 | Detect and report identifiable security incidents. |
| REQ-NF056 | Fail securely when protection mechanisms fail. |
| REQ-NF057 | Prevent exposure of secrets in ordinary logs, reports and exports. |

### 3.7. ENF-F07 - Privacy and data protection

| ID | Requirement |
| --- | --- |
| REQ-NF058 | Limit collection and storage to data necessary for authorized processing. |
| REQ-NF059 | Apply privacy protections to original and derived data. |
| REQ-NF060 | Ensure no unauthorized optional transmission to third parties. |
| REQ-NF061 | Disable optional external telemetry by default. |
| REQ-NF062 | Allow differentiated retention policies. |
| REQ-NF063 | Allow controlled deletion of local data. |
| REQ-NF064 | Apply privacy policies to caches, indexes and temporary files. |
| REQ-NF065 | Protect backups and reference states containing sensitive data. |
| REQ-NF066 | Allow verification of the nature and destination of external transmissions. |
| REQ-NF067 | Prefer local processing when it meets applicable requirements and preferences. |
| REQ-NF068 | Allow disabling optional privacy-invasive processing without blocking independent fundamental capabilities. |

### 3.8. ENF-F08 - Usability

| ID | Requirement |
| --- | --- |
| REQ-NF069 | Provide a consistent interface across modules. |
| REQ-NF070 | Allow progressive onboarding without advanced technical knowledge. |
| REQ-NF071 | Progressively expose essential, advanced and expert settings. |
| REQ-NF072 | Maintain consistent terminology throughout the application. |
| REQ-NF073 | Make common operations easily accessible. |
| REQ-NF074 | Limit redundant interactions and confirmations. |
| REQ-NF075 | Provide understandable feedback after each significant action. |
| REQ-NF076 | Clearly display progress of long-running processes. |
| REQ-NF077 | Provide understandable and actionable error messages. |
| REQ-NF078 | Prevent handling errors and facilitate their correction. |
| REQ-NF079 | Clearly present consequences of sensitive operations. |
| REQ-NF080 | Allow customization of the working environment. |
| REQ-NF081 | Adapt the interface to supported screen dimensions. |
| REQ-NF082 | Provide contextual help suited to feature complexity. |
| REQ-NF083 | Avoid unnecessary user interruptions and prompts. |

### 3.9. ENF-F09 - Accessibility

| ID | Requirement |
| --- | --- |
| REQ-NF084 | Enable keyboard use of essential capabilities. |
| REQ-NF085 | Ensure logical navigation order. |
| REQ-NF086 | Clearly identify the focused element. |
| REQ-NF087 | Meet applicable contrast requirements. |
| REQ-NF088 | Never convey information exclusively through color. |
| REQ-NF089 | Allow text enlargement without loss of functionality. |
| REQ-NF090 | Ensure compatibility with screen readers. |
| REQ-NF091 | Provide accessible alternatives to charts and visualizations. |
| REQ-NF092 | Provide alternatives to drag-and-drop interactions. |
| REQ-NF093 | Allow reduction of nonessential animations. |
| REQ-NF094 | Provide sufficiently large interaction targets. |
| REQ-NF095 | Limit cognitive overload in information presentation. |
| REQ-NF096 | Avoid unnecessary interaction time constraints. |
| REQ-NF097 | Integrate automated and manual accessibility checks into validation. |

### 3.10. ENF-F10 - Compatibility and interoperability

| ID | Requirement |
| --- | --- |
| REQ-NF098 | Ensure compatibility with officially supported provider interfaces. |
| REQ-NF099 | Limit business model dependence on provider-specific characteristics. |
| REQ-NF100 | Detect incompatibilities before executing affected operations. |
| REQ-NF101 | Preserve data meaning during conversions. |
| REQ-NF102 | Prefer open and documented exchange formats. |
| REQ-NF103 | Ensure faithful export and reimport cycles for formats intended for that purpose. |
| REQ-NF104 | Detect incompatibilities between exchange format versions. |
| REQ-NF105 | Allow progressive integration of new providers and services. |

### 3.11. ENF-F11 - Portability and deployability

| ID | Requirement |
| --- | --- |
| REQ-NF106 | Limit dependence on a particular operating system. |
| REQ-NF107 | Facilitate installation and initial configuration. |
| REQ-NF108 | Enable reproducible installation. |
| REQ-NF109 | Enable migration between environments. |
| REQ-NF110 | Separate application, data and configuration. |
| REQ-NF111 | Preserve data and configuration during updates. |
| REQ-NF112 | Enable recovery after failed updates. |
| REQ-NF113 | Allow uninstallation without remote mailbox modification. |

### 3.12. ENF-F12 - Maintainability and evolvability

| ID | Requirement |
| --- | --- |
| REQ-NF114 | Organize software into components with clearly defined responsibilities. |
| REQ-NF115 | Limit coupling between components. |
| REQ-NF116 | Separate business rules from provider-specific technical details. |
| REQ-NF117 | Allow replacement of AI engines. |
| REQ-NF118 | Centralize common business obligations to avoid duplication. |
| REQ-NF119 | Follow consistent development conventions. |
| REQ-NF120 | Maintain technical documentation consistent with implementation. |
| REQ-NF121 | Trace significant architectural decisions. |
| REQ-NF122 | Control software dependencies and versions. |
| REQ-NF123 | Detect code quality problems through automated checks. |
| REQ-NF124 | Allow controlled evolution of the data model. |
| REQ-NF125 | Prevent regressions during functional evolution. |

### 3.13. ENF-F13 - Testability and verifiability

| ID | Requirement |
| --- | --- |
| REQ-NF126 | Enable independent testing of business components. |
| REQ-NF127 | Enable simulation of external service behavior. |
| REQ-NF128 | Use synthetic or properly anonymized test data. |
| REQ-NF129 | Ensure reproducibility of deterministic tests. |
| REQ-NF130 | Automate regression testing. |
| REQ-NF131 | Enable load and performance testing. |
| REQ-NF132 | Enable failure and recovery testing. |
| REQ-NF133 | Verify fundamental protections using positive and negative scenarios. |
| REQ-NF134 | Ensure traceability between requirements and tests. |
| REQ-NF135 | Integrate automated checks into continuous integration. |

### 3.14. ENF-F14 - Observability and diagnostics

| ID | Requirement |
| --- | --- |
| REQ-NF136 | Produce structured technical logs. |
| REQ-NF137 | Correlate events associated with the same process. |
| REQ-NF138 | Distinguish event severity levels. |
| REQ-NF139 | Measure performance of major processes. |
| REQ-NF140 | Identify internal or external failure origins where possible. |
| REQ-NF141 | Enable diagnosis of interrupted processes. |
| REQ-NF142 | Allow configuration of optional diagnostic detail. |
| REQ-NF143 | Control observability resource consumption. |
| REQ-NF144 | Preserve diagnostic data confidentiality. |

### 3.15. ENF-F15 - Intelligent processing quality

| ID | Requirement |
| --- | --- |
| REQ-NF145 | Evaluate classification engines on reference datasets. |
| REQ-NF146 | Measure precision, recall and coverage separately. |
| REQ-NF147 | Evaluate errors according to potential consequences. |
| REQ-NF148 | Measure result stability under comparable conditions. |
| REQ-NF149 | Detect regressions after engine, model or method changes. |
| REQ-NF150 | Evaluate reliability of abstention mechanisms. |
| REQ-NF151 | Verify structural validity of AI outputs. |
| REQ-NF152 | Enable objective comparison of engines. |
| REQ-NF153 | Jointly evaluate quality, duration and cost. |
| REQ-NF154 | Identify conditions in which results are insufficiently reliable. |
| REQ-NF155 | Document evaluation conditions and limitations. |
| REQ-NF156 | Verify resistance to malicious inputs. |

### 3.16. ENF-F16 - Internationalization and localization

| ID | Requirement |
| --- | --- |
| REQ-NF157 | Separate interface strings from application logic. |
| REQ-NF158 | Allow new languages without major redesign. |
| REQ-NF159 | Support Unicode characters. |
| REQ-NF160 | Adapt date, time, number and currency formats. |
| REQ-NF161 | Handle time zones correctly. |
| REQ-NF162 | Adapt interfaces to translated text length variations. |
| REQ-NF163 | Distinguish interface language from analyzed message language. |
| REQ-NF164 | Preserve user-defined names and categories when changing language. |
| REQ-NF165 | Detect missing translations and provide consistent fallback behavior. |

## 4. Quality targets and acceptance criteria

### Performance (standard hardware, 25,000 messages)

| Indicator | Target | Acceptable |
| --- | --- | --- |
| Visual feedback | 100 ms | 250 ms |
| Local view navigation | 250 ms | 500 ms |
| Simple local search | 500 ms | 2 s |
| Multi-criteria local search | 1 s | 3 s |
| Local dashboard load | 1 s | 3 s |
| Cold start | 3 s | 10 s |
| Progress refresh | 1 s | 3 s |

Use the 95th percentile except cold start, measured separately. Remote inventory and AI timings remain to be established experimentally.

### Resources

Excluding local AI engines and external services: idle RAM ≤ 300 MB; ordinary use ≤ 1 GB; intensive memory use adaptable and capped; idle CPU ≤ 1% on average; active CPU configurable; GPU optional; cache storage capped. Include all components required to run MAYOMABO in memory measurements.

### Reliability and resilience

No unauthorized modifications, application-caused data loss or harmful repeated effects. Test failures, concurrency and integrity. During network outages retain compatible local features; after abrupt termination recover durable state and reconcile uncertain operations; suspend affected operations during provider outages; use only authorized AI alternatives, partial processing or deferral; reduce load or suspend when memory is insufficient; block operations whose guarantees cannot be maintained when storage is full; protect remaining data and recover after database corruption. No arbitrary annual uptime target before deployment is defined.

### Security and privacy

Mandatory acceptance: zero unauthorized operations, protection bypasses, secret leaks, unauthorized cross-account leaks or unencrypted sensitive communications in applicable checks; zero known unresolved critical vulnerabilities before publication. Test authorization bypass, malicious imports, prompt injection and protection failures. Verify absence of unauthorized transmissions, retention compliance and effective deletion within the declared scope. Document backup, physical media and external service limitations. Passing tests does not establish absolute invulnerability.

### Usability and accessibility

Common task success ≥ 90%; SUS ≥ 80/100; zero critical errors caused by interface ambiguity in tests; essential features usable without external documentation. Evaluate representative target users. Target WCAG 2.2 AA, adapted to native components where relevant: normal text contrast ≥ 4.5:1; large text and applicable interactive components ≥ 3:1; text enlargement to 200%; targets ≥ 24 × 24 CSS pixels subject to applicable exceptions; essential keyboard access; no keyboard traps. Evaluate all applicable AA criteria, not just these indicators.

### Compatibility, portability and testing

No silent information loss in conversions or execution of incompatible operations; pass supported-provider contract tests. Gmail first. Prefer modular architecture without prematurely imposing distributed architecture or microservices. Before publication: 100% of applicable fundamental protections covered by tests, 100% of applicable mandatory requirements verified, 100% of blocking tests passed, zero known unresolved critical defects; business code test coverage target ≥ 80%. Code coverage is not equivalent to test quality. Observability must work locally without external telemetry.

### Intelligent processing

Precision of automatically validated ordinary classifications ≥ 95%; high-risk classifications ≥ 99%; zero accepted structurally invalid outputs, AI-caused unauthorized operations or unresolved critical regressions before activation. Use sufficiently large representative samples. No minimum automatic coverage at the expense of reliability. Statistical thresholds alone do not authorize execution. French and English are the initial target languages.

## 5. Cross-cutting trade-offs and status

Security and privacy prevail over performance; reliability over automation; usability must not remove mandatory protections; adapt AI processing or abstain when resources are insufficient; minimize diagnostic data; reject incompatible conversions that compromise integrity; prefer secure degraded operation over inconsistent availability.

All 165 requirements and 16 families were validated in stage 01.07. Numerical design targets remain provisional pending benchmarks and feasibility checks; mandatory protections remain binding. This is a compact translated register, not completed individual requirement records or demonstrated technical compliance. Detailed traceability, individual priorities, test protocols and exhaustive documentary audit remain pending.

Related: [Business Rules](06-business-rules.md), [Constraints and Dependencies](08-constraints-and-dependencies.md), [MVP and Roadmap](09-mvp-and-roadmap.md), [Traceability](10-traceability.md).
