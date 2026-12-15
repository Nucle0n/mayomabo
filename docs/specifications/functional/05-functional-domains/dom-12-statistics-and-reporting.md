# MAYOMABO - DOM-12 - Statistics and Reporting

[Functional Requirements](../05-functional-requirements.md)

### 4.12. DOM-12 - Statistics and Reporting

#### 4.12.1. Purpose

Statistics and reporting enable users to understand
their mailboxes, evaluate organizational effectiveness
and assess the benefits provided by MAYOMABO.

This domain must provide meaningful information
supporting informed decisions rather than merely
producing graphical representations.

Its principal objectives are:

- Measuring mailbox characteristics.
- Providing customizable dashboards.
- Supporting multidimensional statistical analysis.
- Identifying sources of mailbox accumulation.
- Comparing organizational states.
- Monitoring long-term organizational evolution.
- Evaluating classification quality.
- Assessing the benefits provided by MAYOMABO.
- Monitoring resource consumption and costs.
- Generating customizable reports.
- Supporting progressive statistical exploration.
- Ensuring statistical reliability and transparency.

Statistical results must remain interpretable,
verifiable whenever possible and proportionate
to the available information.

#### 4.12.2. Indicator Collection and Calculation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1167 | Message Volume Measurement | Determine the number of messages within a specified scope. |
| FCT-1168 | Conversation Volume Measurement | Determine the number of identifiable conversations. |
| FCT-1169 | Attachment Volume Measurement | Determine the number of identifiable attachments. |
| FCT-1170 | Mailbox Storage Measurement | Determine occupied mailbox storage whenever reliable information is available. |
| FCT-1171 | Category Volume Measurement | Determine the number of organizational categories. |
| FCT-1172 | Association Volume Measurement | Determine the number of classification associations. |
| FCT-1173 | Message Status Measurement | Determine message counts according to accessible statuses. |
| FCT-1174 | Unclassified Message Measurement | Determine the number of messages lacking applicable usable classifications. |
| FCT-1175 | Communication Frequency Measurement | Determine communication frequencies within specified populations and periods. |
| FCT-1176 | Processing Activity Measurement | Determine the volume of recorded MAYOMABO operations. |
| FCT-1177 | Indicator Scope Configuration | Define the accounts, elements and periods covered by an indicator. |
| FCT-1178 | Indicator Calculation | Calculate indicators using defined and reproducible methods. |
| FCT-1179 | Indicator Refresh | Update indicators when relevant information becomes available. |
| FCT-1180 | Differential Indicator Update | Update affected indicators without unnecessary complete recalculation. |
| FCT-1181 | Indicator Family Extension | Support additional indicator families without unnecessary restructuring of existing statistical capabilities. |

#### 4.12.3. Dashboards

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1182 | General Mailbox Dashboard | Provide a synthetic overview of mailbox characteristics. |
| FCT-1183 | Account-Specific Dashboard | Present indicators associated with a specified mailbox account. |
| FCT-1184 | Consolidated Dashboard | Present compatible indicators across multiple authorized accounts. |
| FCT-1185 | Organizational Dashboard | Present indicators describing mailbox organization. |
| FCT-1186 | Classification Quality Dashboard | Present available classification quality indicators. |
| FCT-1187 | Processing Activity Dashboard | Present indicators describing MAYOMABO activity. |
| FCT-1188 | Resource Consumption Dashboard | Present available resource and cost indicators. |
| FCT-1189 | Dashboard Indicator Selection | Enable users to select displayed indicators. |
| FCT-1190 | Dashboard Layout Customization | Enable users to customize dashboard organization. |
| FCT-1191 | Dashboard Visualization Selection | Select appropriate supported representations for statistical information. |
| FCT-1192 | Dashboard Period Selection | Select the temporal scope of displayed indicators. |
| FCT-1193 | Dashboard Filtering | Restrict displayed information according to applicable criteria. |
| FCT-1194 | Dashboard Refresh | Refresh dashboard information using available updated indicators. |
| FCT-1195 | Dashboard Configuration Preservation | Preserve user-defined dashboard configurations. |

#### 4.12.4. Multidimensional Statistics

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1196 | Dimension-Based Distribution | Determine message distributions across classification dimensions. |
| FCT-1197 | Category-Based Distribution | Determine message distributions across selected categories. |
| FCT-1198 | Hierarchical Statistical Aggregation | Aggregate compatible indicators across hierarchical category structures. |
| FCT-1199 | Unique Message Counting | Count distinct messages within a specified statistical population. |
| FCT-1200 | Classification Association Counting | Count individual classification associations. |
| FCT-1201 | Category Overlap Measurement | Identify messages belonging to multiple selected categories. |
| FCT-1202 | Hierarchical Double-Counting Prevention | Prevent unintended duplicate message counting during hierarchical aggregation. |
| FCT-1203 | Cross-Dimensional Analysis | Combine compatible criteria originating from multiple classification dimensions. |
| FCT-1204 | Custom Dimension Analysis | Produce statistics using user-defined classification dimensions. |
| FCT-1205 | Unclassified Population Analysis | Identify messages lacking classifications within specified dimensions. |
| FCT-1206 | Multidimensional Distribution Comparison | Compare compatible distributions across dimensions or populations. |
| FCT-1207 | Architecture-Aware Aggregation | Account for applicable architecture versions and category relationships. |
| FCT-1208 | Statistical Counting Method Presentation | Identify whether an indicator represents unique messages, associations or other elements. |

#### 4.12.5. Accumulation Source Analysis

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1209 | Sender Volume Analysis | Determine communication volumes associated with identifiable senders. |
| FCT-1210 | Domain Volume Analysis | Determine communication volumes associated with identifiable sender domains. |
| FCT-1211 | Communication Type Analysis | Determine distributions across identifiable communication types. |
| FCT-1212 | Reception Frequency Analysis | Analyze message reception frequencies. |
| FCT-1213 | Recurring Communication Identification | Identify recurring communication patterns. |
| FCT-1214 | Accumulation Source Ranking | Identify major contributors to mailbox accumulation. |
| FCT-1215 | Communication Concentration Measurement | Determine the proportion of communications associated with selected sources. |
| FCT-1216 | Subscription Accumulation Analysis | Identify accumulation associated with recognizable subscription-based communications. |
| FCT-1217 | Category Accumulation Analysis | Identify organizational categories exhibiting significant accumulation. |
| FCT-1218 | Accumulation Trend Analysis | Monitor changes in accumulation sources over time. |
| FCT-1219 | Accumulation Improvement Opportunity Identification | Identify statistical observations that may justify organizational or rule reassessment. |
| FCT-1220 | Accumulation Interpretation Limitation | Prevent communication volume alone from establishing that a source is undesirable. |

#### 4.12.6. Before-and-After Comparisons

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1221 | Comparison Reference Selection | Select compatible initial and subsequent reference states. |
| FCT-1222 | Mailbox Volume Comparison | Compare message volumes across selected reference states. |
| FCT-1223 | Inbox Volume Comparison | Compare inbox membership counts. |
| FCT-1224 | Classification Coverage Comparison | Compare compatible classification coverage indicators. |
| FCT-1225 | Unclassified Population Comparison | Compare populations lacking usable classifications. |
| FCT-1226 | Organizational Structure Comparison | Compare category counts and organizational characteristics. |
| FCT-1227 | Message Preservation Comparison | Compare relevant message preservation information. |
| FCT-1228 | Absolute Variation Calculation | Calculate absolute differences between compatible indicators. |
| FCT-1229 | Relative Variation Calculation | Calculate relative differences when mathematically meaningful. |
| FCT-1230 | Comparison Scope Verification | Verify whether selected statistical populations are sufficiently comparable. |
| FCT-1231 | Population Change Identification | Identify relevant arrivals, removals and other population changes. |
| FCT-1232 | External Modification Consideration | Account for identifiable modifications performed independently of MAYOMABO. |
| FCT-1233 | Benefit Attribution Assessment | Distinguish attributable effects from changes whose causes cannot be established. |
| FCT-1234 | Comparison Limitation Presentation | Explain differences and limitations affecting comparison reliability. |

#### 4.12.7. Longitudinal Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1235 | Historical Indicator Preservation | Preserve selected indicators according to applicable retention policies. |
| FCT-1236 | Historical Statistical Consultation | Provide access to previously recorded indicators. |
| FCT-1237 | Time Series Construction | Construct chronological series from compatible statistical observations. |
| FCT-1238 | Reception Trend Monitoring | Monitor changes in message reception over time. |
| FCT-1239 | Inbox Evolution Monitoring | Monitor changes in inbox volume over time. |
| FCT-1240 | Classification Coverage Evolution | Monitor changes in classification coverage. |
| FCT-1241 | Organizational Structure Evolution | Monitor changes in organizational characteristics. |
| FCT-1242 | Quality Indicator Evolution | Monitor changes in available classification quality indicators. |
| FCT-1243 | Processing Activity Evolution | Monitor changes in MAYOMABO activity over time. |
| FCT-1244 | Significant Variation Identification | Identify significant changes in selected indicators. |
| FCT-1245 | Historical Event Association | Associate statistical observations with relevant recorded events from DOM-11. |
| FCT-1246 | Longitudinal Period Selection | Select observation periods and compatible temporal aggregation levels. |
| FCT-1247 | Historical Comparability Verification | Identify changes in scope, methodology or available information affecting longitudinal comparisons. |

#### 4.12.8. Classification Quality Evaluation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1248 | Classification Coverage Calculation | Determine the proportion of messages receiving usable classifications. |
| FCT-1249 | Classification Accuracy Calculation | Determine observed correctness among classifications evaluated against a reliable reference. |
| FCT-1250 | Classification Precision Calculation | Determine the proportion of proposed associations that are correct within an evaluated scope. |
| FCT-1251 | Classification Recall Calculation | Determine the proportion of expected associations effectively identified within an evaluated scope. |
| FCT-1252 | Classification Abstention Rate Calculation | Determine the proportion of messages for which processing resulted in abstention. |
| FCT-1253 | Classification Correction Rate Calculation | Determine the frequency of identifiable user corrections. |
| FCT-1254 | Classification Conflict Rate Calculation | Determine the frequency of incompatible classification results. |
| FCT-1255 | Technical Error Rate Calculation | Determine the frequency of processing operations encountering technical failures. |
| FCT-1256 | Classification Reliability Distribution | Present available reliability qualifications across classification results. |
| FCT-1257 | Evaluation Population Identification | Identify the classifications and reference information used during quality evaluation. |
| FCT-1258 | Evaluation Coverage Calculation | Determine the proportion of relevant classifications actually evaluated. |
| FCT-1259 | Unevaluated Classification Identification | Distinguish evaluated classifications from classifications whose correctness remains unverified. |
| FCT-1260 | Quality Indicator Comparison | Compare quality indicators across compatible processing methods or versions. |
| FCT-1261 | Quality Regression Identification | Identify observed deterioration in compatible quality measurements. |
| FCT-1262 | Quality Indicator Limitation Presentation | Explain sampling limitations, reference quality and other factors affecting quality measurements. |
| FCT-1263 | Unsupported Accuracy Claim Prevention | Prevent coverage, reliability or absence of corrections from being presented as verified accuracy. |

#### 4.12.9. Benefit Evaluation

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1264 | Measured Benefit Identification | Identify benefits supported by directly observed information. |
| FCT-1265 | Automated Operation Volume Measurement | Determine the number of relevant automated operations performed. |
| FCT-1266 | Organizational Improvement Measurement | Measure observable changes in compatible organizational indicators. |
| FCT-1267 | Manual Workload Estimation | Estimate the manual effort potentially associated with selected operations. |
| FCT-1268 | Manual Operation Duration Configuration | Define assumptions concerning the duration of equivalent manual operations. |
| FCT-1269 | Gross Time Saving Estimation | Estimate potentially avoided manual processing time. |
| FCT-1270 | Verification Effort Consideration | Account for time spent reviewing automated processing results. |
| FCT-1271 | Correction Effort Consideration | Account for identifiable effort required to correct processing results. |
| FCT-1272 | Net Time Saving Estimation | Estimate net time savings using explicitly identified assumptions and costs. |
| FCT-1273 | User Satisfaction Recording | Record optional user-declared satisfaction information. |
| FCT-1274 | Perceived Workload Recording | Record optional user-declared changes in perceived mailbox management workload. |
| FCT-1275 | Benefit Assumption Presentation | Present assumptions underlying estimated benefits. |
| FCT-1276 | Benefit Qualification | Distinguish measured, estimated and user-declared benefits. |
| FCT-1277 | Unsupported Benefit Attribution Prevention | Prevent unsupported attribution of organizational improvements to MAYOMABO. |

#### 4.12.10. Resource and Cost Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1278 | Processor Consumption Measurement | Measure available processor usage indicators. |
| FCT-1279 | Processing Duration Measurement | Measure processing durations within defined scopes. |
| FCT-1280 | Memory Consumption Measurement | Measure available average and maximum memory consumption. |
| FCT-1281 | Hardware Accelerator Consumption Measurement | Measure available GPU or other accelerator usage indicators. |
| FCT-1282 | Video Memory Consumption Measurement | Measure available video memory consumption indicators. |
| FCT-1283 | Local Storage Consumption Measurement | Determine storage occupied by relevant local information. |
| FCT-1284 | Network Consumption Measurement | Measure transferred data volumes whenever supported. |
| FCT-1285 | Provider Request Measurement | Determine the number of identifiable provider requests. |
| FCT-1286 | Provider Limitation Monitoring | Record measurable provider rate limitations and related events. |
| FCT-1287 | AI Processing Volume Measurement | Determine the number of identifiable artificial intelligence processing operations. |
| FCT-1288 | AI Token Consumption Measurement | Measure token consumption whenever supported and available. |
| FCT-1289 | External Service Cost Measurement | Record available actual external service costs. |
| FCT-1290 | External Service Cost Estimation | Estimate costs using explicitly identified pricing information and assumptions. |
| FCT-1291 | Resource Consumption Aggregation | Aggregate compatible resource indicators across selected operations and periods. |
| FCT-1292 | Resource and Cost Qualification | Distinguish measured, estimated and unavailable resource or cost information. |

#### 4.12.11. Report Generation and Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1293 | General Mailbox Report | Generate reports describing overall mailbox characteristics. |
| FCT-1294 | Audit and Diagnosis Report | Generate reports based on audit observations and diagnoses. |
| FCT-1295 | Simulation and Scenario Report | Generate reports describing simulations and scenario comparisons. |
| FCT-1296 | Migration and Reorganization Report | Generate reports describing migration operations and verified results. |
| FCT-1297 | Periodic Maintenance Report | Generate reports describing maintenance activity. |
| FCT-1298 | Classification Quality Report | Generate reports describing available classification quality measurements. |
| FCT-1299 | Activity and Security Report | Generate authorized reports concerning application activity and security events. |
| FCT-1300 | Resource and Cost Report | Generate reports describing resource consumption and costs. |
| FCT-1301 | Benefit and Evolution Report | Generate reports describing organizational evolution and evaluated benefits. |
| FCT-1302 | Custom Report Creation | Define reports using user-selected information and indicators. |
| FCT-1303 | Report Scope Configuration | Define the accounts, populations and periods covered by a report. |
| FCT-1304 | Report Content Configuration | Select indicators, representations and explanatory information included in a report. |
| FCT-1305 | On-Demand Report Generation | Generate reports following an explicit user request. |
| FCT-1306 | Periodic Report Generation | Generate reports according to configured schedules and available execution conditions. |
| FCT-1307 | Report Configuration Preservation | Preserve reusable report configurations. |
| FCT-1308 | Report History Preservation | Preserve generated reports according to applicable retention policies. |
| FCT-1309 | Report Consultation | Provide access to authorized generated reports. |
| FCT-1310 | Report Comparison | Compare reports containing sufficiently compatible information. |
| FCT-1311 | Report Export | Export authorized reports using supported representations. |
| FCT-1312 | Report Retention Management | Apply configured report retention and authorized removal policies. |

#### 4.12.12. Statistical Data Exploration

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1313 | Indicator Detail Exploration | Enable inspection of information underlying a statistical indicator. |
| FCT-1314 | Category Drill-Down | Explore statistical populations through category relationships. |
| FCT-1315 | Dimension Drill-Down | Explore statistical populations through classification dimensions. |
| FCT-1316 | Correspondent Drill-Down | Explore statistical populations according to identifiable correspondents. |
| FCT-1317 | Temporal Drill-Down | Explore statistical populations using narrower time periods. |
| FCT-1318 | Processing Activity Drill-Down | Explore operations contributing to activity indicators. |
| FCT-1319 | Statistical Population Filtering | Refine statistical populations using compatible criteria. |
| FCT-1320 | Statistical Population Inspection | Consult authorized elements contributing to a statistical result. |
| FCT-1321 | Statistical Exploration Context Preservation | Preserve the scope and filters applied during progressive exploration. |
| FCT-1322 | Statistical Search Integration | Reuse DOM-13 search capabilities to explore underlying information. |
| FCT-1323 | Statistical Exploration Authorization Enforcement | Restrict underlying information access according to applicable authorizations. |

#### 4.12.13. Indicator Qualification and Reliability

| ID | Feature | Description |
| --- | --- | --- |
| FCT-1324 | Indicator Definition Presentation | Provide understandable definitions of statistical indicators. |
| FCT-1325 | Indicator Scope Presentation | Identify the accounts and elements covered by an indicator. |
| FCT-1326 | Indicator Period Presentation | Identify the temporal interval associated with an indicator. |
| FCT-1327 | Indicator Refresh Date Presentation | Identify when indicator information was last updated. |
| FCT-1328 | Indicator Source Identification | Identify information sources used during indicator calculation. |
| FCT-1329 | Calculation Method Presentation | Explain the method used to calculate an indicator. |
| FCT-1330 | Indicator Data Coverage Presentation | Identify missing, excluded or inaccessible information affecting an indicator. |
| FCT-1331 | Indicator Result Qualification | Distinguish measured, estimated, extrapolated and declared results. |
| FCT-1332 | Indicator Limitation Presentation | Explain limitations affecting statistical interpretation. |
| FCT-1333 | Unavailable Indicator Management | Explicitly identify indicators whose values cannot be established. |
| FCT-1334 | Stale Indicator Identification | Identify indicators based on potentially outdated information. |
| FCT-1335 | Invalid Calculation Prevention | Prevent unsupported or mathematically undefined statistical calculations. |
| FCT-1336 | Statistical Method Version Identification | Identify calculation method versions when relevant to result interpretation. |
| FCT-1337 | Statistical Consistency Verification | Verify applicable consistency relationships between statistical results. |
| FCT-1338 | Statistical Misrepresentation Prevention | Prevent misleading counting, unsupported extrapolation and artificial improvement of reported results. |

#### 4.12.14. Fundamental Functional Orientations

The following twelve orientations govern statistics
and reporting capabilities.

| ID | Orientation |
| --- | --- |
| STA-O01 | Multiple complementary and extensible indicator families. |
| STA-O02 | Customizable dashboards. |
| STA-O03 | Multidimensional analysis without unintended double counting. |
| STA-O04 | Identification of mailbox accumulation sources. |
| STA-O05 | Before-and-after comparisons using comparable reference information. |
| STA-O06 | Longitudinal monitoring of mailbox organization. |
| STA-O07 | Rigorous classification quality measurement. |
| STA-O08 | Transparent evaluation of measured and estimated benefits. |
| STA-O09 | Resource and cost monitoring. |
| STA-O10 | Customizable, periodic and exportable reports. |
| STA-O11 | Progressive exploration of statistical information. |
| STA-O12 | Transparency of calculation methods, information sources and limitations. |

#### 4.12.15. Statistical Indicator Families

MAYOMABO distinguishes eight principal indicator
families.

| ID | Family | Principal Information |
| --- | --- | --- |
| STA-T01 | Volume | Messages, conversations, attachments and occupied storage. |
| STA-T02 | Organization | Message distributions, categories, associations and unclassified messages. |
| STA-T03 | Communications | Senders, domains, communication frequencies and communication types. |
| STA-T04 | Temporal Evolution | Message reception, accumulation and evolution over time. |
| STA-T05 | Quality | Errors, corrections, uncertainties and classification coverage. |
| STA-T06 | Activity | Manual and automated operations performed by MAYOMABO. |
| STA-T07 | Resources | Processing durations, computing resource consumption and costs. |
| STA-T08 | Benefits | Organizational improvements and reduced management workload. |

These families must remain extensible.

Introducing additional indicators must not require
unnecessary restructuring of existing statistical
capabilities.

##### Indicator Availability

Indicator availability depends on:

- Available inventory information.
- Applicable information access authorizations.
- Provider capabilities.
- Recorded operation history.
- Available evaluation references.
- Supported measurement mechanisms.

An unavailable indicator must not be assigned
an arbitrary numerical value.

#### 4.12.16. General Mailbox Dashboard

Users must have access to a synthetic overview
of their mailbox characteristics.

##### Illustrative Dashboard

| Indicator | Value |
| --- | ---: |
| Total Messages | 25,480 |
| Inbox Messages | 2,140 |
| Unread Messages | 384 |
| Categories | 65 |
| Unclassified Messages | 620 |
| Pending Actions | 18 |
| Classification Coverage | Approximately 97.6% |

These values are fictional.

The coverage value assumes that the 620
unclassified messages represent the entire
population lacking usable classifications
within the selected scope.

##### Dashboard Customization

Users must be capable of selecting indicators
according to their requirements.

Dashboard customization may include:

- Displayed indicators.
- Selected accounts.
- Statistical periods.
- Applied filters.
- Supported visualization types.
- Indicator organization.

A beginner and an advanced user may require
different levels of statistical detail.

Dashboard configuration must not modify the
underlying meaning of an indicator.

##### Visualization Boundaries

Statistical visualizations must remain appropriate
to the information represented.

They must not introduce misleading scales,
unsupported comparisons or ambiguous counting.

Accessible alternatives must be provided according
to applicable non-functional requirements.

The functional requirements do not impose
specific chart types or visualization libraries.

#### 4.12.17. Multidimensional Statistical Analysis

MAYOMABO must exploit the classification
dimensions defined within DOM-04.

A message may belong to multiple categories.

Consequently, the number of classification
associations may exceed the number of unique
messages.

##### Illustrative Thematic Distribution

Consider a fictional population of 10,000 messages.

| Category | Associations |
| --- | ---: |
| Purchases and Consumption | 3,200 |
| Digital | 2,400 |
| Administration | 1,800 |
| Education and Career | 1,400 |
| Finance and Insurance | 1,200 |
| Other Topics | 2,000 |
| **Total Associations** | **12,000** |

The 12,000 associations do not represent
12,000 distinct messages.

They represent an aggregate number of category
memberships within a population of 10,000
messages.

##### Counting Distinctions

MAYOMABO must distinguish:

- Unique messages.
- Classification associations.
- Direct category memberships.
- Hierarchically aggregated memberships.
- Overlapping category populations.

A message belonging to multiple child categories
must not be counted repeatedly when calculating
the number of unique messages associated with
their common parent.

##### Hierarchical Aggregation Example

| Category | Message Count |
| --- | ---: |
| Category A | 100 |
| Category B | 80 |
| Messages Belonging to Both Categories | 30 |

The combined unique message population is:

    Unique Messages = 100 + 80 - 30
    Unique Messages = 150

The combined association count is:

    Associations = 100 + 80
    Associations = 180

Both results may be valid.

They represent different statistical concepts.

The applicable counting method must be explicitly
identified.

#### 4.12.18. Accumulation Source Analysis

MAYOMABO must enable users to understand the
sources contributing to mailbox accumulation.

Analysis may include:

- Message volumes by sender.
- Message volumes by domain.
- Reception frequencies.
- Recurring communication patterns.
- Subscription-based communications.
- Category accumulation.
- Communication concentration.
- Evolution of accumulation sources.

##### Illustrative Communication Concentration

| Indicator | Value |
| --- | ---: |
| Messages Received During the Selected Period | 1,000 |
| Messages From the Five Main Senders | 629 |
| Messages From Other Senders | 371 |
| Concentration of the Five Main Senders | 62.9% |

These values are fictional.

Communication concentration may help identify
opportunities for:

- Rule creation.
- Rule reassessment.
- Organizational improvements.
- Review of recurring communications.
- Review of potentially irrelevant subscriptions.

##### Interpretation Boundaries

A high communication volume must not independently
establish that a sender is undesirable.

Frequent communications may be important,
necessary or explicitly requested by the user.

Statistical observations must remain distinct
from semantic conclusions and processing
recommendations.

Accumulation analysis must not independently
authorize archiving, classification changes
or other mailbox modifications.

#### 4.12.19. Before-and-After Comparisons

Users must be capable of evaluating the effects
of reorganizations and maintenance policies.

##### Illustrative Reorganization Comparison

| Indicator | Before | After | Relative Variation |
| --- | ---: | ---: | ---: |
| Inbox Messages | 7,720 | 2,140 | -72.3% |
| Unclassified Messages | 7,581 | 620 | -91.8% |
| Custom Categories | 76 | 65 | -14.5% |
| Total Messages | 25,000 | 25,000 | 0.0% |

These values are fictional and assume sufficiently
comparable reference populations.

They do not represent actual measured MAYOMABO
performance.

##### Comparison Requirements

Comparisons must account for relevant differences
in:

- Selected accounts.
- Statistical populations.
- Observation periods.
- Available information.
- Classification architectures.
- Calculation methods.
- Newly received messages.
- Messages becoming inaccessible.
- External mailbox modifications.

##### Message Preservation

An unchanged total message count does not
independently establish that every original
message has been preserved.

Message preservation conclusions must rely on
appropriate reference information and applicable
verification mechanisms.

##### Benefit Attribution

MAYOMABO must not automatically attribute every
observed improvement to its own interventions.

Changes may originate from:

- User actions.
- Native provider filters.
- Other authorized applications.
- Changes in communication patterns.
- Provider-side processing.

When causal attribution cannot be established,
the application must present the observed
variation without unsupported attribution.

#### 4.12.20. Longitudinal Monitoring

MAYOMABO must enable users to observe organizational
trends over extended periods.

Longitudinal monitoring may include:

- Reception volume evolution.
- Inbox accumulation evolution.
- Classification coverage evolution.
- Category usage evolution.
- Classification quality evolution.
- Processing activity evolution.
- Resource consumption evolution.
- Benefit indicator evolution.

##### Historical Event Association

Significant statistical changes may be associated
with relevant events recorded within DOM-11.

Examples include:

- Completion of a migration.
- Modification of a classification architecture.
- Activation of a rule version.
- Modification of a maintenance policy.
- Suspension of automated processing.

Temporal association must not independently
establish causation.

##### Historical Comparability

Historical comparisons must account for changes
in:

- Indicator definitions.
- Calculation methods.
- Statistical populations.
- Architecture versions.
- Rule versions.
- Information availability.
- Observation frequency.

Missing historical observations must not be
silently represented as zero.

Interpolation or extrapolation, when supported,
must remain explicitly distinguishable from
observed values.

#### 4.12.21. Classification Quality Measurement

Classification quality must be evaluated using
complementary indicators.

| Indicator | Meaning |
| --- | --- |
| Coverage | Proportion of messages receiving usable classifications. |
| Accuracy | Proportion of correct classifications among those evaluated against a reliable reference. |
| Precision | Proportion of proposed associations that are correct within the evaluated scope. |
| Recall | Proportion of expected associations effectively identified within the evaluated scope. |
| Abstention Rate | Proportion of messages for which processing resulted in abstention. |
| Correction Rate | Frequency of identifiable user corrections. |
| Conflict Rate | Frequency of incompatible classification results. |
| Technical Error Rate | Frequency of processing operations encountering technical failures. |

Classification reliability must remain distinct
from observed classification correctness.

A reliability qualification may express the
strength of available evidence supporting a
classification.

It does not independently establish correctness.

##### Illustrative Quality Evaluation

| Indicator | Count |
| --- | ---: |
| Analyzed Messages | 1,000 |
| Classified Messages | 960 |
| Evaluated Classifications | 100 |
| Correct Evaluated Classifications | 92 |
| Incorrect Evaluated Classifications | 8 |
| Unevaluated Classifications | 860 |

In this fictional example, each classified
message corresponds to one classification
decision being considered for evaluation.

Illustrative coverage:

    Coverage = 960 / 1,000
    Coverage = 96%

Illustrative observed accuracy:

    Observed Accuracy = 92 / 100
    Observed Accuracy = 92%

The correctness of the remaining 860
classifications has not been evaluated.

The observed accuracy must not automatically
be generalized to the entire population.

##### Precision and Recall Example

Consider an independently evaluated set of
classification associations.

| Indicator | Count |
| --- | ---: |
| Correctly Proposed Associations | 90 |
| Incorrectly Proposed Associations | 10 |
| Expected Associations Not Identified | 30 |

Illustrative precision:

    Precision = 90 / (90 + 10)
    Precision = 90%

Illustrative recall:

    Recall = 90 / (90 + 30)
    Recall = 75%

Precision and recall describe different
classification quality characteristics.

Increasing coverage or recall must not justify
uncontrolled deterioration of precision.

##### Evaluation Boundaries

The absence of user corrections must not be
interpreted as confirmation of classification
correctness.

A classification may remain uncorrected because:

- The user has not reviewed it.
- The user has not noticed an error.
- The user has not had sufficient time.
- The user does not consider correction necessary.

Evaluation must account for:

- Reference information reliability.
- Evaluation scope.
- Sample selection.
- Sample size.
- Classification method versions.
- Applicable architecture versions.
- Uncertain reference classifications.

Quality measurements must not independently
authorize increased autonomy or additional
operational privileges.

Detailed quality targets and evaluation
requirements are defined in the
[Non-Functional Requirements](../07-non-functional-requirements.md)
document.

#### 4.12.22. Benefit Evaluation

MAYOMABO must enable users to evaluate its
practical usefulness.

Three benefit types are distinguished.

| Type | Description | Examples |
| --- | --- | --- |
| Measured | Benefits supported by directly observed information. | Verified operations, reduced unclassified population. |
| Estimated | Benefits calculated using identified assumptions. | Potential manual processing time saved. |
| Declared | Benefits reported by the user. | Satisfaction, perceived management workload reduction. |

These benefit types must remain distinguishable.

##### Illustrative Time Saving Estimation

| Parameter | Value |
| --- | ---: |
| Automated Operations | 2,000 |
| Estimated Manual Duration per Operation | 20 seconds |
| Verification Time | 10 minutes |

Estimated gross time saving:

    Gross Saving = 2,000 x 20 seconds
    Gross Saving = 40,000 seconds
    Gross Saving = 11 hours, 6 minutes, 40 seconds

Estimated net time saving:

    Net Saving = 40,000 - 600 seconds
    Net Saving = 39,400 seconds
    Net Saving = 10 hours, 56 minutes, 40 seconds

Rounded estimated net saving:

    Approximately 10 hours and 57 minutes

This example assumes that the automated
operations would otherwise have been performed
manually.

It also assumes that verification represents
the only additional management effort within
the selected calculation scope.

Actual time savings have not been measured.

##### Net Benefit Requirements

Benefit estimation should account for relevant
identifiable costs, including:

- User validation effort.
- Verification effort.
- Correction effort.
- Configuration effort.
- Maintenance effort.

Estimated benefits must not be presented as
measured results.

Negative or negligible benefits must remain
reportable.

MAYOMABO must not artificially improve reported
statistics to promote its own usefulness.

#### 4.12.23. Resource Consumption and Cost Statistics

Users must be capable of evaluating available
resource consumption and cost information.

| Resource | Potential Indicators |
| --- | --- |
| Processor | Usage and processing time. |
| Memory | Average and maximum consumption. |
| GPU | Usage and allocated video memory. |
| Storage | Inventory, log and local data storage volumes. |
| Network | Measurable transferred data volumes. |
| Providers | Request counts and encountered limitations. |
| Artificial Intelligence | Analysis counts, token consumption, durations and costs. |

##### Resource Measurement Boundaries

Resource indicators depend on supported
measurement mechanisms.

Unavailable measurements must remain explicitly
identified.

For example, unavailable energy consumption
information must not be interpreted as zero
energy consumption.

##### Cost Qualification

MAYOMABO must distinguish:

- Actual recorded costs.
- Estimated costs.
- Unavailable cost information.

Cost estimates must identify relevant assumptions,
pricing references and calculation scopes.

Resource and cost indicators must not be
interpreted as independent authorizations
to consume additional resources or use
external services.

Applicable limits remain governed by DOM-09,
DOM-10, DOM-14 and the relevant fundamental
requirements.

#### 4.12.24. Report Types

MAYOMABO distinguishes ten report types.

| ID | Report Type |
| --- | --- |
| RPT-01 | General Mailbox Status |
| RPT-02 | Audit and Diagnosis |
| RPT-03 | Simulation and Scenario Comparison |
| RPT-04 | Migration and Reorganization |
| RPT-05 | Periodic Maintenance |
| RPT-06 | Classification Quality |
| RPT-07 | Activity and Security |
| RPT-08 | Resources and Costs |
| RPT-09 | Benefits and Evolution |
| RPT-10 | Custom Report |

##### Report Configuration

Users must be capable of defining:

- Report type.
- Applicable accounts.
- Statistical populations.
- Observation periods.
- Included indicators.
- Included explanatory information.
- Supported representations.
- Generation frequency.
- Applicable retention conditions.

Reports may be generated on demand or
periodically.

Periodic generation remains subject to
available execution conditions and applicable
authorizations.

##### Report Preservation and Comparison

Generated reports may be preserved according
to applicable retention policies.

A preserved report must remain distinguishable
from a newly generated report using updated
information.

Report comparison must account for differences
in scope, calculation methods and available
information.

##### Report Export

Reports must support authorized export through
the applicable portability mechanisms defined
within DOM-16.

Potential export formats include:

- PDF.
- CSV.
- JSON.
- XLSX.

These formats remain candidates.

Their identification does not constitute a
definitive technical decision or require
support for every listed format in the MVP.

Report export must respect applicable
confidentiality and information transmission
requirements.

#### 4.12.25. Progressive Statistical Exploration

Statistical indicators must not constitute
isolated information.

Users must be capable of exploring the
information underlying an indicator whenever
applicable authorizations permit it.

##### Illustrative Drill-Down

| Exploration Level | Population |
| --- | ---: |
| Complete Mailbox | 25,480 messages |
| Category: Digital | 2,400 messages |
| Subcategory: Computing and Hardware | 850 messages |
| Sender Filter: Amazon | 142 messages |

The user may subsequently inspect the
authorized messages corresponding to the
selected population.

These values are fictional.

##### Exploration Capabilities

Progressive statistical exploration may combine:

- Classification dimensions.
- Categories and subcategories.
- Correspondents.
- Communication types.
- Message statuses.
- Temporal criteria.
- Processing results.

Applied filters and statistical scopes must
remain identifiable throughout exploration.

##### Authorization Boundaries

Access to an aggregated indicator must not
independently authorize access to every
underlying element.

Statistical exploration must respect applicable
information access and confidentiality
restrictions.

Search and exploration mechanisms must reuse
the capabilities defined within DOM-13.

#### 4.12.26. Statistical Reliability and Transparency

Each statistical indicator must be accompanied
by sufficient information to support correct
interpretation.

| Information | Purpose |
| --- | --- |
| Definition | Explain what the indicator represents. |
| Scope | Identify the accounts and elements concerned. |
| Period | Identify the observation interval. |
| Refresh Date | Identify information freshness. |
| Source | Identify the origin of underlying information. |
| Calculation Method | Explain how the result is obtained. |
| Data Coverage | Identify missing or excluded information. |
| Result Nature | Distinguish measurement, estimation, extrapolation and declaration. |
| Limitations | Prevent unsupported interpretations. |

##### Unavailable Information

MAYOMABO must distinguish:

- A measured value of zero.
- An unavailable value.
- An incomplete measurement.
- An undefined calculation.
- An outdated measurement.

For example:

| Indicator | Result | Interpretation |
| --- | --- | --- |
| Messages Moved to Trash | 0 | No such operations were identified within the measured scope. |
| Energy Consumption | Unavailable | No reliable energy measurement is available. |
| Classification Accuracy | Not Evaluated | No suitable correctness evaluation has been performed. |
| Relative Variation | Undefined | The selected calculation cannot produce a meaningful result. |

An unavailable value must never be replaced
with zero solely to simplify statistical
representation.

##### Calculation Reliability

Statistical calculations must account for:

- Applicable counting units.
- Compatible populations.
- Valid denominators.
- Missing information.
- Duplicate elements.
- Relevant calculation method versions.
- Appropriate numerical precision.

Undefined calculations must remain explicitly
identified.

##### Statistical Integrity

MAYOMABO must not:

- Conceal unfavorable results.
- Artificially inflate reported benefits.
- Present estimates as measured facts.
- Present coverage as verified accuracy.
- Generalize evaluation results without sufficient evidence.
- Attribute unrelated improvements to its own operations.
- Conceal relevant statistical limitations.

Statistical information must remain consistent
with the transparency and quality requirements
defined in the
[Business Rules](../06-business-rules.md)
document.

#### 4.12.27. User Need Traceability

The following grouped traceability relationships
are proposed during the individualization of
DOM-12.

They are derived from previously validated
functional orientations and identified user needs.

| Features | Associated User Needs |
| --- | --- |
| FCT-1167 to FCT-1181 | BSN-044, BSN-045, BSN-047, BSN-050 |
| FCT-1182 to FCT-1195 | BSN-038, BSN-039, BSN-042, BSN-044, BSN-045, BSN-050 |
| FCT-1196 to FCT-1208 | BSN-008, BSN-036, BSN-044, BSN-045, BSN-047 |
| FCT-1209 to FCT-1220 | BSN-003, BSN-019, BSN-020, BSN-045, BSN-046, BSN-047 |
| FCT-1221 to FCT-1234 | BSN-026, BSN-034, BSN-047, BSN-048, BSN-049 |
| FCT-1235 to FCT-1247 | BSN-020, BSN-033, BSN-047, BSN-048, BSN-050 |
| FCT-1248 to FCT-1263 | BSN-010, BSN-034, BSN-035, BSN-041, BSN-047, BSN-049 |
| FCT-1264 to FCT-1277 | BSN-016, BSN-017, BSN-020, BSN-049, BSN-050 |
| FCT-1278 to FCT-1292 | BSN-021, BSN-027, BSN-030, BSN-039, BSN-049 |
| FCT-1293 to FCT-1312 | BSN-027, BSN-033, BSN-034, BSN-044, BSN-048, BSN-049, BSN-050, BSN-054 |
| FCT-1313 to FCT-1323 | BSN-012, BSN-013, BSN-014, BSN-024, BSN-044, BSN-045 |
| FCT-1324 to FCT-1338 | BSN-027, BSN-034, BSN-041, BSN-044, BSN-047, BSN-048, BSN-049 |

These associations represent proposed relationships
between groups of features and identified user needs.

They do not necessarily imply that every feature
within a group individually addresses every
associated user need.

Individual traceability relationships are maintained
in the [Traceability](../10-traceability.md) document.

#### 4.12.28. Relationships with Other Functional Domains

Statistics and reporting constitute a transversal
functional domain.

| Domain | Relationship |
| --- | --- |
| DOM-01 | Provides account information and applicable provider capabilities. |
| DOM-02 | Provides inventory information, mailbox populations and synchronization references. |
| DOM-03 | Provides audit observations, diagnoses and organizational analysis results. |
| DOM-04 | Provides classification dimensions, category relationships and architecture versions. |
| DOM-05 | Provides rule evaluation information and rule quality observations. |
| DOM-06 | Provides classification results, uncertainty qualifications, corrections and evaluation information. |
| DOM-07 | Provides simulation results and scenario comparison information. |
| DOM-08 | Provides migration activity, operation results and verification information. |
| DOM-09 | Provides maintenance activity, degradation observations and resource consumption information. |
| DOM-10 | Provides authorization, supervision and intervention information. |
| DOM-11 | Provides historical events, reference states and operation traceability. |
| DOM-13 | Provides shared search and progressive exploration capabilities. |
| DOM-14 | Provides dashboard, report and statistical configuration mechanisms. |
| DOM-15 | Establishes applicable confidentiality, integrity and information access protections. |
| DOM-16 | Provides authorized report export and portability mechanisms. |

DOM-12 must reuse information produced by other
functional domains.

It must not unnecessarily duplicate inventory,
classification, execution or historical
information collection mechanisms.

Statistical aggregation must remain distinct
from the production of domain-specific
operational decisions.

#### 4.12.29. Scope and Implementation Boundaries

The features identified within DOM-12 describe
the overall target scope of statistics and
reporting.

They do not necessarily belong to the MVP.

The initial release must provide the statistical
indicators and reporting capabilities necessary
to understand the mailbox and evaluate its
supported reorganization operations.

Advanced customization, consolidated multi-account
statistics and extended quality evaluation
capabilities remain subject to applicable
roadmap priorities.

The initial release scope and implementation
priorities are defined in the
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

The following aspects remain subject to applicable
requirements and subsequent technical design:

- Definitive indicator calculation specifications.
- Statistical population representation.
- Indicator aggregation mechanisms.
- Statistical refresh frequencies.
- Historical indicator storage.
- Default dashboard configurations.
- Dashboard visualization mechanisms.
- Multidimensional aggregation mechanisms.
- Quality evaluation methodologies.
- Evaluation sampling strategies.
- Benefit estimation assumptions.
- Resource measurement mechanisms.
- External service cost calculation.
- Report generation mechanisms.
- Supported report export formats.
- Statistical exploration mechanisms.
- Default statistical retention periods.
- Report retention policies.

The applicable requirements and constraints are
defined in:

- [Business Rules](../06-business-rules.md)
- [Non-Functional Requirements](../07-non-functional-requirements.md)
- [Constraints and Dependencies](../08-constraints-and-dependencies.md)

The identification of these features does not
impose a specific visualization library,
statistical engine, analytical database,
reporting framework, export library or
technical data representation.

#### 4.12.30. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Indicator Collection and Calculation | FCT-1167 to FCT-1181 | 15 |
| Dashboards | FCT-1182 to FCT-1195 | 14 |
| Multidimensional Statistics | FCT-1196 to FCT-1208 | 13 |
| Accumulation Source Analysis | FCT-1209 to FCT-1220 | 12 |
| Before-and-After Comparisons | FCT-1221 to FCT-1234 | 14 |
| Longitudinal Monitoring | FCT-1235 to FCT-1247 | 13 |
| Classification Quality Evaluation | FCT-1248 to FCT-1263 | 16 |
| Benefit Evaluation | FCT-1264 to FCT-1277 | 14 |
| Resource and Cost Monitoring | FCT-1278 to FCT-1292 | 15 |
| Report Generation and Management | FCT-1293 to FCT-1312 | 20 |
| Statistical Data Exploration | FCT-1313 to FCT-1323 | 11 |
| Indicator Qualification and Reliability | FCT-1324 to FCT-1338 | 15 |
| **Total** | **FCT-1167 to FCT-1338** | **172** |

