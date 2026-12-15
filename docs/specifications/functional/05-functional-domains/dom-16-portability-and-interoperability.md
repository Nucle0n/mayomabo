# MAYOMABO - DOM-16 - Portability and Interoperability

[Functional Requirements](../05-functional-requirements.md)

### 4.16. DOM-16 - Portability and Interoperability

#### 4.16.1. Purpose

MAYOMABO must preserve user independence
from mailbox providers, computing environments
and the application itself.

Users must remain capable of preserving,
transferring and reusing the organizational
work performed with MAYOMABO.

The principal objectives of this domain are:

- Preserving functional independence from mailbox providers.
- Identifying provider capabilities and compatibility limitations.
- Separating the business model from provider-specific representations.
- Supporting portability of functional elements.
- Supporting selective and complete exports.
- Favoring open and documented exchange formats.
- Providing controlled and secure imports.
- Identifying and resolving import conflicts.
- Transferring classification architectures between providers.
- Supporting transfers between application installations.
- Managing compatibility between application versions.
- Supporting controlled interoperability with external tools.
- Facilitating progressive integration extensibility.
- Supporting secure sharing and reuse of organizational models.
- Verifying information exchange integrity.
- Preserving user independence and the ability to discontinue application usage.

Portability must not compromise information
integrity, confidentiality, authorization
requirements or fundamental business rules.

#### 4.16.2. Mailbox Provider Adaptation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2019 | Provider-Independent Functional Model | Maintain common functional concepts independently of specific mailbox providers. |
| FCT-2020 | Provider-Specific Adaptation | Support adaptation of common capabilities to provider-specific mechanisms. |
| FCT-2021 | Provider Operation Translation | Translate supported functional operations into compatible provider operations. |
| FCT-2022 | Provider Information Translation | Translate provider-specific information into common business representations. |
| FCT-2023 | Provider Organization Adaptation | Support differences between provider organization mechanisms. |
| FCT-2024 | Provider Synchronization Adaptation | Support provider-specific synchronization mechanisms. |
| FCT-2025 | Provider Authorization Adaptation | Support provider-specific authorization mechanisms and limitations. |
| FCT-2026 | Provider Restoration Adaptation | Account for provider-specific restoration capabilities and restrictions. |
| FCT-2027 | Provider Limitation Identification | Identify limitations affecting supported provider operations. |
| FCT-2028 | Additional Provider Integration | Facilitate progressive integration of additional mailbox providers. |
| FCT-2029 | Provider-Specific Behavior Isolation | Limit unnecessary dependencies between common business capabilities and provider-specific behavior. |
| FCT-2030 | Provider Adaptation Protection Enforcement | Preserve applicable fundamental protections during provider adaptation. |

#### 4.16.3. Capability and Compatibility Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2031 | Provider Capability Identification | Identify available functional capabilities for supported providers. |
| FCT-2032 | Provider Organization Capability Evaluation | Evaluate supported organization mechanisms. |
| FCT-2033 | Multiple Classification Compatibility Evaluation | Evaluate support for multiple classification associations. |
| FCT-2034 | Hierarchical Organization Compatibility Evaluation | Evaluate support for hierarchical organizational structures. |
| FCT-2035 | Archiving Compatibility Evaluation | Evaluate provider-specific archiving capabilities. |
| FCT-2036 | Conversation Compatibility Evaluation | Evaluate provider-specific conversation grouping capabilities. |
| FCT-2037 | Synchronization Compatibility Evaluation | Evaluate supported synchronization mechanisms. |
| FCT-2038 | Native Rule Compatibility Evaluation | Evaluate provider-supported rule conditions and actions. |
| FCT-2039 | Restoration Compatibility Evaluation | Evaluate available restoration mechanisms and limitations. |
| FCT-2040 | Authorization Compatibility Evaluation | Evaluate provider authorization capabilities and granularity. |
| FCT-2041 | Native Compatibility Qualification | Identify capabilities directly supported by the target environment. |
| FCT-2042 | Adapted Compatibility Qualification | Identify capabilities achievable through equivalent mechanisms. |
| FCT-2043 | Partial Compatibility Qualification | Identify capabilities that cannot be reproduced completely. |
| FCT-2044 | Local-Only Compatibility Qualification | Identify capabilities available exclusively within MAYOMABO. |
| FCT-2045 | Unavailable Capability Qualification | Identify capabilities unavailable within the target environment. |
| FCT-2046 | Unevaluated Compatibility Identification | Distinguish unevaluated compatibility from confirmed incompatibility. |
| FCT-2047 | Compatibility Limitation Presentation | Explain relevant functional differences and limitations. |
| FCT-2048 | Silent Compatibility Degradation Prevention | Prevent undisclosed information loss or protection degradation during adaptation. |
| FCT-2049 | Compatibility Reassessment | Reassess compatibility following relevant environmental or capability changes. |

#### 4.16.4. Business Model Independence

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2050 | Logical Category Independence | Maintain logical categories independently of provider-specific representations. |
| FCT-2051 | Internal Identifier Independence | Distinguish internal identifiers from provider-assigned identifiers. |
| FCT-2052 | Provider Representation Association | Associate logical elements with compatible provider representations. |
| FCT-2053 | Local Representation Support | Preserve logical elements that cannot be represented remotely. |
| FCT-2054 | Logical Definition Preservation | Preserve category definitions independently of provider representation changes. |
| FCT-2055 | Logical Relationship Preservation | Preserve applicable relationships between organizational elements. |
| FCT-2056 | Provider Identifier Mapping | Maintain applicable relationships between internal and provider-specific identifiers. |
| FCT-2057 | Provider Representation Reassessment | Reassess representation mappings when relevant provider conditions change. |
| FCT-2058 | Cross-Environment Rule Independence | Preserve provider-independent rule definitions where possible. |
| FCT-2059 | Cross-Environment History Consistency | Preserve historical references independently of provider-specific representation changes. |
| FCT-2060 | Logical and Remote State Separation | Distinguish logical organizational information from effective remote states. |

#### 4.16.5. Functional Element Portability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2061 | Classification Architecture Portability | Support transfer and reuse of classification architectures. |
| FCT-2062 | Category and Dictionary Portability | Support transfer and reuse of categories and classification dictionaries. |
| FCT-2063 | Rule Portability | Support transfer and reuse of rules and rule sets. |
| FCT-2064 | Classification Association Portability | Support transfer of eligible classifications and associations. |
| FCT-2065 | Configuration Portability | Support transfer and reuse of preferences and configurations. |
| FCT-2066 | Configuration Profile Portability | Support transfer and reuse of configuration profiles. |
| FCT-2067 | Maintenance Policy Portability | Support transfer and reuse of maintenance policy definitions. |
| FCT-2068 | Saved Search Portability | Support transfer and reuse of saved search definitions. |
| FCT-2069 | Dynamic View Portability | Support transfer and reuse of dynamic view definitions. |
| FCT-2070 | Inventory Portability | Support transfer of eligible inventory information. |
| FCT-2071 | Statistics Portability | Support transfer of eligible statistical information. |
| FCT-2072 | Report Portability | Support transfer and consultation of generated reports. |
| FCT-2073 | History Portability | Support transfer of eligible logs and historical information. |
| FCT-2074 | Reference State Portability | Support transfer of eligible reference states. |
| FCT-2075 | Restoration Information Portability | Support transfer of eligible restoration information. |
| FCT-2076 | Classification Reference Portability | Support transfer of eligible classification reference information. |
| FCT-2077 | User Correction Portability | Support transfer of eligible user classification corrections. |
| FCT-2078 | Simulation Portability | Support transfer and consultation of simulation information. |
| FCT-2079 | Execution Plan Portability | Support transfer and consultation of execution plan definitions. |
| FCT-2080 | Portable Element Dependency Preservation | Preserve information concerning dependencies between transferred elements. |
| FCT-2081 | Portable Element Applicability Evaluation | Evaluate whether transferred elements remain applicable in their target environment. |
| FCT-2082 | Portable Element Limitation Presentation | Explain limitations affecting reuse of transferred elements. |

#### 4.16.6. Data Export

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2083 | Individual Element Export | Export selected individual functional elements. |
| FCT-2084 | Element Family Export | Export selected families of functional elements. |
| FCT-2085 | Account Environment Export | Export eligible information associated with a selected account. |
| FCT-2086 | Complete Application Environment Export | Export eligible information associated with the complete MAYOMABO environment. |
| FCT-2087 | Selective Export Configuration | Enable selection of information categories included in an export. |
| FCT-2088 | Export Scope Preview | Present the intended information scope before export. |
| FCT-2089 | Export Dependency Identification | Identify dependencies relevant to selected exported elements. |
| FCT-2090 | Export Authorization Verification | Verify applicable information export authorizations. |
| FCT-2091 | Sensitive Export Information Identification | Identify potentially sensitive information included in an export. |
| FCT-2092 | Authentication Secret Export Prevention | Exclude authentication secrets from functional environment exports. |
| FCT-2093 | Locally Retained Message Export | Support export of locally available message content when authorized. |
| FCT-2094 | Locally Retained Attachment Export | Support export of locally available attachments when authorized. |
| FCT-2095 | Export Information Minimization | Restrict exported information to the selected and authorized scope. |
| FCT-2096 | Export Destination Selection | Enable selection of supported export destinations. |
| FCT-2097 | Export Progress Presentation | Present progress information for significant export operations. |
| FCT-2098 | Export Result Verification | Verify applicable export completion and integrity conditions. |
| FCT-2099 | Export Failure Reporting | Identify failed, incomplete or interrupted exports. |
| FCT-2100 | Export Exclusion Reporting | Identify information excluded from the generated export. |
| FCT-2101 | Export Limitation Presentation | Explain relevant limitations affecting exported information. |
| FCT-2102 | Application Export and Mailbox Backup Separation | Distinguish application environment exports from complete remote mailbox backups. |

#### 4.16.7. Exchange Formats

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2103 | Open Exchange Format Support | Favor supported open and independently usable exchange formats. |
| FCT-2104 | Documented Exchange Format Support | Provide documentation for supported exchange formats. |
| FCT-2105 | Structured Information Export | Support structured representations of eligible functional information. |
| FCT-2106 | Tabular Information Export | Support tabular representations of eligible information. |
| FCT-2107 | Human-Readable Information Export | Support human-readable representations of eligible information. |
| FCT-2108 | Reimportable Information Export | Support formats suitable for faithful reimport of eligible information. |
| FCT-2109 | Message Exchange Format Support | Support appropriate message exchange formats where applicable. |
| FCT-2110 | Multiple File Export Packaging | Support packaging of related exchange files. |
| FCT-2111 | Exchange Format Version Identification | Identify the version of supported exchange formats. |
| FCT-2112 | Exchange Format Capability Presentation | Explain capabilities and limitations of supported formats. |
| FCT-2113 | Exchange Format Conversion | Support controlled conversion between compatible representations. |
| FCT-2114 | Exchange Format Information Loss Identification | Identify information that cannot be faithfully represented in a selected format. |

#### 4.16.8. Controlled Import

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2115 | Import Source Selection | Enable selection of information sources intended for import. |
| FCT-2116 | Import Element Selection | Enable selection of eligible elements within an import source. |
| FCT-2117 | Import Format Verification | Verify whether imported information uses a supported format. |
| FCT-2118 | Import Structure Verification | Verify applicable structural requirements of imported information. |
| FCT-2119 | Import Integrity Verification | Verify available integrity information before integration. |
| FCT-2120 | Import Version Identification | Identify the format and application versions associated with imported information. |
| FCT-2121 | Import Provenance Identification | Identify available information concerning import provenance. |
| FCT-2122 | Import Compatibility Evaluation | Evaluate compatibility with the target environment. |
| FCT-2123 | Import Dependency Identification | Identify dependencies associated with imported elements. |
| FCT-2124 | Missing Import Dependency Detection | Identify dependencies unavailable within the target environment. |
| FCT-2125 | Import Conflict Detection | Identify conflicts between imported and existing elements. |
| FCT-2126 | Import Consequence Preview | Present foreseeable consequences of the intended import. |
| FCT-2127 | Import Validation | Require applicable validation before integration. |
| FCT-2128 | Import Authorization Verification | Verify applicable authorizations before integration. |
| FCT-2129 | Controlled Information Integration | Integrate validated information according to applicable restrictions. |
| FCT-2130 | Import Result Verification | Verify applicable results following integration. |
| FCT-2131 | Untrusted Import Content Handling | Treat imported information as potentially untrusted content. |
| FCT-2132 | Imported Rule Automatic Activation Prevention | Prevent imported rules from activating automatically without required controls. |
| FCT-2133 | Imported Authorization Escalation Prevention | Prevent imported information from independently granting permissions. |
| FCT-2134 | Imported Operation Automatic Execution Prevention | Prevent imported information from independently triggering remote modifications. |
| FCT-2135 | Import Failure Handling | Handle failed or interrupted imports without compromising applicable protections. |
| FCT-2136 | Import Result Reporting | Present integrated, excluded, incompatible and failed elements. |

#### 4.16.9. Import Conflict Resolution

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2137 | Import Element Identity Evaluation | Evaluate relationships between imported and existing elements. |
| FCT-2138 | Import Element Definition Comparison | Compare relevant definitions of potentially corresponding elements. |
| FCT-2139 | Import Element Version Comparison | Compare relevant versions of imported and existing elements. |
| FCT-2140 | Name-Only Equivalence Prevention | Prevent element equivalence from being established exclusively through matching names. |
| FCT-2141 | Existing Element Preservation | Support preservation of existing elements during conflict resolution. |
| FCT-2142 | Existing Element Replacement | Support validated replacement of existing elements. |
| FCT-2143 | Independent Element Duplication | Support creation of independent elements from imported information. |
| FCT-2144 | Compatible Element Merging | Support controlled merging of compatible information. |
| FCT-2145 | Imported Element Adaptation | Support adaptation of imported elements to the target environment. |
| FCT-2146 | Imported Element Exclusion | Support exclusion of selected elements from an import. |
| FCT-2147 | Manual Import Conflict Resolution | Enable users to resolve conflicts requiring individual decisions. |
| FCT-2148 | Conflict Resolution Consequence Preview | Present foreseeable consequences of selected conflict resolution strategies. |
| FCT-2149 | Conflict Resolution Dependency Preservation | Preserve applicable dependencies during conflict resolution. |
| FCT-2150 | Conflict Resolution Version Preservation | Respect applicable versioning requirements during conflict resolution. |
| FCT-2151 | Conflict Resolution Validation | Require applicable validation of selected conflict resolution decisions. |
| FCT-2152 | Unresolved Import Conflict Identification | Identify conflicts remaining unresolved before integration. |

#### 4.16.10. Cross-Provider Architecture Transfer

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2153 | Source Architecture Selection | Enable selection of an architecture intended for transfer. |
| FCT-2154 | Target Provider Selection | Enable selection of a supported target provider environment. |
| FCT-2155 | Architecture Transfer Scope Evaluation | Identify architectural elements concerned by the transfer. |
| FCT-2156 | Architecture Compatibility Analysis | Evaluate architecture compatibility with the target environment. |
| FCT-2157 | Category Transfer Compatibility Analysis | Evaluate compatibility of individual categories. |
| FCT-2158 | Dimension Transfer Compatibility Analysis | Evaluate compatibility of organizational dimensions. |
| FCT-2159 | Hierarchy Transfer Compatibility Analysis | Evaluate compatibility of organizational relationships and hierarchies. |
| FCT-2160 | Association Transfer Compatibility Analysis | Evaluate whether eligible classification associations can be reproduced. |
| FCT-2161 | Rule Transfer Compatibility Analysis | Evaluate compatibility of rules associated with transferred architectures. |
| FCT-2162 | Architecture Adaptation Proposal | Propose compatible adaptations for unsupported organizational representations. |
| FCT-2163 | Local-Only Architecture Element Preservation | Preserve eligible architectural elements that cannot be represented remotely. |
| FCT-2164 | Architecture Transfer Incompatibility Reporting | Present architectural incompatibilities and their foreseeable consequences. |
| FCT-2165 | Architecture Transfer Conflict Resolution | Support resolution or explicit exclusion of incompatible elements. |
| FCT-2166 | Architecture Transfer Validation | Require applicable validation of the adapted target architecture. |
| FCT-2167 | Target Architecture Deployment Preparation | Prepare compatible architectures for controlled deployment through existing mechanisms. |
| FCT-2168 | Architecture Transfer and Message Migration Separation | Distinguish architecture transfer from migration of mailbox messages and attachments. |

#### 4.16.11. Transfer Between Installations

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2169 | Installation Transfer Preparation | Prepare selected application environment information for transfer. |
| FCT-2170 | Installation Transfer Scope Selection | Enable selection of information included in an installation transfer. |
| FCT-2171 | Installation Transfer Compatibility Evaluation | Evaluate compatibility between source and target installations. |
| FCT-2172 | Installation Transfer Package Generation | Generate supported exchange packages containing selected environment information. |
| FCT-2173 | Installation Transfer Import | Integrate eligible transferred information into a target installation. |
| FCT-2174 | Transferred Environment Verification | Verify applicable consistency conditions of the transferred environment. |
| FCT-2175 | Account Reconnection Assistance | Support reconnection of concerned accounts when necessary. |
| FCT-2176 | Transferred Authorization Reassessment | Reassess applicable authorizations within the target installation. |
| FCT-2177 | Previous Preauthorization Reuse Prevention | Prevent previous execution preauthorizations from being automatically considered valid in a new environment. |
| FCT-2178 | Transferred Configuration Reassessment | Reassess transferred configurations against target environment conditions. |
| FCT-2179 | Installation Transfer Limitation Reporting | Identify information or capabilities that could not be transferred. |
| FCT-2180 | Installation Transfer Failure Recovery | Support recovery from interrupted or unsuccessful installation transfers where possible. |

#### 4.16.12. Version Compatibility and Migration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2181 | Source Application Version Identification | Identify the application version associated with imported or existing information. |
| FCT-2182 | Exchange Format Version Compatibility Evaluation | Evaluate compatibility of exchange format versions. |
| FCT-2183 | Previous Version Import Support | Support imports from previous versions where compatible. |
| FCT-2184 | Previous Version Information Conversion | Convert older information representations where supported. |
| FCT-2185 | Newer Version Information Identification | Identify information originating from newer application versions. |
| FCT-2186 | Unrecognized Information Identification | Identify unsupported or unrecognized information elements. |
| FCT-2187 | Local Data Model Migration | Support controlled migration of local information following model changes. |
| FCT-2188 | Obsolete Capability Identification | Identify transferred information associated with obsolete capabilities. |
| FCT-2189 | Obsolete Capability Adaptation Proposal | Propose compatible adaptations where available. |
| FCT-2190 | Original Information Preservation | Preserve original information when faithful conversion cannot be completed, where possible. |
| FCT-2191 | Version Migration Consequence Presentation | Present relevant consequences and limitations of intended version migrations. |
| FCT-2192 | Version Migration Result Verification | Verify applicable consistency and integrity conditions after migration. |
| FCT-2193 | Interrupted Version Migration Recovery | Support recovery from interrupted migrations where possible. |
| FCT-2194 | Failed Version Migration Recovery | Support recovery to a consistent state following migration failure. |
| FCT-2195 | Version Compatibility Limitation Presentation | Explain supported compatibility conditions and known limitations. |

#### 4.16.13. External Tool Interoperability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2196 | Spreadsheet Interoperability | Support exploitation of eligible information through spreadsheet tools. |
| FCT-2197 | Visualization Tool Interoperability | Support exploitation of eligible indicators through visualization tools. |
| FCT-2198 | Automation Tool Interoperability | Support controlled invocation of authorized processing through external automation tools. |
| FCT-2199 | AI Engine Interoperability | Support controlled integration of compatible artificial intelligence engines. |
| FCT-2200 | Document Management Tool Interoperability | Support authorized information exchange with document management tools. |
| FCT-2201 | Backup Tool Interoperability | Support preservation of exported information through compatible backup tools. |
| FCT-2202 | Custom Application Interoperability | Support controlled interoperability with compatible custom applications. |
| FCT-2203 | Integration Interface Documentation | Document supported external integration interfaces. |
| FCT-2204 | External Integration Capability Identification | Identify capabilities exposed through supported integrations. |
| FCT-2205 | External Integration Authorization Verification | Verify applicable authorizations for externally initiated processing. |
| FCT-2206 | External Integration Simulation Enforcement | Enforce mandatory simulation requirements for externally initiated operations. |
| FCT-2207 | External Integration History Enforcement | Enforce applicable history and traceability requirements for externally initiated operations. |
| FCT-2208 | External Integration Security Enforcement | Apply fundamental security and confidentiality requirements to external integrations. |
| FCT-2209 | External Integration Restriction Presentation | Explain relevant restrictions affecting supported integrations. |

#### 4.16.14. Integration Extensibility

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2210 | Additional Mailbox Provider Extensibility | Facilitate progressive support for additional mailbox providers. |
| FCT-2211 | Additional AI Engine Extensibility | Facilitate progressive support for additional AI engines. |
| FCT-2212 | Additional Exchange Format Extensibility | Facilitate progressive support for additional exchange formats. |
| FCT-2213 | Notification Service Extensibility | Facilitate progressive support for compatible notification services. |
| FCT-2214 | Document Analysis Integration Extensibility | Facilitate progressive support for compatible document analysis mechanisms. |
| FCT-2215 | External Tool Integration Extensibility | Facilitate progressive integration of compatible external tools. |
| FCT-2216 | Integration and Business Capability Separation | Limit unnecessary coupling between integrations and common business capabilities. |
| FCT-2217 | Integration Replacement Support | Facilitate replacement of compatible integrations without unnecessary loss of independent capabilities. |
| FCT-2218 | Integration Capability Reassessment | Reassess supported capabilities following integration changes. |
| FCT-2219 | Integration Protection Consistency | Preserve applicable fundamental protections when integrations are added or replaced. |

#### 4.16.15. Model Sharing and Reuse

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2220 | Shareable Architecture Export | Export generic classification architectures suitable for sharing. |
| FCT-2221 | Shareable Category Dictionary Export | Export generic category definitions and dictionaries suitable for sharing. |
| FCT-2222 | Shareable Rule Set Export | Export generic rule sets suitable for sharing. |
| FCT-2223 | Shareable Configuration Profile Export | Export generic configuration profiles suitable for sharing. |
| FCT-2224 | Shareable Report Template Export | Export generic report templates suitable for sharing. |
| FCT-2225 | Personal and Shareable Export Separation | Distinguish personal environment exports from exports intended for sharing. |
| FCT-2226 | Personal Information Identification in Shared Models | Identify potentially personal information within models intended for sharing. |
| FCT-2227 | Shared Model Information Minimization | Remove unnecessary personal information from shareable models. |
| FCT-2228 | Shared Rule Personal Identifier Verification | Identify personal identifiers embedded within rules intended for sharing. |
| FCT-2229 | Shared Model Anonymization Support | Support appropriate anonymization or pseudonymization of shareable elements. |
| FCT-2230 | Shared Message Identifier Default Exclusion | Exclude real message identifiers from shareable models by default. |
| FCT-2231 | Shared Personal History Default Exclusion | Exclude personal histories from shareable models by default. |
| FCT-2232 | Shared Authentication Secret Exclusion | Systematically exclude authentication secrets from shareable models. |
| FCT-2233 | Shared Model Content Preview | Present information intended for inclusion in a shareable export. |
| FCT-2234 | Shared Model Import and Reuse | Support controlled import and reuse of compatible shared models. |

#### 4.16.16. Exchange Integrity Verification

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2235 | Exchange Format Version Recording | Record applicable exchange format version information. |
| FCT-2236 | Source Application Version Recording | Record applicable source application version information. |
| FCT-2237 | Exchange Creation Date Recording | Record exchange artifact creation dates. |
| FCT-2238 | Exchange Content Inventory | Identify elements included in an exchange artifact. |
| FCT-2239 | Exchange Dependency Recording | Record dependencies relevant to reuse of exchanged elements. |
| FCT-2240 | Exchange Integrity Information Generation | Generate applicable information supporting exchange integrity verification. |
| FCT-2241 | Exchange Integrity Information Verification | Verify available exchange integrity information. |
| FCT-2242 | Exchange Corruption Detection | Identify detectable corruption affecting exchange artifacts. |
| FCT-2243 | Exchange Modification Detection | Identify detectable modifications according to supported integrity mechanisms. |
| FCT-2244 | Exchange Sensitivity Information Recording | Record applicable information concerning exchange artifact sensitivity. |
| FCT-2245 | Exchange Exclusion Recording | Identify information excluded from exchange artifacts. |
| FCT-2246 | Exchange Compatibility Limitation Recording | Record relevant limitations affecting reuse of exchanged information. |
| FCT-2247 | Exchange Integrity and Provenance Separation | Distinguish artifact integrity from the trustworthiness of its provenance. |
| FCT-2248 | Exchange Integrity and Content Safety Separation | Prevent successful integrity verification from being interpreted as proof of content safety. |
| FCT-2249 | Exchange Verification Result Presentation | Present established verification results and remaining uncertainties. |

#### 4.16.17. Usage Reversibility and User Independence

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2250 | Remote Message Preservation During Application Discontinuation | Preserve remote messages when application usage is discontinued. |
| FCT-2251 | Remote Organization Preservation During Application Discontinuation | Preserve deployed remote organization when application usage is discontinued. |
| FCT-2252 | Native Rule Independence | Preserve independently operating provider-native rules where supported. |
| FCT-2253 | Logical Architecture Recovery | Enable recovery of eligible logical architecture definitions through exports. |
| FCT-2254 | Application Rule Definition Recovery | Enable recovery of eligible MAYOMABO-specific rule definitions. |
| FCT-2255 | Statistical Information Recovery | Enable recovery of eligible statistical information and reports. |
| FCT-2256 | Historical Information Recovery | Enable recovery of eligible historical information according to applicable retention policies. |
| FCT-2257 | Dynamic View Definition Recovery | Enable recovery of eligible local dynamic view definitions. |
| FCT-2258 | Application-Dependent Automation Identification | Identify automation capabilities requiring an active MAYOMABO execution environment. |
| FCT-2259 | Application Discontinuation Consequence Presentation | Explain foreseeable consequences of discontinuing application usage. |
| FCT-2260 | Application Automation Discontinuation | Support stopping application-dependent automated processing. |
| FCT-2261 | Independent Provider Access Revocation | Enable revocation of application access independently of local data erasure. |
| FCT-2262 | Independent Local Information Erasure | Enable local information erasure independently of remote organization preservation. |
| FCT-2263 | Remote Organization Preservation During Uninstallation | Prevent application uninstallation from automatically removing deployed remote organization. |
| FCT-2264 | Usage Reversibility Limitation Presentation | Explain which capabilities and information remain usable independently of MAYOMABO. |

#### 4.16.18. Fundamental Functional Orientations

The following sixteen orientations govern
portability and interoperability capabilities.

| ID | Orientation |
| --- | --- |
| IOP-O01 | Functional independence from mailbox providers. |
| IOP-O02 | Explicit identification of capabilities and incompatibilities. |
| IOP-O03 | Separation of the business model from remote representations. |
| IOP-O04 | Portability of functional elements. |
| IOP-O05 | Selective and complete exports. |
| IOP-O06 | Preference for open and documented exchange formats. |
| IOP-O07 | Controlled and secure imports. |
| IOP-O08 | Import conflict detection and resolution. |
| IOP-O09 | Cross-provider architecture transfer and adaptation. |
| IOP-O10 | Portability between installations. |
| IOP-O11 | Compatibility and migration between application versions. |
| IOP-O12 | Controlled interoperability with external tools. |
| IOP-O13 | Integration extensibility. |
| IOP-O14 | Secure sharing and reuse of models. |
| IOP-O15 | Information exchange integrity verification. |
| IOP-O16 | User independence and the ability to discontinue MAYOMABO usage. |

#### 4.16.19. Mailbox Provider Independence

Although Gmail constitutes the initial
target provider, MAYOMABO must not be
designed exclusively around Gmail-specific
functional concepts.

Common business capabilities must remain
distinguishable from provider-specific
mechanisms.

##### Conceptual Provider Adaptation

    MAYOMABO
    Common Functional Capabilities
                |
                v
    Provider Adaptation Responsibilities
                |
                +-- Gmail
                +-- Outlook
                +-- Yahoo Mail
                +-- Other Supported Providers

This representation illustrates functional
responsibilities.

It does not establish a definitive software
architecture or implementation strategy.

##### Initial Provider Scope

Gmail constitutes the initial target provider.

Other providers represent potential future
integrations.

Their inclusion in the target functional
scope does not establish a commitment to
support them within the initial release.

##### Provider-Specific Mechanisms

Provider adaptation may concern:

- Organization mechanisms.
- Message classification associations.
- Organizational hierarchies.
- Archiving.
- Conversation grouping.
- Synchronization.
- Native rules.
- Restoration.
- Authentication and authorization.

Integration of an additional provider
should not require unnecessary rewriting
of common business capabilities.

#### 4.16.20. Functional Compatibility

Mailbox providers may expose significantly
different functional capabilities.

| Capability | Potential Differences |
| --- | --- |
| Organization | Labels, folders, categories or tags. |
| Multiple Classification | Multiple associations or a single primary folder. |
| Hierarchy | Nested or linear organizational structures. |
| Archiving | Specific message states or folder movement. |
| Conversations | Different message grouping mechanisms. |
| Synchronization | Change histories, events or periodic retrieval. |
| Native Rules | Different supported conditions and actions. |
| Restoration | Different capabilities, conditions and retention periods. |
| Authorizations | Different permission granularity. |

##### Compatibility Levels

MAYOMABO distinguishes five principal
functional compatibility levels.

| ID | Level | Definition |
| --- | --- | --- |
| IOP-C01 | Native | The capability is directly supported by the target environment. |
| IOP-C02 | Adapted | The capability can be reproduced through an equivalent mechanism. |
| IOP-C03 | Partial | Some aspects of the capability cannot be reproduced. |
| IOP-C04 | Local Only | The capability remains available within MAYOMABO but cannot be reproduced remotely. |
| IOP-C05 | Unavailable | The capability cannot be provided within the target environment. |

An additional Unevaluated state must
distinguish unknown compatibility from
confirmed incompatibility.

Unevaluated is not a sixth established
compatibility level.

##### Compatibility Evaluation

Compatibility may depend on:

- Target provider.
- Available provider capabilities.
- Account configuration.
- Available authorizations.
- Organizational model.
- Concerned functional element.
- Applicable security requirements.

Compatibility must be evaluated according
to the actual target environment.

##### Compatibility Restrictions

Adaptation must not silently introduce:

- Information loss.
- Organizational meaning changes.
- Classification association loss.
- Unauthorized operations.
- Weaker confidentiality protections.
- Weaker fundamental security protections.

Relevant limitations must be communicated
before affected elements are applied.

#### 4.16.21. Provider-Independent Business Model

Logical organizational elements must remain
independent of their provider-specific
representations.

##### Illustrative Logical Category

    Logical Category
    Documents / Invoices

    Identity
    Definition
    Classification Criteria
    Relationships

                |
                +-- Gmail Label
                +-- Outlook Folder or Category
                +-- Other Compatible Representation
                +-- Local MAYOMABO Association

A logical category must not become
intrinsically dependent on a particular
provider label or folder.

##### Identifier Independence

MAYOMABO must distinguish:

- Internal functional identifiers.
- Internal entity identifiers.
- Provider-assigned identifiers.
- Relationships between internal and external identifiers.

Provider identifiers must not be treated
as universal identifiers across different
providers or accounts.

##### Logical Information Preservation

Changes affecting provider representations
must not unnecessarily alter:

- Logical category definitions.
- Classification architecture identities.
- Rule definitions.
- Historical references.
- Organizational relationships.

The logical model must remain distinguishable
from effective remote mailbox organization.

#### 4.16.22. Portable Functional Elements

MAYOMABO identifies fourteen principal
families of portable functional elements.

| ID | Portable Element |
| --- | --- |
| PRT-T01 | Classification architectures. |
| PRT-T02 | Categories and dictionaries. |
| PRT-T03 | Rules and rule sets. |
| PRT-T04 | Classifications and associations. |
| PRT-T05 | Preferences and configurations. |
| PRT-T06 | Configuration profiles. |
| PRT-T07 | Maintenance policies. |
| PRT-T08 | Saved searches and dynamic views. |
| PRT-T09 | Inventories. |
| PRT-T10 | Statistics and reports. |
| PRT-T11 | Logs and histories. |
| PRT-T12 | Reference states and restoration information. |
| PRT-T13 | Classification references and user corrections. |
| PRT-T14 | Simulations and execution plans. |

##### Portability and Applicability

Portability must not be confused with
immediate applicability.

An exported functional element may remain
usable for:

- Consultation.
- Documentation.
- Analysis.
- Adaptation.
- Controlled reimport.
- Reuse in another compatible environment.

However, its effective application may
require additional verification.

##### Illustrative Execution Plan Transfer

An exported migration plan may be consulted
within another MAYOMABO installation.

Before execution, the plan must be reassessed
according to applicable:

- Account scopes.
- Target environment conditions.
- Provider capabilities.
- Reference states.
- Dependencies.
- Authorizations.
- Validation requirements.

Exporting or importing a plan does not
independently authorize its execution.

#### 4.16.23. Selective and Complete Exports

Users must remain capable of selecting
information intended for export.

##### Export Scope

Supported export scopes may include:

- Individual functional elements.
- Families of functional elements.
- Individual account environments.
- Complete MAYOMABO environments.

##### Illustrative Export Configuration

| Information Category | Selected |
| --- | --- |
| Architectures and Categories | Yes |
| Classification Rules | Yes |
| Preferences and Profiles | Yes |
| Inventories and Associations | No |
| Histories and Logs | No |
| Reference States | No |
| Statistics and Reports | No |
| Locally Retained Content | No |
| Authentication Secrets | Systematically excluded |

This configuration is illustrative.

It does not establish definitive export
defaults.

##### Sensitive Information

Exports may contain personal or confidential
information.

MAYOMABO must apply applicable:

- Export authorizations.
- Information minimization requirements.
- Confidentiality requirements.
- Sensitivity qualifications.
- Information protection requirements.

Authentication secrets must be excluded
from functional environment exports.

##### Export Completeness

MAYOMABO must distinguish:

- Complete export of a selected functional scope.
- Complete export of eligible local information.
- Partial export.
- Failed export.
- Complete remote mailbox backup.

A complete MAYOMABO environment export
does not necessarily contain all messages,
attachments or information retained by
the mailbox provider.

The application must not present an
environment export as a complete mailbox
backup without sufficient supporting
evidence.

#### 4.16.24. Open and Documented Exchange Formats

MAYOMABO should favor exchange formats
that remain usable independently of
the application.

##### Candidate Exchange Formats

| Candidate Format | Potential Usage |
| --- | --- |
| JSON | Architectures, rules, configurations and structured information. |
| CSV | Inventories, associations and tabular statistics. |
| XLSX | Information consultation and analysis. |
| PDF | Reports intended for consultation. |
| Markdown | Documentation and dictionaries. |
| EML | Individual messages when available and authorized. |
| MBOX | Message collections when available and authorized. |
| ZIP | Packaging of multiple exchange files. |

These formats constitute candidates.

They do not represent a definitive list
of supported exchange formats.

##### Human-Readable and Reimportable Formats

MAYOMABO must distinguish formats intended
primarily for human consultation from
formats supporting faithful information
reimport.

For example, a PDF report may remain
suitable for independent consultation
without containing sufficient structured
information to restore a classification
architecture.

##### Format Documentation

Supported exchange formats should provide
sufficient documentation concerning:

- Information structure.
- Format version.
- Supported element types.
- Relevant dependencies.
- Compatibility conditions.
- Known limitations.

##### Format Conversion

Conversion between formats must not
silently discard information necessary
for the intended purpose.

Information that cannot be represented
faithfully must be identified.

#### 4.16.25. Controlled and Secure Imports

Importing information must not independently
trigger uncontrolled application behavior.

##### Import Lifecycle

A controlled import should support:

1. Selection of information intended for import.
2. Format and integrity verification.
3. Version and provenance identification.
4. Compatibility evaluation.
5. Conflict and dependency identification.
6. Consequence preview.
7. Applicable validation.
8. Controlled integration.
9. Result verification.

This lifecycle describes functional
responsibilities.

It does not impose a definitive technical
processing sequence.

##### Untrusted Imported Information

Imported information must be considered
potentially untrusted.

Successful format verification does not
independently establish that imported
information is safe.

Applicable protections defined within
DOM-15 must remain effective.

##### Imported Rule Restrictions

Imported rules must not independently:

- Activate themselves.
- Grant additional permissions.
- Modify existing authorizations.
- Trigger remote modifications.
- Bypass mandatory simulations.
- Disable fundamental protections.

Imported rules must remain subject to
the ordinary rule management, validation
and authorization mechanisms.

##### Import Result Qualification

Import results must distinguish applicable:

- Successfully integrated elements.
- Adapted elements.
- Excluded elements.
- Incompatible elements.
- Unresolved conflicts.
- Failed elements.
- Remaining uncertainties.

A partially successful import must not
be presented as completely successful.

#### 4.16.26. Import Conflict Resolution

Importing information into an existing
environment may create conflicts.

MAYOMABO supports seven principal conflict
resolution strategies.

| ID | Strategy | Definition |
| --- | --- | --- |
| IMP-S01 | Preserve | Preserve the existing element. |
| IMP-S02 | Replace | Replace the existing element after applicable validation. |
| IMP-S03 | Duplicate | Create a new independent element. |
| IMP-S04 | Merge | Combine compatible information. |
| IMP-S05 | Adapt | Modify the imported element to achieve compatibility. |
| IMP-S06 | Ignore | Exclude the concerned element from the import. |
| IMP-S07 | Resolve Manually | Submit the conflict to the user for individual resolution. |

##### Element Correspondence

Element correspondence must not be
established exclusively through names.

For example, two categories named Invoices
may differ according to:

- Their definitions.
- Their classification criteria.
- Their organizational dimensions.
- Their relationships.
- Their associated rules.

Matching names do not necessarily establish
functional equivalence.

##### Dependency Preservation

Replacement, merging and adaptation must
preserve applicable dependencies.

When a selected resolution strategy would
invalidate dependencies, MAYOMABO must
identify the consequences before integration.

##### Version Preservation

Conflict resolution must respect applicable
versioning requirements.

Existing historical references must not
be silently redirected to unrelated or
semantically different elements.

##### Unresolved Conflicts

Conflicts affecting mandatory compatibility
or integrity requirements must be resolved
or explicitly excluded before affected
elements are integrated.

Independent compatible elements may be
integrated when doing so remains consistent
with applicable protections.

#### 4.16.27. Cross-Provider Architecture Transfer

Users must remain capable of reusing
organizational architectures within
different supported provider environments.

##### Architecture Transfer Analysis

A transfer analysis may evaluate:

- Logical categories.
- Organizational dimensions.
- Hierarchical relationships.
- Classification associations.
- Associated rules.
- Provider representations.
- Applicable dependencies.

##### Illustrative Transfer Evaluation

| Compatibility Result | Categories |
| --- | ---: |
| Native Compatibility | 48 |
| Adaptation Required | 10 |
| Local-Only Preservation | 5 |
| Unresolved Incompatibility | 2 |
| **Total** | **65** |

These values are fictional.

They illustrate a possible compatibility
analysis rather than an actual provider
assessment.

##### Incompatibility Management

Identified incompatibilities must be:

- Resolved through compatible adaptation.
- Explicitly accepted when partial compatibility remains permissible.
- Preserved locally when appropriate.
- Explicitly excluded when necessary.

Acceptance of a compatibility limitation
must not authorize violation of fundamental
protections.

##### Architecture Transfer and Deployment

Transferring an architecture must remain
distinct from deploying that architecture.

Remote deployment must remain subject
to applicable simulation, validation,
authorization, execution and verification
requirements.

##### Architecture Transfer and Message Migration

Architecture transfer must remain distinct
from migration of messages themselves.

Transferring logical organizational
information does not necessarily transfer:

- Message contents.
- Attachments.
- Conversations.
- Provider-specific message states.
- Existing remote messages.

Complete message migration between mailbox
providers is not an obligatory capability
within the initial functional scope.

#### 4.16.28. Portability Between Installations

Users should remain capable of recovering
eligible MAYOMABO environment information
when changing computers or reinstalling
the application.

##### Conceptual Installation Transfer

    Source Installation
            |
            v
    Selected Environment Information
    Versions and Compatibility Information
            |
            v
    Target Installation
            |
            +-- Controlled Import
            +-- Compatibility Verification
            +-- Environment Verification
            +-- Account Reconnection
            +-- Authorization Reassessment

This representation does not establish
a definitive exchange package format
or installation mechanism.

##### Authentication and Authorization

Remote account access must be reestablished
when required.

Previously valid authentication conditions
must not be assumed to remain valid within
the target installation.

Previous execution preauthorizations must
not automatically become effective within
the new environment.

##### Environment Reassessment

Transferred configurations may require
reassessment according to:

- Target operating environment.
- Available provider connections.
- Available resources.
- Available integrations.
- Supported application capabilities.
- Applicable authorization conditions.

##### Transfer Limitations

Installation transfer must not be presented
as successful for information or capabilities
that could not be faithfully recovered.

Relevant limitations must remain visible.

#### 4.16.29. Version Compatibility and Migration

Application evolution must not unnecessarily
render previously produced information
obsolete.

##### Version Compatibility Conditions

| Situation | Expected Behavior |
| --- | --- |
| Import from an Older Version | Convert information when supported. |
| Import from a Newer Version | Identify unsupported or unrecognized elements. |
| Local Data Model Change | Perform controlled local information migration. |
| Obsolete Capability | Inform the user and propose compatible adaptations where available. |
| Impossible Conversion | Preserve original information where possible. |
| Migration Failure | Support recovery or restoration of a consistent state where possible. |

##### Exchange Format Versioning

Exchange formats must provide a mechanism
for identifying their applicable versions.

The version of an exchange format must
remain distinguishable from the version
of the application that produced it.

##### Controlled Migration

Information migration must preserve
applicable:

- Information integrity.
- Functional identities.
- Dependencies.
- Historical references.
- Confidentiality requirements.
- Authorization restrictions.

##### Original Information Preservation

When faithful conversion is unavailable,
MAYOMABO should preserve original
information where possible.

Unsupported information must not be
silently discarded.

##### Compatibility Guarantee Boundaries

Absolute compatibility between all past
and future application versions cannot
be guaranteed.

Supported compatibility conditions and
known limitations must be documented.

#### 4.16.30. External Tool Interoperability

MAYOMABO may progressively support
interoperability with external tools.

| Tool Family | Potential Interoperability |
| --- | --- |
| Spreadsheet Tools | Inventory and statistical analysis. |
| Visualization Tools | Exploitation of eligible indicators. |
| Automation Tools | Invocation of authorized processing. |
| AI Engines | Authorized analysis and classification. |
| Document Management Tools | Exploitation of authorized document information. |
| Backup Tools | Preservation of exported information. |
| Custom Applications | Use of documented integration interfaces. |

These integrations represent potential
functional capabilities.

They do not establish an obligation to
implement every integration within the
initial release.

##### Integration Protection Requirements

External integrations must respect the
same applicable restrictions as capabilities
accessed through the user interface.

External tools must not bypass:

- Account scope restrictions.
- Information access authorizations.
- External transmission authorizations.
- Operational authorizations.
- Mandatory simulations.
- Applicable validation requirements.
- History and traceability requirements.
- Fundamental security protections.

##### External Processing Requests

A request originating from an external
tool must not be considered authorized
solely because the integration is enabled.

Applicable authorizations and operational
conditions must be verified independently.

#### 4.16.31. Integration Extensibility

MAYOMABO should facilitate progressive
addition and replacement of compatible
integrations.

##### Integration Families

Potential integration families include:

- Mailbox providers.
- Artificial intelligence engines.
- Exchange formats.
- Notification services.
- Document analysis mechanisms.
- External tools.

##### Business Capability Independence

Integrations should not be unnecessarily
embedded within common business capabilities.

Replacing an integration should not
unnecessarily require replacement of
independent functional mechanisms.

##### Protection Consistency

Adding or replacing an integration must
not weaken applicable fundamental
protections.

The availability of a new integration
must not independently authorize its use
or information access.

##### Extensibility Boundaries

This orientation does not establish
an obligation to implement:

- A public plugin system.
- A public integration marketplace.
- A public developer platform.
- A specific integration architecture.

These possibilities may be evaluated
during subsequent project evolution.

#### 4.16.32. Secure Model Sharing and Reuse

Users should remain capable of sharing
generic organizational models without
unnecessarily disclosing personal
information.

##### Shareable Functional Elements

Potentially shareable elements include:

- Classification architectures.
- Category dictionaries.
- Generic classification rules.
- Configuration profiles.
- Report templates.

##### Illustrative Sharing Eligibility

| Element | Sharing Conditions |
| --- | --- |
| Generic Category Definition | Eligible. |
| Thematic Architecture | Eligible. |
| Generic Classification Rule | Eligible. |
| Rule Containing a Personal Email Address | Requires verification or appropriate information transformation. |
| Real Message Identifiers | Excluded by default. |
| Personal History | Excluded by default. |
| Authentication Secrets | Systematically excluded. |

##### Personal and Shareable Exports

MAYOMABO must distinguish exports intended
for personal environment recovery from
exports intended for sharing.

A personal export may contain authorized
information that would be inappropriate
within a publicly shareable model.

##### Shared Model Verification

Before producing a shareable export,
MAYOMABO should identify potentially
sensitive information contained within
the selected elements.

Relevant information may include:

- Personal email addresses.
- Correspondent identities.
- Message identifiers.
- Personal category definitions.
- Account-specific conditions.
- Confidential organizational information.

Applicable minimization and confidentiality
requirements must remain effective.

##### Shared Model Reuse

Shared models must remain subject to
ordinary import verification, compatibility,
conflict resolution and authorization
requirements.

Sharing a model must not transfer effective
operational authorizations.

##### Community Sharing Boundaries

A future community model library may
be considered.

It does not constitute an obligatory
capability within the initial functional
scope.

#### 4.16.33. Exchange Integrity Verification

Significant exports and imports must
include applicable information supporting
integrity and compatibility verification.

##### Exchange Verification Information

| Information | Purpose |
| --- | --- |
| Exchange Format Version | Evaluate format compatibility. |
| MAYOMABO Version | Identify the source application environment. |
| Creation Date | Establish the age of exchanged information. |
| Element Inventory | Identify exchange artifact contents. |
| Dependencies | Identify information required for reuse. |
| Integrity Information | Detect corruption or modification according to supported mechanisms. |
| Sensitivity Information | Identify applicable confidentiality precautions. |
| Limitations | Identify excluded or non-transferable information. |

##### Integrity Verification Boundaries

Successful integrity verification must
remain distinguishable from:

- Trusted provenance.
- Content authenticity.
- Content safety.
- Functional compatibility.
- Information accuracy.
- Operational authorization.

An intact exchange artifact may still
contain malicious, incompatible or
incorrect information.

##### Security Requirements

Exchange verification mechanisms must
remain complementary to protections
defined within DOM-15.

Integrity verification must not replace
secure import processing or independent
authorization enforcement.

##### Technical Boundaries

The definitive mechanisms used to
establish and verify exchange integrity
remain subject to subsequent technical
specification.

No specific checksum, signature,
cryptographic algorithm or exchange
package structure is imposed by these
functional requirements.

#### 4.16.34. Usage Reversibility and User Independence

MAYOMABO adopts a principle of usage
reversibility.

Users must remain capable of discontinuing
application usage while preserving
eligible benefits of previously completed
organizational work.

##### Usage Reversibility and Operation Restoration

Usage reversibility concerns the ability
to discontinue application usage.

Operation restoration concerns reversal
of previously performed operations.

These concepts must remain distinct.

Discontinuing MAYOMABO usage must not
automatically reverse previously deployed
mailbox organization.

##### Expected Behavior After Discontinuation

| Element | Expected Behavior |
| --- | --- |
| Remote Messages | Remain accessible through the provider according to provider conditions. |
| Deployed Labels and Folders | Remain present within the provider environment. |
| Deployed Compatible Native Rules | May continue operating according to provider capabilities. |
| Logical Architectures | Remain exportable before removal of required local information. |
| MAYOMABO-Specific Rules | Remain exportable as documented definitions. |
| Statistics and Reports | Remain exportable. |
| Histories | Remain exportable according to applicable retention policies. |
| Local Dynamic Views | Remain exportable as definitions. |
| MAYOMABO-Specific Automation | Stops when its required execution environment is discontinued. |

##### Application-Dependent Capabilities

MAYOMABO must distinguish:

- Capabilities independently provided by the mailbox provider.
- Capabilities requiring an active MAYOMABO environment.
- Information usable through external tools.
- Information requiring compatible application processing.

Exportability does not necessarily imply
that an exported capability remains
directly executable outside MAYOMABO.

##### Independent Discontinuation Operations

Users must remain capable of independently:

- Stopping automated processing.
- Disconnecting accounts.
- Revoking application access.
- Exporting eligible information.
- Removing account associations.
- Erasing local information.
- Uninstalling the application.

These operations must not automatically
remove messages or deployed organization
from the mailbox provider.

##### User Independence

MAYOMABO must not unnecessarily create
dependencies preventing users from
recovering or reusing their organizational
work.

The application must preserve user
independence according to supported
capabilities, applicable authorizations
and documented limitations.

#### 4.16.35. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-16.

They are derived from previously validated
functional orientations and identified user
needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-2019 to FCT-2030 | BSN-051, BSN-053, BSN-055 |
| FCT-2031 to FCT-2049 | BSN-027, BSN-041, BSN-051, BSN-053, BSN-055 |
| FCT-2050 to FCT-2060 | BSN-009, BSN-026, BSN-051, BSN-053, BSN-055 |
| FCT-2061 to FCT-2082 | BSN-009, BSN-033, BSN-053, BSN-054, BSN-055 |
| FCT-2083 to FCT-2102 | BSN-022, BSN-024, BSN-025, BSN-026, BSN-054, BSN-055 |
| FCT-2103 to FCT-2114 | BSN-026, BSN-054, BSN-055 |
| FCT-2115 to FCT-2136 | BSN-026, BSN-028, BSN-029, BSN-030, BSN-034, BSN-054, BSN-055 |
| FCT-2137 to FCT-2152 | BSN-009, BSN-026, BSN-028, BSN-029, BSN-034, BSN-054 |
| FCT-2153 to FCT-2168 | BSN-009, BSN-026, BSN-028, BSN-029, BSN-051, BSN-053 |
| FCT-2169 to FCT-2180 | BSN-023, BSN-026, BSN-030, BSN-054, BSN-055 |
| FCT-2181 to FCT-2195 | BSN-026, BSN-032, BSN-034, BSN-054, BSN-055 |
| FCT-2196 to FCT-2209 | BSN-016, BSN-017, BSN-022, BSN-025, BSN-030, BSN-039, BSN-054 |
| FCT-2210 to FCT-2219 | BSN-039, BSN-051, BSN-055 |
| FCT-2220 to FCT-2234 | BSN-022, BSN-024, BSN-025, BSN-036, BSN-037, BSN-054 |
| FCT-2235 to FCT-2249 | BSN-022, BSN-026, BSN-027, BSN-034, BSN-054 |
| FCT-2250 to FCT-2264 | BSN-009, BSN-023, BSN-026, BSN-031, BSN-054, BSN-055 |

These associations represent proposed relationships
between groups of features and identified user
needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](../10-traceability.md) document.

#### 4.16.36. Relationships with Other Functional Domains

Portability and interoperability constitute
a transversal functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Reuses provider connection and account authentication mechanisms. |
| DOM-02 | Supports portability of eligible inventory information. |
| DOM-03 | Supports export and reuse of audit and diagnostic information. |
| DOM-04 | Supports architecture portability and provider-independent organizational representations. |
| DOM-05 | Supports controlled rule import, export, adaptation and reuse. |
| DOM-06 | Supports portability of eligible classifications, references and user corrections. |
| DOM-07 | Supports simulation and execution plan portability without bypassing validation requirements. |
| DOM-08 | Reuses controlled remote deployment mechanisms for transferred architectures. |
| DOM-09 | Supports portability of maintenance policy definitions. |
| DOM-10 | Reuses authorization and supervision mechanisms for imported elements and external integrations. |
| DOM-11 | Supports portability of eligible histories, reference states and restoration information. |
| DOM-12 | Supports export of eligible statistical information and reports. |
| DOM-13 | Supports portability of saved searches and dynamic view definitions. |
| DOM-14 | Supports configuration and configuration profile portability. |
| DOM-15 | Applies security, confidentiality, integrity and authorization protections to information exchanges. |

DOM-16 defines common exchange,
compatibility and interoperability
responsibilities.

Other functional domains retain
responsibility for the meaning, validity
and applicable processing requirements
of their own functional elements.

#### 4.16.37. Scope and Implementation Boundaries

The features identified within DOM-16
describe the overall target scope of
portability and interoperability.

They do not establish an obligation to
implement every identified exchange
mechanism or external integration within
the initial release.

##### Initial Release Orientation

The initial release must support applicable
portability requirements for its supported
functional capabilities.

These requirements include eligible export
capabilities concerning:

- Classification architectures.
- Classification rules.
- Reports.
- Essential historical information.

Applicable confidentiality, authorization
and information integrity protections
must remain effective.

##### Progressive Evolution

The following capabilities may be introduced
progressively according to validated
release priorities:

- Additional exchange formats.
- Advanced import mechanisms.
- Additional mailbox providers.
- Cross-provider architecture transfer.
- Advanced installation transfer mechanisms.
- External tool integrations.
- Shareable organizational models.

##### Subsequent Specification

The following aspects remain subject to
subsequent technical specification:

- Definitive exchange formats.
- Exchange format schemas.
- Exchange format versioning mechanisms.
- Provider adaptation mechanisms.
- Supported additional mailbox providers.
- Compatibility evaluation mechanisms.
- Import and export processing mechanisms.
- Conflict resolution mechanisms.
- Information conversion mechanisms.
- Installation transfer mechanisms.
- Local information migration mechanisms.
- Integration interfaces.
- Exchange integrity verification mechanisms.
- Supported compatibility guarantees.

Applicable fundamental obligations are
defined in the [Business Rules](../06-business-rules.md)
document.

Applicable measurable requirements are
defined in the
[Non-Functional Requirements](../07-non-functional-requirements.md)
document.

Relevant external and technical constraints
are defined in the
[Constraints and Dependencies](../08-constraints-and-dependencies.md)
document.

Release priorities are defined in the
[MVP and Roadmap](../09-mvp-and-roadmap.md)
document.

The identification of these features does
not impose a specific software architecture,
provider interface, serialization technology,
integration framework, exchange format or
plugin system.

#### 4.16.38. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Mailbox Provider Adaptation | FCT-2019 to FCT-2030 | 12 |
| Capability and Compatibility Management | FCT-2031 to FCT-2049 | 19 |
| Business Model Independence | FCT-2050 to FCT-2060 | 11 |
| Functional Element Portability | FCT-2061 to FCT-2082 | 22 |
| Data Export | FCT-2083 to FCT-2102 | 20 |
| Exchange Formats | FCT-2103 to FCT-2114 | 12 |
| Controlled Import | FCT-2115 to FCT-2136 | 22 |
| Import Conflict Resolution | FCT-2137 to FCT-2152 | 16 |
| Cross-Provider Architecture Transfer | FCT-2153 to FCT-2168 | 16 |
| Transfer Between Installations | FCT-2169 to FCT-2180 | 12 |
| Version Compatibility and Migration | FCT-2181 to FCT-2195 | 15 |
| External Tool Interoperability | FCT-2196 to FCT-2209 | 14 |
| Integration Extensibility | FCT-2210 to FCT-2219 | 10 |
| Model Sharing and Reuse | FCT-2220 to FCT-2234 | 15 |
| Exchange Integrity Verification | FCT-2235 to FCT-2249 | 15 |
| Usage Reversibility and User Independence | FCT-2250 to FCT-2264 | 15 |
| **Total** | **FCT-2019 to FCT-2264** | **246** |

