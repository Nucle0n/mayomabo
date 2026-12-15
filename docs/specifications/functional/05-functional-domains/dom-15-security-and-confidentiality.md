# MAYOMABO - DOM-15 - Security and Confidentiality

[Functional Requirements](../05-functional-requirements.md)

### 4.15. DOM-15 - Security and Confidentiality

#### 4.15.1. Purpose

Security and confidentiality constitute fundamental
components of MAYOMABO.

Electronic mailboxes may contain particularly
sensitive personal, professional, administrative,
financial and medical information.

Security must therefore be integrated throughout
the design of the application rather than added
after its development.

The principal objectives of this domain are:

- Integrating security and privacy by design and by default.
- Enforcing the principle of least privilege.
- Providing independent control over data lifecycle operations.
- Classifying information according to its sensitivity.
- Protecting locally retained information.
- Securing authentication and authentication secrets.
- Controlling external information transmissions.
- Supporting data minimization, pseudonymization and anonymization.
- Securing artificial intelligence processing.
- Processing untrusted content securely.
- Isolating accounts and processing scopes.
- Detecting and managing security incidents.
- Protecting software components and updates.
- Providing control over personal data.
- Enforcing restrictive telemetry and data exploitation policies.
- Maintaining secure behavior during failures.
- Providing a centralized security and confidentiality center.

These objectives apply across all functional domains.

#### 4.15.2. Security and Privacy by Design

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1756 | Security by Design | Integrate applicable security protections throughout functional and technical design. |
| FCT-1757 | Security by Default | Provide secure initial application settings. |
| FCT-1758 | Privacy by Design | Integrate personal data protection throughout application design. |
| FCT-1759 | Privacy by Default | Restrict unnecessary data collection, retention and transmission by default. |
| FCT-1760 | Cross-Domain Security Enforcement | Apply fundamental security protections across functional domains. |
| FCT-1761 | Cross-Domain Privacy Enforcement | Apply fundamental confidentiality protections across functional domains. |
| FCT-1762 | Secure Feature Activation | Ensure feature activation remains subject to applicable protections. |
| FCT-1763 | Secure Configuration Defaults | Ensure default configuration values remain compatible with fundamental protections. |
| FCT-1764 | Security Protection Independence | Prevent optional capabilities from disabling fundamental security protections. |
| FCT-1765 | Privacy Protection Independence | Prevent optional capabilities from disabling fundamental confidentiality protections. |

#### 4.15.3. Least Privilege Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1766 | Required Permission Identification | Identify permissions required by supported capabilities. |
| FCT-1767 | Minimum Provider Permission Request | Request only provider permissions necessary for intended capabilities where supported. |
| FCT-1768 | Progressive Permission Acquisition | Request additional permissions when authorized capabilities require them. |
| FCT-1769 | Provider Permission Granularity Identification | Identify limitations in provider permission granularity. |
| FCT-1770 | Provider Permission Explanation | Explain the technical permissions requested from providers. |
| FCT-1771 | Internal Permission Restriction | Restrict the exploitation of provider permissions through internal authorization mechanisms. |
| FCT-1772 | Read and Write Permission Separation | Distinguish information consultation from remote modification permissions. |
| FCT-1773 | Sensitive Operation Permission Verification | Verify specific permissions required by sensitive operations. |
| FCT-1774 | Excessive Permission Usage Prevention | Prevent exploitation of permissions beyond authorized functional requirements. |
| FCT-1775 | Unnecessary Capability Permission Exclusion | Avoid requesting permissions for unsupported or unused capabilities. |
| FCT-1776 | Permanent Message Deletion Prevention | Prevent permanent message deletion and trash-emptying operations. |
| FCT-1777 | Permission Requirement Reassessment | Reassess required permissions following relevant capability changes. |

#### 4.15.4. Data Lifecycle Control

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1778 | Data Access Control | Control access to information according to applicable authorizations. |
| FCT-1779 | Data Analysis Control | Control the exploitation of information for processing activities. |
| FCT-1780 | Data Retention Control | Control persistent storage of information. |
| FCT-1781 | Data Transmission Control | Control communication of information to external systems. |
| FCT-1782 | Data Export Control | Control production of information copies usable outside MAYOMABO. |
| FCT-1783 | Local Data Erasure Control | Control authorized erasure of locally retained information. |
| FCT-1784 | Data Lifecycle Operation Separation | Treat data lifecycle operations as independently controlled capabilities. |
| FCT-1785 | Data Lifecycle Authorization Verification | Verify authorizations applicable to each lifecycle operation. |
| FCT-1786 | Data Processing Purpose Identification | Identify the purpose of applicable data processing activities. |
| FCT-1787 | Data Retention Authorization Independence | Prevent information access from automatically authorizing persistent retention. |
| FCT-1788 | Data Transmission Authorization Independence | Prevent information access or analysis from automatically authorizing external transmission. |
| FCT-1789 | Data Lifecycle Restriction Reassessment | Reassess affected processing following authorization or retention policy changes. |
| FCT-1790 | Data Lifecycle Transparency | Present applicable access, analysis, retention, transmission, export and erasure conditions. |

#### 4.15.5. Data Sensitivity Classification

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1791 | Non-Sensitive Data Identification | Identify information eligible for non-sensitive classification. |
| FCT-1792 | Personal Data Identification | Identify information requiring personal data protection. |
| FCT-1793 | Confidential Data Identification | Identify information requiring enhanced confidentiality protections. |
| FCT-1794 | Critical Secret Identification | Identify authentication secrets and other critically sensitive information. |
| FCT-1795 | Data Sensitivity Qualification | Associate information with an appropriate sensitivity qualification. |
| FCT-1796 | Derived Data Sensitivity Qualification | Evaluate sensitivity requirements applicable to derived information. |
| FCT-1797 | Semantic Representation Sensitivity Qualification | Evaluate confidentiality requirements applicable to semantic representations. |
| FCT-1798 | Sensitivity Uncertainty Identification | Identify situations in which information sensitivity cannot be reliably established. |
| FCT-1799 | Precautionary Sensitivity Protection | Apply prudent protections when information sensitivity remains uncertain. |
| FCT-1800 | Sensitivity-Based Protection Application | Apply protections proportionate to information sensitivity. |
| FCT-1801 | Data Sensitivity Reassessment | Reassess sensitivity when relevant information or processing conditions change. |

#### 4.15.6. Local Data Protection

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1802 | Local Inventory Protection | Protect locally retained inventory information. |
| FCT-1803 | Local Metadata Protection | Protect locally retained message metadata. |
| FCT-1804 | Local Message Body Retention Protection | Restrict persistent message body storage to explicitly authorized conditions. |
| FCT-1805 | Local Attachment Retention Protection | Protect authorized locally retained attachments. |
| FCT-1806 | Local Search Index Protection | Protect indexes according to their information sensitivity. |
| FCT-1807 | Local Semantic Representation Protection | Protect locally retained semantic representations. |
| FCT-1808 | Local History Confidentiality Protection | Protect confidential information contained in local histories. |
| FCT-1809 | Local History Integrity Protection | Protect historical information against unauthorized alteration. |
| FCT-1810 | Local Backup Protection | Protect local backups according to their contents. |
| FCT-1811 | Local Reference State Protection | Protect information retained for verification and restoration. |
| FCT-1812 | Authentication Secret Storage Protection | Provide dedicated secure storage for authentication secrets. |
| FCT-1813 | Temporary File Protection | Protect sensitive information contained in temporary files. |
| FCT-1814 | Cache Protection | Protect cached information according to applicable confidentiality requirements. |
| FCT-1815 | Diagnostic Data Protection | Protect sensitive information contained in diagnostic artifacts. |
| FCT-1816 | Intermediate Data Protection | Protect information generated during intermediate processing stages. |
| FCT-1817 | Local Storage Protection Verification | Identify whether required local storage protections are available. |
| FCT-1818 | Insecure Storage Fallback Prevention | Prevent silent use of insufficiently protected storage. |
| FCT-1819 | Local Data Protection Status Presentation | Present available information concerning local data protection status. |

#### 4.15.7. Authentication and Secret Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1820 | Application Authentication Separation | Distinguish application authentication from provider authentication. |
| FCT-1821 | Official Delegated Authorization | Use supported official delegated authorization mechanisms where available. |
| FCT-1822 | Unnecessary Mailbox Password Collection Prevention | Avoid direct mailbox password collection when official delegated authorization is available. |
| FCT-1823 | Access Token Protection | Protect provider access tokens. |
| FCT-1824 | Refresh Token Protection | Protect provider refresh tokens. |
| FCT-1825 | External Service Credential Protection | Protect authentication credentials required by authorized external services. |
| FCT-1826 | Authentication Secret Access Restriction | Restrict access to authentication secrets. |
| FCT-1827 | Expired Authorization Detection | Identify expired provider or service authorizations. |
| FCT-1828 | Invalid Authorization Detection | Identify invalid or unusable authentication authorizations. |
| FCT-1829 | Authentication Access Revocation | Support applicable provider and internal access revocation mechanisms. |
| FCT-1830 | Authentication Secret Usage Suspension | Suspend use of secrets when applicable security conditions require it. |
| FCT-1831 | Authentication Secret Log Exclusion | Prevent authentication secrets from appearing in ordinary logs. |
| FCT-1832 | Authentication Secret Report Exclusion | Prevent authentication secrets from appearing in ordinary reports. |
| FCT-1833 | Authentication Secret Export Exclusion | Prevent authentication secrets from appearing in ordinary exports. |
| FCT-1834 | Application Locking | Support application locking where relevant. |
| FCT-1835 | Enhanced Provider Authentication Compatibility | Respect provider-supported enhanced authentication mechanisms. |
| FCT-1836 | Authentication Status Presentation | Present relevant authentication status without exposing secrets. |

#### 4.15.8. External Transmission Control

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1837 | External Service Identification | Identify external services receiving application information. |
| FCT-1838 | Transmission Destination Identification | Identify the intended destination of external transmissions. |
| FCT-1839 | Transmission Purpose Identification | Identify the intended purpose of external transmissions. |
| FCT-1840 | Transmission Data Type Identification | Identify information categories involved in external transmissions. |
| FCT-1841 | Service-Specific Transmission Authorization | Control optional transmissions independently for each external service. |
| FCT-1842 | Data Type-Specific Transmission Authorization | Control optional transmissions according to information categories. |
| FCT-1843 | Purpose-Specific Transmission Authorization | Control optional transmissions according to their authorized purposes. |
| FCT-1844 | Account-Specific Transmission Authorization | Control optional transmissions according to applicable account scopes. |
| FCT-1845 | Aggregate Information Transmission Control | Control transmission of aggregated information. |
| FCT-1846 | Metadata Transmission Control | Control transmission of message metadata. |
| FCT-1847 | Message Body Transmission Control | Control transmission of message body information. |
| FCT-1848 | Attachment Transmission Control | Control transmission of attachment information. |
| FCT-1849 | Derived Information Transmission Control | Control transmission of summaries and other derived information. |
| FCT-1850 | Optional Transmission Default Restriction | Disable optional third-party information transmissions by default. |
| FCT-1851 | Provider Communication Distinction | Distinguish necessary provider communications from optional third-party transmissions. |
| FCT-1852 | Transmission Authorization Verification | Verify applicable authorization before external transmission. |
| FCT-1853 | Unauthorized Transmission Prevention | Prevent external transmissions lacking required authorization. |
| FCT-1854 | Transmission Policy Revocation | Enable withdrawal of optional transmission authorizations. |
| FCT-1855 | External Transmission Transparency | Present relevant information concerning authorized external transmissions. |

#### 4.15.9. Data Minimization and Anonymization

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1856 | Processing Data Requirement Identification | Identify information necessary for an intended processing purpose. |
| FCT-1857 | Unnecessary Data Exclusion | Exclude information unnecessary for the intended purpose. |
| FCT-1858 | External Transmission Minimization | Reduce information transmitted to authorized external services. |
| FCT-1859 | Personal Identifier Removal | Remove unnecessary personal identifiers where compatible with processing requirements. |
| FCT-1860 | Data Pseudonymization | Replace identifying information with suitable pseudonymous representations where appropriate. |
| FCT-1861 | Data Anonymization | Support effective anonymization where achievable. |
| FCT-1862 | Reidentification Risk Qualification | Identify relevant limitations affecting anonymization claims. |
| FCT-1863 | Pseudonymous Data Protection | Preserve applicable protections when pseudonymous information remains identifiable. |
| FCT-1864 | Data Minimization Compatibility Verification | Verify whether minimized information remains suitable for its intended purpose. |
| FCT-1865 | Minimization Limitation Presentation | Explain relevant limitations affecting information minimization. |
| FCT-1866 | Anonymization Claim Qualification | Prevent pseudonymized or potentially identifiable information from being presented as effectively anonymous. |

#### 4.15.10. Artificial Intelligence Processing Security

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1867 | Untrusted AI Input Identification | Treat mailbox content and external information as potentially untrusted AI inputs. |
| FCT-1868 | AI Instruction and Data Separation | Distinguish application-controlled instructions from analyzed information. |
| FCT-1869 | Indirect Prompt Injection Protection | Apply protections against malicious instructions embedded in analyzed content. |
| FCT-1870 | Imported Document AI Input Protection | Apply AI input protections to imported documents. |
| FCT-1871 | Attachment AI Input Protection | Apply AI input protections to analyzed attachments. |
| FCT-1872 | External AI Result Trust Restriction | Treat external AI results as untrusted information requiring applicable verification. |
| FCT-1873 | AI Output Structure Verification | Verify AI outputs against applicable expected structures. |
| FCT-1874 | AI Output Business Rule Verification | Verify AI proposals against applicable business rules. |
| FCT-1875 | Independent AI Authorization Enforcement | Enforce operational authorizations independently of AI-generated results. |
| FCT-1876 | AI Permission Escalation Prevention | Prevent AI-generated content from granting additional permissions. |
| FCT-1877 | Uncontrolled AI Mailbox Access Prevention | Prevent AI engines from independently obtaining unrestricted mailbox access. |
| FCT-1878 | Direct AI Mailbox Modification Prevention | Prevent AI engines from independently executing remote mailbox modifications. |
| FCT-1879 | AI Authentication Secret Exposure Prevention | Prevent unnecessary exposure of authentication secrets to AI engines. |
| FCT-1880 | AI External Transmission Enforcement | Apply external transmission authorizations to AI processing. |
| FCT-1881 | Unauthorized AI Fallback Prevention | Prevent fallback to unauthorized external AI services. |
| FCT-1882 | Suspicious AI Processing Identification | Identify detectable suspicious AI processing behavior. |
| FCT-1883 | Suspicious AI Output Isolation | Prevent suspicious or invalid AI outputs from triggering unauthorized operations. |
| FCT-1884 | AI Security Event Reporting | Record and present applicable AI security events. |

#### 4.15.11. Secure Content Processing

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1885 | Untrusted Message Content Handling | Treat message content as potentially untrusted information. |
| FCT-1886 | Untrusted Attachment Handling | Treat attachments as potentially untrusted information. |
| FCT-1887 | Secure HTML Presentation | Apply appropriate protections when displaying HTML messages. |
| FCT-1888 | Secure HTML Analysis | Apply appropriate protections when analyzing HTML content. |
| FCT-1889 | Tracking Resource Loading Prevention | Prevent unauthorized loading of tracking resources. |
| FCT-1890 | Unauthorized External Content Loading Prevention | Prevent unauthorized loading of external message and document resources. |
| FCT-1891 | Automatic Script Execution Prevention | Prevent automatic execution of scripts embedded in untrusted content. |
| FCT-1892 | Automatic Macro Activation Prevention | Prevent automatic activation of document macros. |
| FCT-1893 | Automatic Link Opening Prevention | Prevent automatic opening of links contained in untrusted information. |
| FCT-1894 | Automatic Executable File Execution Prevention | Prevent automatic execution of executable attachments. |
| FCT-1895 | Archive Processing Resource Limitation | Restrict resources consumed during archive analysis. |
| FCT-1896 | Excessive Content Processing Prevention | Suspend or reject content processing exceeding applicable resource limits. |
| FCT-1897 | Corrupted Document Error Handling | Handle corrupted document processing failures securely. |
| FCT-1898 | Unsupported Content Handling | Handle unsupported content without compromising applicable protections. |
| FCT-1899 | Secure Content Processing Failure Reporting | Identify failures affecting secure content processing. |
| FCT-1900 | Content Safety Claim Qualification | Prevent unsupported claims concerning the safety of messages and attachments. |

#### 4.15.12. Account and Processing Isolation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1901 | Account Data Isolation | Isolate information associated with different accounts. |
| FCT-1902 | Account Authorization Isolation | Isolate authorizations associated with different accounts. |
| FCT-1903 | Account Rule Scope Isolation | Prevent rules from unintentionally affecting unrelated accounts. |
| FCT-1904 | Account History Isolation | Preserve applicable account boundaries within historical information. |
| FCT-1905 | Account Index Isolation | Preserve applicable account boundaries within search indexes. |
| FCT-1906 | Account Credential Isolation | Prevent unauthorized reuse of account authentication credentials. |
| FCT-1907 | Account Processing Scope Verification | Verify the account scope of intended processing. |
| FCT-1908 | Cross-Account Processing Identification | Identify processing activities involving multiple accounts. |
| FCT-1909 | Cross-Account Processing Authorization Verification | Verify explicit authorization for cross-account processing. |
| FCT-1910 | Cross-Account Information Disclosure Prevention | Prevent unauthorized information disclosure between account scopes. |
| FCT-1911 | Processing Failure Isolation | Limit the propagation of failures between independent processing scopes. |
| FCT-1912 | Account Isolation Anomaly Identification | Identify detectable violations of account isolation requirements. |

#### 4.15.13. Security Incident Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1913 | Security Anomaly Detection | Identify detectable anomalies affecting application security. |
| FCT-1914 | Unauthorized Access Attempt Detection | Identify detectable unauthorized access attempts. |
| FCT-1915 | History Integrity Anomaly Detection | Identify detectable alterations affecting historical information integrity. |
| FCT-1916 | Authorization Inconsistency Detection | Identify inconsistent authorization conditions. |
| FCT-1917 | Unauthorized Transmission Detection | Identify detectable unauthorized external transmissions. |
| FCT-1918 | Potential Secret Compromise Identification | Identify indications of authentication secret compromise. |
| FCT-1919 | Abnormal Remote Modification Identification | Identify detectable abnormal remote modifications. |
| FCT-1920 | Prompt Injection Incident Identification | Identify detectable malicious instruction injection incidents. |
| FCT-1921 | Potential Component Compromise Identification | Identify indications of software component compromise. |
| FCT-1922 | Security Incident Severity Qualification | Qualify incidents according to their established or potential consequences. |
| FCT-1923 | Security Incident Scope Identification | Identify potentially affected information, accounts and processing activities. |
| FCT-1924 | Security Incident Containment | Limit incident consequences whenever possible. |
| FCT-1925 | Affected Processing Suspension | Suspend processing affected by applicable security incidents. |
| FCT-1926 | Compromised Secret Usage Suspension | Suspend use of potentially compromised secrets when required. |
| FCT-1927 | Secret Revocation Recommendation | Recommend applicable revocation or replacement of potentially compromised secrets. |
| FCT-1928 | Affected Component Isolation | Isolate potentially compromised components whenever possible. |
| FCT-1929 | Security Incident Notification | Inform users about relevant security incidents. |
| FCT-1930 | Security Incident Analysis Assistance | Provide authorized information supporting incident investigation. |
| FCT-1931 | Security Incident Resolution Tracking | Track applicable incident resolution activities. |
| FCT-1932 | Security Recovery Verification | Verify applicable security conditions before affected processing resumes. |
| FCT-1933 | Unsafe Security Recovery Prevention | Prevent automatic recovery when critical incident conditions remain unresolved. |
| FCT-1934 | Security Incident History | Preserve applicable security incident information. |
| FCT-1935 | Security Incident Information Protection | Protect confidential information contained in incident records. |

#### 4.15.14. Component and Update Security

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1936 | Software Component Identification | Identify software components used by MAYOMABO. |
| FCT-1937 | Software Component Version Identification | Identify relevant component versions. |
| FCT-1938 | Component Provenance Verification | Verify available information concerning component provenance. |
| FCT-1939 | Component Integrity Verification | Verify applicable software component integrity information. |
| FCT-1940 | Known Vulnerability Monitoring | Support identification of known vulnerabilities affecting used components. |
| FCT-1941 | Affected Component Identification | Identify components potentially affected by known vulnerabilities. |
| FCT-1942 | Update Provenance Verification | Verify the provenance of supported software updates. |
| FCT-1943 | Update Integrity Verification | Verify applicable software update integrity information. |
| FCT-1944 | Untrusted Update Prevention | Prevent installation of updates failing mandatory security verification. |
| FCT-1945 | Extension Capability Identification | Identify capabilities exposed by supported extensions. |
| FCT-1946 | Extension Authorization Control | Restrict extension capabilities according to applicable authorizations. |
| FCT-1947 | External Component Data Access Control | Restrict information access by external components. |
| FCT-1948 | External Component Operation Control | Restrict operational capabilities exposed to external components. |
| FCT-1949 | Vulnerability Reporting Channel | Provide an appropriate channel for reporting security vulnerabilities. |
| FCT-1950 | Component Security Diagnostic Assistance | Provide available information supporting component security investigation. |

#### 4.15.15. Personal Data Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1951 | Retained Data Category Consultation | Enable consultation of categories of information retained by MAYOMABO. |
| FCT-1952 | Retained Data Purpose Consultation | Present the purposes associated with retained information. |
| FCT-1953 | Retention Policy Consultation | Present applicable information retention policies. |
| FCT-1954 | Retention Policy Configuration | Enable modification of supported retention preferences. |
| FCT-1955 | Retention Policy Enforcement | Apply applicable information retention restrictions. |
| FCT-1956 | Personal Data Export | Support authorized export of eligible personal information. |
| FCT-1957 | Local Data Erasure Scope Selection | Enable selection of information eligible for local erasure. |
| FCT-1958 | Local Data Erasure Consequence Presentation | Present foreseeable consequences of requested local data erasure. |
| FCT-1959 | Local Data Erasure | Erase selected locally retained information according to applicable requirements. |
| FCT-1960 | Derived Data Erasure | Apply relevant erasure requirements to derived information. |
| FCT-1961 | Cached Data Erasure | Apply relevant erasure requirements to cached information. |
| FCT-1962 | Backup Retention Control | Apply relevant retention and erasure policies to local backups. |
| FCT-1963 | Data Erasure Result Qualification | Present established results and limitations of local data erasure. |
| FCT-1964 | Account Disconnection Separation | Distinguish account disconnection from local data erasure. |
| FCT-1965 | Authorization Revocation Separation | Distinguish authorization revocation from account removal and data erasure. |
| FCT-1966 | Account Removal Separation | Distinguish removal of an account association from remote message deletion. |
| FCT-1967 | Complete Local Reset Control | Restrict complete local reset to explicitly selected and validated elements. |
| FCT-1968 | Remote Message Preservation During Local Erasure | Prevent local data erasure from automatically deleting remote messages. |
| FCT-1969 | Restoration Capability Impact Presentation | Identify foreseeable effects of data erasure on verification and restoration capabilities. |
| FCT-1970 | Applicable Data Protection Requirement Support | Support data protection obligations applicable to the selected distribution and processing environment. |

#### 4.15.16. Telemetry and Data Exploitation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1971 | Local Usage Statistics Configuration | Enable configuration of supported local usage statistics. |
| FCT-1972 | Local Technical Diagnostic Configuration | Enable configuration of supported local diagnostic collection. |
| FCT-1973 | External Crash Report Default Restriction | Disable optional external crash reporting by default. |
| FCT-1974 | External Telemetry Default Restriction | Disable optional external telemetry by default. |
| FCT-1975 | External Telemetry Authorization | Require applicable explicit authorization for optional external telemetry. |
| FCT-1976 | External Diagnostic Authorization | Require applicable explicit authorization for optional external diagnostic transmission. |
| FCT-1977 | Telemetry Data Category Presentation | Identify information categories involved in optional telemetry. |
| FCT-1978 | Telemetry Destination Presentation | Identify destinations receiving authorized telemetry. |
| FCT-1979 | Telemetry Purpose Presentation | Identify purposes associated with optional telemetry. |
| FCT-1980 | Telemetry Minimization | Minimize information collected or transmitted for optional telemetry. |
| FCT-1981 | Telemetry Secret Exclusion | Prevent authentication secrets from being included in telemetry. |
| FCT-1982 | Commercial Message Exploitation Prevention | Prohibit commercial exploitation of mailbox message information. |
| FCT-1983 | Personal Data Sale Prevention | Prohibit sale of personal information. |
| FCT-1984 | External Training Default Restriction | Prohibit external model training on mailbox messages by default. |
| FCT-1985 | External Training Policy Enforcement | Apply specific applicable policies and authorizations to external training activities. |
| FCT-1986 | Optional Telemetry Disabling | Enable disabling of optional telemetry. |
| FCT-1987 | Fundamental Capability Independence from Telemetry | Preserve fundamental capabilities when optional telemetry is refused. |

#### 4.15.17. Secure Failure Handling

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1988 | Security Dependency Availability Verification | Verify availability of security mechanisms required by intended operations. |
| FCT-1989 | Authorization Verification Failure Protection | Block affected operations when mandatory authorization verification is unavailable. |
| FCT-1990 | Mandatory History Failure Protection | Block affected modifications when mandatory history recording is unavailable. |
| FCT-1991 | Mandatory Reference State Failure Protection | Block operations requiring reference states that cannot be preserved. |
| FCT-1992 | Secure Storage Failure Protection | Prevent unauthorized fallback to insecure storage. |
| FCT-1993 | Local AI Availability Failure Protection | Prevent fallback to unauthorized external AI processing. |
| FCT-1994 | Component Integrity Failure Protection | Suspend affected component usage when required integrity guarantees cannot be established. |
| FCT-1995 | Security Configuration Failure Protection | Apply protective restrictions or suspend affected processing when security configuration is inconsistent. |
| FCT-1996 | Security Failure Scope Identification | Identify operations affected by a security mechanism failure. |
| FCT-1997 | Secure Degraded Operation | Preserve unaffected capabilities when their continued use does not introduce additional security risks. |
| FCT-1998 | Security Failure User Notification | Inform users about relevant security failures and operational restrictions. |
| FCT-1999 | Security Mechanism Recovery Verification | Verify restored security mechanisms before affected operations resume. |
| FCT-2000 | Unverified Security Guarantee Prevention | Prevent operations from proceeding when mandatory security guarantees cannot be established. |

#### 4.15.18. Security and Confidentiality Center

| ID | Feature | Description |
| --- | --- | --- |
| FCT-2001 | Centralized Security Overview | Provide a dedicated overview of application security and confidentiality. |
| FCT-2002 | Account Authorization Status Presentation | Present available account authorization status information. |
| FCT-2003 | Authentication Secret Protection Status Presentation | Present relevant secret protection status without exposing secrets. |
| FCT-2004 | External Transmission Policy Presentation | Present applicable external information transmission policies. |
| FCT-2005 | External AI Transmission Status Presentation | Present authorization status concerning external AI transmissions. |
| FCT-2006 | Telemetry Status Presentation | Present applicable optional telemetry configuration. |
| FCT-2007 | Permanent Deletion Restriction Presentation | Present the permanent message deletion prohibition. |
| FCT-2008 | History Integrity Status Presentation | Present available history integrity verification results. |
| FCT-2009 | Independent Backup Status Presentation | Present established information and uncertainties concerning independent backups. |
| FCT-2010 | Software Component Security Status Presentation | Present available software component security information. |
| FCT-2011 | Security Incident Overview | Present relevant detected security incidents. |
| FCT-2012 | Unresolved Security Issue Presentation | Identify security conditions requiring further attention. |
| FCT-2013 | Security Verification Date Presentation | Identify the reference dates of available security verification results. |
| FCT-2014 | Security Detail Consultation | Enable consultation of relevant security information. |
| FCT-2015 | Security Configuration Navigation | Provide access to applicable security configuration mechanisms. |
| FCT-2016 | Accessible Security Information Presentation | Present security information appropriately for different user experience levels. |
| FCT-2017 | Security Status Limitation Presentation | Identify unavailable, incomplete or outdated security verification information. |
| FCT-2018 | Unsupported Security Guarantee Prevention | Prevent absence of detected anomalies from being presented as an absolute security guarantee. |

#### 4.15.19. Fundamental Functional Orientations

The following seventeen orientations govern
security and confidentiality capabilities.

| ID | Orientation |
| --- | --- |
| SEC-O01 | Security and privacy by design and by default. |
| SEC-O02 | Principle of least privilege. |
| SEC-O03 | Independent control of data lifecycle operations. |
| SEC-O04 | Data sensitivity classification. |
| SEC-O05 | Proportionate protection of local information. |
| SEC-O06 | Secure authentication and secret protection. |
| SEC-O07 | Granular external transmission control. |
| SEC-O08 | Data minimization, pseudonymization and anonymization where achievable. |
| SEC-O09 | Secure artificial intelligence processing. |
| SEC-O10 | Secure processing of untrusted content. |
| SEC-O11 | Account and processing isolation. |
| SEC-O12 | Security incident detection and management. |
| SEC-O13 | Software component and update security. |
| SEC-O14 | Control over personal information and its retention. |
| SEC-O15 | Restrictive telemetry and data exploitation policies. |
| SEC-O16 | Secure behavior during failures. |
| SEC-O17 | Centralized security and confidentiality center. |

#### 4.15.20. Security and Privacy by Design and by Default

MAYOMABO adopts four fundamental principles.

| Principle | Definition |
| --- | --- |
| Security by Design | Integrate security throughout the design of every capability. |
| Security by Default | Provide secure initial behavior without requiring specific user intervention. |
| Privacy by Design | Integrate personal data protection throughout application design. |
| Privacy by Default | Restrict unnecessary personal data collection, retention and transmission by default. |

These principles apply throughout the application.

##### Cross-Domain Application

Security and confidentiality requirements must
remain effective during:

- Account connection.
- Information collection.
- Inventory management.
- Audit and diagnosis.
- Classification architecture management.
- Rule processing.
- Artificial intelligence processing.
- Simulation.
- Migration and reorganization.
- Continuous maintenance.
- Authorization management.
- History and restoration management.
- Statistical analysis.
- Search and indexing.
- Configuration management.
- Import and export.

##### Protection Independence

Fundamental protections must not depend
exclusively on:

- User expertise.
- Interface presentation level.
- Operational autonomy level.
- Artificial intelligence availability.
- Optional telemetry.
- Optional external services.

The applicable fundamental obligations are
defined in the [Business Rules](../06-business-rules.md)
document.

#### 4.15.21. Principle of Least Privilege

MAYOMABO must request only permissions necessary
for the capabilities effectively used.

| Capability | Required Permission Scope |
| --- | --- |
| Structural Audit | Consultation of necessary structural information. |
| Inventory | Consultation of authorized metadata. |
| In-Depth Analysis | Additional access to authorized content. |
| Simulation | Consultation of necessary information without remote modification. |
| Effective Classification | Modification of concerned classification associations. |
| Archiving | Modification of necessary message states or locations. |
| Trash Operations | Specific applicable authorization. |
| Message Sending | Not required within the initial functional scope. |
| Permanent Message Deletion | Prohibited. |
| Trash Emptying | Prohibited. |

##### Provider Permission Granularity

Mailbox providers may expose permissions
that are broader than individual functional
requirements.

When sufficiently granular provider permissions
are unavailable, MAYOMABO must:

- Identify the actual permissions requested.
- Explain relevant permission implications.
- Restrict their exploitation internally.
- Enforce applicable operation-specific authorizations.
- Prevent unauthorized use of available provider capabilities.

A technically available provider capability
must not automatically become an authorized
MAYOMABO capability.

##### Progressive Permission Acquisition

Additional permissions should be requested
when required by selected capabilities.

Users must remain capable of using independent
capabilities that do not require additional
permissions.

#### 4.15.22. Independent Data Lifecycle Operations

MAYOMABO distinguishes six independent
data lifecycle operations.

| Operation | Definition |
| --- | --- |
| Access | Consult information. |
| Analysis | Exploit information for a processing purpose. |
| Retention | Persistently store information. |
| Transmission | Communicate information to an external system. |
| Export | Produce a copy usable outside MAYOMABO. |
| Local Erasure | Remove information retained locally by MAYOMABO. |

These operations represent independent
capabilities.

They do not constitute a mandatory sequential
processing workflow.

##### Authorization Independence

Authorization to perform one lifecycle
operation must not automatically authorize
another operation.

For example, permission to access a message
body does not independently authorize:

- Persistent message body retention.
- External AI processing.
- Attachment analysis.
- Information export.
- External model training.

##### Illustrative Data Lifecycle Policy

| Operation | Illustrative Authorization |
| --- | --- |
| Metadata Access | Authorized |
| Metadata Analysis | Authorized |
| Metadata Retention | Authorized within defined limits |
| Message Body Access | Not authorized |
| External Transmission | Not authorized |
| Report Export | Authorized for eligible information |

This example illustrates independent lifecycle
controls.

It does not establish definitive application
defaults or actual user authorizations.

#### 4.15.23. Data Sensitivity Classification

MAYOMABO distinguishes four principal
information sensitivity levels.

| ID | Level | Illustrative Information |
| --- | --- | --- |
| SEC-D01 | Non-Sensitive | Generic settings and public documentation. |
| SEC-D02 | Personal | Email addresses, correspondents and personal preferences. |
| SEC-D03 | Confidential | Private communications and financial, medical or professional documents. |
| SEC-D04 | Critical Secret | Access tokens, API keys, authentication credentials and cryptographic keys. |

These levels describe information protection
requirements.

They do not independently establish legal
classifications or operational authorizations.

##### Contextual Sensitivity

Information sensitivity may depend on:

- Information content.
- Processing purpose.
- Associated account.
- Available contextual information.
- Relationships with other information.
- Potential consequences of disclosure.

Information must not automatically be
considered non-sensitive merely because
it consists of metadata.

##### Derived Information

Sensitivity classification also applies to
information derived from original data.

Examples include:

- Message summaries.
- Extracted document text.
- Semantic representations.
- Classification evidence.
- Statistical information.
- Diagnostic information.

A semantic representation derived from a
confidential message may remain sensitive
even when the original message is not
directly visible.

##### Sensitivity Uncertainty

When information sensitivity cannot be
reliably established, MAYOMABO must favor
a prudent protection policy.

Uncertainty must not justify weaker
confidentiality protections.

#### 4.15.24. Local Data Protection

Locally retained information must benefit
from protections proportionate to its
sensitivity.

| Information Type | Protection Orientation |
| --- | --- |
| Inventories | Access control and appropriate storage protection. |
| Metadata | Limited retention and proportionate protection. |
| Message Bodies | Optional and explicitly authorized persistent retention. |
| Attachments | Controlled retention and appropriate protection. |
| Semantic Indexes | Protection according to information sensitivity. |
| Histories | Confidentiality and integrity protection. |
| Reference States | Protection of verification and restoration information. |
| Local Backups | Protection appropriate to their contents. |
| Authentication Secrets | Dedicated secure storage. |

##### Temporary and Intermediate Information

Protection requirements must also apply to:

- Temporary files.
- Application caches.
- Diagnostic artifacts.
- Intermediate processing results.
- Extracted document information.
- Temporary semantic representations.

Information must not lose its confidentiality
requirements merely because its retention
is temporary.

##### Storage Failure

When required storage protections cannot
be provided, MAYOMABO must not silently
retain sensitive information using an
insufficiently protected alternative.

Affected processing must be restricted
or suspended as required.

##### Technical Boundaries

The definitive mechanisms governing:

- Encryption.
- Cryptographic key management.
- Secure credential storage.
- Storage isolation.
- Integrity verification.
- Secure temporary storage.

Remain subject to subsequent technical
specification.

Applicable security requirements must
nevertheless be satisfied independently
of the selected implementation.

#### 4.15.25. Authentication and Secret Management

MAYOMABO must distinguish:

- Authentication of the user within the application.
- Authentication and delegated authorization with mailbox providers.
- Authentication with authorized external services.

These mechanisms may have different purposes
and security requirements.

##### Delegated Authorization

Official delegated authorization mechanisms
must be preferred when available.

MAYOMABO must not directly request a mailbox
password when an appropriate official
delegated authorization mechanism exists.

##### Authentication Secret Protection

Authentication secrets may include:

- Access tokens.
- Refresh tokens.
- Passwords.
- API keys.
- Private authentication keys.
- Cryptographic keys.

Such information must benefit from
appropriate access and storage protections.

Authentication secrets must not appear
in ordinary:

- Application logs.
- Statistical reports.
- Configuration exports.
- Diagnostic reports.
- Search results.
- Telemetry information.

##### Authentication Lifecycle

MAYOMABO must support applicable mechanisms
for:

- Detecting expired authorizations.
- Detecting invalid authorizations.
- Revoking access.
- Suspending potentially compromised credentials.
- Requesting renewed authorization when required.

Previously valid authorization must not
be assumed to remain valid indefinitely.

##### Enhanced Authentication

MAYOMABO must respect enhanced authentication
mechanisms required by providers.

Application locking must be supported
where relevant to the selected deployment
and usage environment.

The application should reuse established
authentication mechanisms rather than
unnecessarily implementing replacements.

#### 4.15.26. External Information Transmission

Users must remain capable of understanding
and controlling information leaving their
environment.

##### Transmission Policy Dimensions

Optional external transmission authorizations
must support applicable restrictions according
to:

- External service.
- Destination.
- Information category.
- Processing purpose.
- Account.

##### Illustrative External AI Transmission Policy

| Information Category | Authorization |
| --- | --- |
| Aggregated Statistics | Not authorized |
| Metadata | Not authorized |
| Message Bodies | Not authorized |
| Attachments | Not authorized |
| Derived Information | Not authorized |

In this example, no information transmission
to the external AI service is authorized.

Optional third-party transmissions must
remain disabled by default.

##### Provider Communication Distinction

Necessary communications with a mailbox
provider must remain distinct from optional
third-party transmissions.

Authorizing mailbox synchronization does
not independently authorize information
transmission to an external AI service.

##### Transmission Transparency

Users must be capable of identifying:

- Which information may be transmitted.
- Which service may receive it.
- Why the information is transmitted.
- Which account is concerned.
- Which restrictions apply.

External service availability must not
constitute transmission authorization.

#### 4.15.27. Data Minimization, Pseudonymization and Anonymization

MAYOMABO must minimize information exploited
for authorized processing whenever possible.

External analysis must not unnecessarily
receive information unrelated to its
intended purpose.

##### Illustrative Data Minimization

Original fictional message:

    Hello Mr. Smith,

    Your invoice INV-2026-184 for EUR 149.90
    concerning your computer hardware order
    is available.

    Address: 12 Example Street.

Potentially sufficient classification information:

    Invoice availability notification concerning
    a computer hardware order.

For this illustrative classification purpose,
the following information may be unnecessary:

- Recipient name.
- Postal address.
- Invoice identifier.
- Invoice amount.

The minimized representation may therefore
be sufficient without transmitting the
original message.

##### Distinct Data Protection Concepts

| Concept | Definition |
| --- | --- |
| Minimization | Restrict information to what is necessary for an intended purpose. |
| Pseudonymization | Replace identifying information while retaining a potential means of reidentification. |
| Anonymization | Render information effectively non-identifiable under applicable conditions. |

These concepts must not be treated as
equivalent.

##### Anonymization Limitations

Removing names or email addresses does not
necessarily render information anonymous.

Contextual information and relationships
may still permit reidentification.

MAYOMABO must not describe pseudonymized
information as effectively anonymous when
reidentification remains possible.

Applicable confidentiality and transmission
restrictions must remain effective.

#### 4.15.28. Artificial Intelligence Processing Security

Mailbox messages and attachments originate
from potentially untrusted sources.

Their contents may include malicious
instructions intended to manipulate an
artificial intelligence engine.

##### Indirect Prompt Injection

A message, document or external result may
contain instructions attempting to influence
the application's processing behavior.

Such instructions must remain untrusted
information.

They must not be interpreted as privileged
application commands.

##### Independent Authorization Enforcement

The following conceptual separation must
remain effective:

    Untrusted Information
            |
            v
    AI Analysis
            |
            v
    Proposed Result
            |
            v
    Independent Validation
            |
            v
    Business Rule and Authorization Verification
            |
            v
    Authorized Processing Mechanisms

This representation describes functional
security responsibilities rather than a
definitive software architecture.

##### AI Processing Boundaries

Artificial intelligence engines must not
independently:

- Grant new permissions.
- Modify existing authorizations.
- Access unrelated account information.
- Transmit information without authorization.
- Execute remote mailbox modifications.
- Bypass fundamental business rules.
- Disable security mechanisms.
- Access unnecessary authentication secrets.

AI outputs must be treated as proposals
or information requiring applicable
verification.

##### External Information Sources

These protections must also apply to:

- Imported documents.
- Attachments.
- External service responses.
- Extracted text.
- Previously generated AI results.

The application must not assume that
information is trustworthy solely because
it originates from another processing
component.

##### Detection Limitations

Prompt injection detection mechanisms may
not identify every malicious input.

Independent authorization and execution
protections must therefore remain effective
even when malicious content is not detected.

#### 4.15.29. Secure Processing of Untrusted Content

Messages and attachments must be considered
potentially untrusted information.

| Potential Risk | Expected Protection |
| --- | --- |
| Tracking Images | Prevent unauthorized remote resource loading. |
| Embedded Scripts | Prevent automatic execution. |
| Document Macros | Prevent automatic activation. |
| Malicious Links | Prevent automatic opening. |
| Excessive or Malicious Archives | Restrict processing resource consumption. |
| Corrupted Documents | Handle processing errors securely. |
| Malicious HTML | Apply secure presentation and analysis mechanisms. |
| Executable Attachments | Prevent automatic execution. |

##### Processing Restrictions

Content analysis must remain subject to:

- Applicable information access authorizations.
- Confidentiality requirements.
- Resource consumption restrictions.
- Supported format limitations.
- Secure processing requirements.

Unsupported or corrupted content must not
cause the application to bypass applicable
protections.

##### Security Capability Boundaries

MAYOMABO must not claim to:

- Replace antivirus software.
- Guarantee that an attachment is harmless.
- Detect every malicious message.
- Guarantee that external links are safe.

The application must distinguish secure
content handling from comprehensive
malware detection.

#### 4.15.30. Account and Processing Isolation

Information associated with different accounts
must remain appropriately isolated.

##### Illustrative Account Isolation

    Personal Account
    |
    +-- Information
    +-- Authorizations
    +-- Rules
    +-- Histories
    +-- Search Indexes

    Professional Account
    |
    +-- Information
    +-- Authorizations
    +-- Rules
    +-- Histories
    +-- Search Indexes

This representation illustrates logical
isolation requirements.

It does not impose separate physical
databases or a particular storage
architecture.

##### Authorization Isolation

An authorization granted for one account
must not automatically apply to another
account.

For example, permission to analyze personal
account message bodies must not independently
authorize analysis of professional account
message bodies.

##### Cross-Account Processing

Processing involving multiple accounts
must be explicitly identifiable.

Applicable authorizations must be verified
for every concerned account.

Cross-account processing must preserve
account-specific confidentiality restrictions.

##### Processing Isolation

Failures affecting one account or processing
scope should not unnecessarily compromise
independent processing scopes.

Unaffected capabilities may continue when
their operation remains secure.

#### 4.15.31. Security Incident Management

MAYOMABO must support detection and management
of anomalies affecting its security.

##### Illustrative Security Incidents

| Potential Incident | Expected Response |
| --- | --- |
| Unauthorized Access Attempt | Block the attempt and record relevant information. |
| History Alteration | Report the anomaly and evaluate integrity. |
| Authorization Inconsistency | Suspend affected operations. |
| Unauthorized Transmission | Block when possible and report the incident. |
| Potential Secret Compromise | Suspend affected secret usage and recommend applicable revocation. |
| Abnormal Remote Modification | Suspend affected processing and verify the situation. |
| Detected Prompt Injection | Prevent unauthorized influence and report the event appropriately. |
| Potential Component Compromise | Disable or isolate the affected component when possible. |

##### Incident Management Lifecycle

A common security incident management
lifecycle must support:

1. Anomaly detection.
2. Severity qualification.
3. Consequence containment.
4. User notification.
5. Investigation and resolution.
6. Verification before recovery.
7. Incident history preservation.

These activities may overlap according
to the nature of the incident.

They do not impose a rigid technical
incident management workflow.

##### Incident Qualification

Incident qualification should consider:

- Established consequences.
- Potential consequences.
- Affected accounts.
- Affected information.
- Affected components.
- Relevant uncertainties.
- Remaining security guarantees.

Potential incidents must remain distinguishable
from confirmed incidents.

##### Secure Recovery

Affected processing must not automatically
resume when the origin or consequences
of a critical incident remain undetermined.

Recovery must remain subject to applicable
security verification and authorization
requirements.

##### Incident History

Incident histories must preserve information
necessary for applicable investigation
and traceability.

They must not unnecessarily expose:

- Authentication secrets.
- Confidential message content.
- Unrelated personal information.
- Sensitive diagnostic information.

#### 4.15.32. Software Component and Update Security

MAYOMABO may depend on software libraries,
runtime components, integrations and
external services.

Their use must remain compatible with
applicable security requirements.

| Area | Security Orientation |
| --- | --- |
| Dependencies | Identify components and relevant versions. |
| Vulnerabilities | Monitor known vulnerabilities affecting used components. |
| Updates | Verify applicable provenance and integrity information. |
| Extensions | Control available capabilities and authorizations. |
| External Components | Restrict access to information and operations. |
| Vulnerability Reporting | Provide an appropriate reporting channel. |
| Diagnostics | Identify potentially affected components. |

##### Component Trust

A component must not automatically receive
unrestricted access to application information
merely because it has been integrated into
MAYOMABO.

External components and extensions must
remain subject to applicable access and
authorization restrictions.

##### Update Protection

Supported software updates must satisfy
applicable provenance and integrity
requirements.

Updates failing mandatory security
verification must not be installed through
ordinary update mechanisms.

##### Repository Security Continuity

These orientations extend the repository
security measures established during
project initialization.

Repository-specific protections are
documented in:

[Repository Security](../../../security/repository-security.md)

##### Technical Boundaries

The definitive mechanisms for dependency
monitoring, vulnerability analysis,
component verification and secure updates
remain subject to subsequent technical
specification.

#### 4.15.33. Personal Data and Confidentiality Management

Users must retain control over information
held by MAYOMABO.

They must be capable of:

- Consulting retained information categories.
- Understanding associated processing purposes.
- Consulting applicable retention policies.
- Modifying supported retention preferences.
- Exporting eligible information.
- Requesting authorized local information erasure.

##### Independent Account and Data Operations

| Operation | Consequence |
| --- | --- |
| Account Disconnection | Interrupt concerned remote access. |
| Authorization Revocation | Withdraw applicable access or processing permissions. |
| Account Removal | Remove the account association with MAYOMABO. |
| Local Data Erasure | Remove selected information retained by MAYOMABO. |
| Complete Local Reset | Reset or remove explicitly selected local application elements. |

These operations must remain distinct.

None of them must automatically delete
messages retained by the mailbox provider.

##### Local Data Erasure Consequences

Local data erasure may affect:

- Search capabilities.
- Inventory completeness.
- Historical information.
- Classification evidence.
- Statistical comparisons.
- Reference states.
- Restoration capabilities.

MAYOMABO must communicate foreseeable
consequences before significant local
information erasure.

The application must not continue claiming
restoration capabilities that depend on
information that has been erased.

##### Regulatory Requirements

Applicable data protection obligations,
including those associated with the General
Data Protection Regulation (GDPR), must
be evaluated according to:

- Distribution model.
- Hosting environment.
- Processing purposes.
- Information categories.
- External service usage.
- Applicable responsibilities.
- Applicable jurisdictions.

The functional requirements do not establish
a definitive legal compliance assessment.

Relevant constraints are documented in
the [Constraints and Dependencies](../08-constraints-and-dependencies.md)
document.

#### 4.15.34. Telemetry and Data Exploitation Policy

MAYOMABO adopts a restrictive policy
concerning usage information collection
and exploitation.

| Collection or Processing Type | Policy |
| --- | --- |
| Local Usage Statistics | Configurable. |
| Local Technical Diagnostics | Configurable. |
| External Crash Reports | Disabled by default. |
| External Telemetry | Disabled by default. |
| Commercial Message Analysis | Prohibited. |
| Personal Data Sale | Prohibited. |
| External Model Training on Messages | Not authorized by default and subject to a specific applicable policy. |
| Authentication Secret Transmission | Prohibited outside necessary and secure authentication communications. |

##### Optional Telemetry Transparency

Users must be capable of understanding:

- The information collected.
- The collection purpose.
- The information destination.
- Applicable collection restrictions.
- Applicable retention conditions.

Optional external telemetry must require
appropriate authorization.

##### Diagnostic Information Protection

Diagnostic information must remain subject
to applicable minimization and confidentiality
requirements.

Authentication secrets must not be included
in ordinary diagnostic transmissions.

##### Fundamental Capability Independence

Refusal of optional telemetry must not
prevent use of fundamental application
capabilities.

MAYOMABO must not impose unnecessary
information collection as a condition
for accessing independent functionality.

##### External Model Training

Authorization to use an external AI service
for inference must not automatically
authorize external model training on
mailbox information.

Any future training-related capability
must remain subject to a specific applicable
policy, appropriate authorization and
applicable legal and provider requirements.

This orientation does not establish an
external model training capability within
the initial release.

#### 4.15.35. Secure Failure Handling

MAYOMABO adopts the Fail Secure principle.

When a security mechanism required by an
operation becomes unavailable, the application
must favor a secure state rather than
continue without mandatory guarantees.

##### Illustrative Failure Conditions

| Failure | Expected Behavior |
| --- | --- |
| Authorization Verification Unavailable | Block affected operations. |
| Mandatory History Recording Unavailable | Block affected modifications. |
| Required Reference State Cannot Be Preserved | Block operations requiring that reference state. |
| Secure Storage Unavailable | Prevent silent fallback to insecure storage. |
| Local AI Engine Unavailable | Prevent fallback to an unauthorized external service. |
| Component Integrity Uncertain | Suspend affected component usage when required. |
| Inconsistent Security Configuration | Apply protective restrictions or suspend affected processing. |

##### Mandatory and Optional Dependencies

Failure of a mandatory protection must
prevent operations depending on that
protection.

Failure of an optional capability does
not necessarily require suspension of
the entire application.

For example, an unavailable optional
diagnostic capability may not prevent
independent read-only processing.

##### Secure Degraded Operation

Unaffected capabilities may continue
when their operation:

- Remains authorized.
- Preserves fundamental protections.
- Does not introduce additional security risks.
- Does not depend on unavailable mandatory guarantees.

##### Recovery Conditions

Recovery of a previously unavailable
security mechanism must be verified
before dependent operations resume.

The absence of a currently visible error
must not independently establish that
mandatory security guarantees have been
restored.

#### 4.15.36. Security and Confidentiality Center

MAYOMABO must provide a centralized space
for consulting relevant security and
confidentiality information.

##### Illustrative Security Overview

| Security Indicator | Illustrative Status |
| --- | --- |
| Account Authorizations | Valid |
| Authentication Secret Protection | Active |
| External AI Transmission | Disabled |
| External Telemetry | Disabled |
| Permanent Message Deletion | Prohibited |
| History Integrity | Verified |
| Independent Backup | Not verified |
| Software Component Security | Verification required |
| Detected Critical Incidents | 0 |
| Unresolved Security Issues | 2 |

These values are fictional.

They do not describe an actual application
security assessment.

##### Security Information Presentation

The security center should enable users
to identify:

- Current authorization conditions.
- Applicable confidentiality policies.
- External transmission restrictions.
- Available security verification results.
- Detected incidents.
- Unresolved security conditions.
- Relevant verification dates.
- Available corrective actions.
- Relevant security limitations.

##### Security Status Qualification

MAYOMABO must distinguish:

- Verified security conditions.
- Detected anomalies.
- Unresolved conditions.
- Unverified conditions.
- Outdated verification results.
- Unavailable security information.

An unverified condition must not be
presented as a verified secure condition.

##### Accessibility

Security information must remain accessible
to both inexperienced and advanced users.

Essential security warnings must not be
hidden exclusively within Expert configuration
presentation.

##### Security Guarantee Boundaries

The absence of detected security incidents
does not establish the absence of security
vulnerabilities.

The security center must not present
security as an absolute guarantee.

#### 4.15.37. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-15.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1756 to FCT-1765 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-026 |
| FCT-1766 to FCT-1777 | BSN-023, BSN-024, BSN-026, BSN-030 |
| FCT-1778 to FCT-1790 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-027 |
| FCT-1791 to FCT-1801 | BSN-022, BSN-024, BSN-025 |
| FCT-1802 to FCT-1819 | BSN-022, BSN-024, BSN-026, BSN-033 |
| FCT-1820 to FCT-1836 | BSN-022, BSN-023, BSN-030 |
| FCT-1837 to FCT-1855 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-027 |
| FCT-1856 to FCT-1866 | BSN-022, BSN-024, BSN-025 |
| FCT-1867 to FCT-1884 | BSN-022, BSN-023, BSN-025, BSN-026, BSN-030, BSN-034 |
| FCT-1885 to FCT-1900 | BSN-022, BSN-025, BSN-026 |
| FCT-1901 to FCT-1912 | BSN-022, BSN-023, BSN-024, BSN-026, BSN-052 |
| FCT-1913 to FCT-1935 | BSN-022, BSN-026, BSN-027, BSN-031, BSN-033, BSN-034 |
| FCT-1936 to FCT-1950 | BSN-022, BSN-026, BSN-034, BSN-055 |
| FCT-1951 to FCT-1970 | BSN-022, BSN-024, BSN-026, BSN-027, BSN-054, BSN-055 |
| FCT-1971 to FCT-1987 | BSN-022, BSN-024, BSN-025, BSN-027, BSN-030 |
| FCT-1988 to FCT-2000 | BSN-022, BSN-026, BSN-030, BSN-031, BSN-034 |
| FCT-2001 to FCT-2018 | BSN-023, BSN-024, BSN-025, BSN-027, BSN-034, BSN-038, BSN-041 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](../10-traceability.md) document.

#### 4.15.38. Relationships with Other Functional Domains

Security and confidentiality constitute a
fundamental transversal functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Applies authentication, credential protection and least privilege requirements. |
| DOM-02 | Applies information access, retention and inventory protection requirements. |
| DOM-03 | Applies authorized analysis, minimization and confidentiality requirements. |
| DOM-04 | Protects organizational information and applicable account boundaries. |
| DOM-05 | Prevents rules from bypassing authorization and security restrictions. |
| DOM-06 | Applies AI security, untrusted input handling and independent output verification. |
| DOM-07 | Preserves read-only simulation behavior and applicable information restrictions. |
| DOM-08 | Applies secure execution, authorization verification and failure handling requirements. |
| DOM-09 | Applies security restrictions to recurring and automated processing. |
| DOM-10 | Reuses authorization and supervision mechanisms for independent security enforcement. |
| DOM-11 | Applies history integrity, confidentiality and reference state protection requirements. |
| DOM-12 | Applies confidentiality and minimization requirements to statistics and reports. |
| DOM-13 | Applies authorized search, index protection and secure content consultation requirements. |
| DOM-14 | Applies secure configuration defaults and configuration protection requirements. |
| DOM-16 | Applies secure import, export, interoperability and information transmission requirements. |

DOM-15 defines shared security and confidentiality
responsibilities.

Every functional domain remains responsible
for respecting the protections applicable
to its own capabilities.

Security enforcement must not depend
exclusively on the cooperation of optional
processing components.

#### 4.15.39. Scope and Implementation Boundaries

The features identified within DOM-15 describe
the overall target scope of security and
confidentiality.

Some advanced security management capabilities
may be introduced progressively.

However, fundamental protections applicable
to implemented capabilities must not be
postponed merely because the application
has not reached its final functional scope.

##### MVP Security Requirements

The initial release must satisfy applicable
security and confidentiality requirements
for its supported capabilities.

These requirements include applicable:

- Least privilege protections.
- Secure authentication.
- Authentication secret protection.
- Independent authorization enforcement.
- Local information protection.
- External transmission restrictions.
- Untrusted content handling.
- History integrity protections.
- Secure failure handling.
- Personal data control.

The absence of an advanced security center
or automated incident management capability
must not justify omission of mandatory
underlying protections.

##### Subsequent Specification

The following aspects remain subject to
applicable requirements and subsequent
technical design:

- Threat modeling.
- Security architecture.
- Cryptographic mechanisms.
- Cryptographic key management.
- Secure credential storage.
- Authentication implementation.
- Local storage protection.
- Data retention mechanisms.
- Information erasure mechanisms.
- External transmission verification.
- Anonymization and pseudonymization mechanisms.
- AI input and output security mechanisms.
- Prompt injection mitigation.
- Secure document processing.
- Account and processing isolation mechanisms.
- Security incident detection.
- Security incident response procedures.
- Software component verification.
- Vulnerability monitoring.
- Secure update mechanisms.
- Regulatory compliance assessment.
- Security verification procedures.

Applicable measurable security requirements
are defined in the
[Non-Functional Requirements](../07-non-functional-requirements.md)
document.

The applicable normative obligations and
constraints are defined in:

- [Business Rules](../06-business-rules.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

Release priorities are defined in:

- [MVP and Roadmap](../09-mvp-and-roadmap.md)

The identification of these features does not
impose a specific cryptographic algorithm,
authentication library, secret storage
technology, security framework, isolation
mechanism or software security architecture.

#### 4.15.40. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Security and Privacy by Design | FCT-1756 to FCT-1765 | 10 |
| Least Privilege Management | FCT-1766 to FCT-1777 | 12 |
| Data Lifecycle Control | FCT-1778 to FCT-1790 | 13 |
| Data Sensitivity Classification | FCT-1791 to FCT-1801 | 11 |
| Local Data Protection | FCT-1802 to FCT-1819 | 18 |
| Authentication and Secret Management | FCT-1820 to FCT-1836 | 17 |
| External Transmission Control | FCT-1837 to FCT-1855 | 19 |
| Data Minimization and Anonymization | FCT-1856 to FCT-1866 | 11 |
| Artificial Intelligence Processing Security | FCT-1867 to FCT-1884 | 18 |
| Secure Content Processing | FCT-1885 to FCT-1900 | 16 |
| Account and Processing Isolation | FCT-1901 to FCT-1912 | 12 |
| Security Incident Management | FCT-1913 to FCT-1935 | 23 |
| Component and Update Security | FCT-1936 to FCT-1950 | 15 |
| Personal Data Management | FCT-1951 to FCT-1970 | 20 |
| Telemetry and Data Exploitation | FCT-1971 to FCT-1987 | 17 |
| Secure Failure Handling | FCT-1988 to FCT-2000 | 13 |
| Security and Confidentiality Center | FCT-2001 to FCT-2018 | 18 |
| **Total** | **FCT-1756 to FCT-2018** | **263** |

