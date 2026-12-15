# MAYOMABO - Constraints and Dependencies

## 1. Constraint register

### Technical

| ID | Constraint |
| --- | --- |
| CTR-001 | Enable progressive integration of multiple mailbox providers. |
| CTR-002 | Keep fundamental operation independent of AI. |
| CTR-003 | Do not require any particular AI provider. |
| CTR-004 | Apply business protections independently of processing engine. |
| CTR-005 | Allow interruption and resumption of large processing jobs. |
| CTR-006 | Support evolution of external interfaces. |
| CTR-007 | Choose technologies with sufficiently mature and maintained ecosystems. |
| CTR-008 | Keep technical choices compatible with a small team or solo developer. |
| CTR-009 | Isolate development, test and production environments. |
| CTR-010 | Do not require real mailbox data for ordinary tests. |

### Hardware

| ID | Constraint |
| --- | --- |
| CTR-011 | Do not require a dedicated GPU for fundamental capabilities. |
| CTR-012 | Account for the minimum 4 GB system RAM configuration. |
| CTR-013 | Optionally exploit additional hardware resources. |
| CTR-014 | Adapt processing to available storage capacity. |
| CTR-015 | Account for local AI hardware limitations. |
| CTR-016 | Manage resources shared with other user applications. |

### Environmental

| ID | Constraint |
| --- | --- |
| CTR-017 | Account for Internet interruptions and quality variations. |
| CTR-018 | Maintain compatible local capabilities offline. |
| CTR-019 | Account for sleep, shutdown and restart. |
| CTR-020 | Account for network restrictions, firewalls, proxies and VPNs. |
| CTR-021 | Account for operating system permission restrictions. |
| CTR-022 | Account for environment changes and system updates. |
| CTR-023 | Account for differences in runtime capabilities. |

### Provider

| ID | Constraint |
| --- | --- |
| CTR-024 | Respect provider API terms of use. |
| CTR-025 | Respect quotas and request rate limits. |
| CTR-026 | Use the least permissive authorizations compatible with capabilities. |
| CTR-027 | Account for third-party application verification and approval procedures. |
| CTR-028 | Handle authorization expiration and revocation. |
| CTR-029 | Account for differences in provider mailbox models. |
| CTR-030 | Anticipate external interface changes, deprecations and removals. |
| CTR-031 | Account for provider retention and automatic deletion policies. |
| CTR-032 | Do not depend on private, undocumented or unauthorized interfaces. |

### Legal and regulatory

| ID | Constraint |
| --- | --- |
| CTR-033 | Identify applicable personal data protection obligations. |
| CTR-034 | Determine legal responsibilities according to distribution and processing modes. |
| CTR-035 | Respect confidentiality of correspondence. |
| CTR-036 | Enable exercise of applicable data subject rights. |
| CTR-037 | Govern potential international data transfers. |
| CTR-038 | Respect licenses of libraries and components. |
| CTR-039 | Respect AI engine and model terms of use. |
| CTR-040 | Provide necessary legal information and privacy policies. |
| CTR-041 | Identify regulatory obligations applicable to AI capabilities. |
| CTR-042 | Verify applicable obligations before public distribution. |

### Economic

| ID | Constraint |
| --- | --- |
| CTR-043 | Prefer free and open technologies where appropriate. |
| CTR-044 | Do not require a paid subscription for fundamental capabilities. |
| CTR-045 | Do not require a paid AI service. |
| CTR-046 | Allow control of optional service expenditure. |
| CTR-047 | Account for potential verification and certification costs. |
| CTR-048 | Limit infrastructure and hosting costs. |
| CTR-049 | Account for long-term maintenance costs. |
| CTR-050 | Anticipate external service price changes. |
| CTR-051 | Avoid economic dependencies that are difficult to reverse. |

## 2. External considerations

The stage 01.08 assessment identified Gmail OAuth scopes `gmail.labels` (non-sensitive), `gmail.metadata`, `gmail.readonly`, `gmail.modify` and `https://mail.google.com/` (restricted). Exclude the full-access scope because it permits permanent deletion. Personal development may qualify for verification exceptions; public distribution may require OAuth verification; restricted data processed through third-party servers may require external security assessment, potentially annually. Local operation does not guarantee exemption. These historical assessments must be rechecked against official provider policies before distribution; they are not a fresh legal or policy verification.

Distinguish personal, professional and public distribution contexts. The GDPR personal or household exemption does not automatically extend to processing by the software publisher. Maintain privacy by design regardless of the applicable legal regime.

## 3. Dependencies

| ID | Dependency | Nature |
| --- | --- | --- |
| DEP-001 | Mail provider API | Essential for remote operations |
| DEP-002 | Provider authentication service | Essential for account connection |
| DEP-003 | Internet connection | Conditional on remote processing |
| DEP-004 | Operating system | Essential |
| DEP-005 | Local storage | Essential |
| DEP-006 | Runtime | Essential |
| DEP-007 | Libraries and frameworks | Depends on technical choices |
| DEP-008 | Local AI engine | Optional and replaceable |
| DEP-009 | Remote AI service | Optional and replaceable |
| DEP-010 | Distribution and update services | Depends on distribution mode |
| DEP-011 | Source control services | Development only |
| DEP-012 | Continuous integration services | Development and validation only |

Optional dependencies must not compromise independent fundamental capabilities.

## 4. Initial risk register

| ID | Risk | Severity | Preventive measure |
| --- | --- | --- | --- |
| RSK-001 | Message loss | Critical | Preservation, controls and verification |
| RSK-002 | Unauthorized modification | Critical | Admissibility checks |
| RSK-003 | Personal data leakage | Critical | Minimization, encryption and isolation |
| RSK-004 | Authorization compromise | Critical | Secure storage and revocation |
| RSK-005 | Malicious instructions in messages | Critical | Data isolation and independent checks |
| RSK-006 | Incorrect classification | High | Evaluation, simulation and abstention |
| RSK-007 | Interrupted migration | High | Logging and secure resumption |
| RSK-008 | Local data corruption | High | Integrity checks and recovery |
| RSK-009 | API modification or removal | High | Isolation of provider integrations |
| RSK-010 | OAuth verification refusal | High | Anticipate Google requirements |
| RSK-011 | Unaffordable certification costs | High | Assessment before distribution |
| RSK-012 | Excessive application complexity | High | Modularity and incremental development |
| RSK-013 | Overambitious MVP | High | Strict prioritization |
| RSK-014 | Project abandonment due to lack of time | High | Progressive usable releases |
| RSK-015 | Excessive resource consumption | Moderate | Limits and adaptation |
| RSK-016 | Dependence on abandoned technology | Moderate | Mature and replaceable technologies |
| RSK-017 | Rising external service costs | Moderate | Local alternatives and budgets |
| RSK-018 | Excessively complex interface | Moderate | Progressive feature presentation |

Severity represents potential consequences, not likelihood. Likelihood and residual severity remain unevaluated. Distinguish project risk IDs RSK-001–018 from operational risk levels RSK-01 through RSK-04, defined in DOM-06; preserve existing identifiers.

## 5. Validated orientations

Gmail first; local, individual, free initial use; Windows and Linux first, macOS possible later; modular extensible architecture without unjustified distribution; prefer open, mature, sustainable technologies without mandatory recurring costs. Local AI preferred where hardware permits; remote AI optional, authorized and compatible with provider policies. Remote infrastructure optional; public distribution conditional on regulatory and economic feasibility. No monetization planned at this stage; project license deferred until before public distribution; commercial exploitation of user data prohibited. Development incremental, complexity proportionate, fundamental protections non-negotiable.

## 6. Status

Stage 01.08 validated 51 constraints, 12 dependencies and 18 risks. Minimum hardware feasibility, certification costs, regulatory applicability and provider eligibility remain to be established. Programming languages, frameworks, database, distribution and containerization remain open. Reassess risks during development.

Related: [Non-Functional Requirements](07-non-functional-requirements.md), [MVP and Roadmap](09-mvp-and-roadmap.md), [Business Rules](06-business-rules.md).
