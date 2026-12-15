# DOM-12 — Feature-centered need mapping

Sources: [domain catalog](../../specifications/functional/05-functional-domains/dom-12-statistics-and-reporting.md), [business needs](../../specifications/functional/03-problems-and-needs.md), [DOM-03](../../specifications/functional/05-functional-domains/dom-03-audit-and-diagnosis.md).

Provisional group-level associations. Multiple needs apply collectively, not to every feature. Secondary links and historical equivalence remain open.

| Features | Need | Contribution | Rationale |
| --- | --- | --- | --- |
| FCT-1167 to FCT-1175 | BSN-044, BSN-045, BSN-047 | Enabling | Measure mailbox populations, classifications and communication frequency as inputs to overview and organizational assessment. |
| FCT-1176 | BSN-033, BSN-049 | Enabling | Measure recorded processing activity without equating activity with benefit. |
| FCT-1177 to FCT-1181 | BSN-044, BSN-047 | Enabling | Define reproducible indicator scope, calculation, refresh and extension. |
| FCT-1182 to FCT-1185 | BSN-044, BSN-047 | Direct | Present mailbox and organizational overviews at account and authorized consolidated scopes. |
| FCT-1186 to FCT-1188 | BSN-047, BSN-049 | Mixed | Present quality, activity and resource indicators for assessment, without claiming verified benefits. |
| FCT-1189 to FCT-1195 | BSN-039, BSN-044 | Mixed | Customize indicator selection, layout, representation, periods and filters and preserve configurations. |
| FCT-1196 to FCT-1208 | BSN-045, BSN-047 | Mixed | Analyze multidimensional distributions and distinguish unique messages from associations to avoid double counting. |
| FCT-1209 to FCT-1217 | BSN-046 | Direct | Identify and rank accumulation sources by sender, domain, type, recurrence, subscription and category. |
| FCT-1218 | BSN-046, BSN-050 | Direct | Track changes in accumulation sources. |
| FCT-1219 to FCT-1220 | BSN-046, BSN-047 | Mixed | Identify possible improvement opportunities without treating volume alone as evidence of undesirability. |
| FCT-1221 to FCT-1226 | BSN-048 | Mixed | Select reference states and compare mailbox and organizational indicators. |
| FCT-1227 | BSN-026, BSN-034, BSN-048 | Enabling | Compare preservation information without guaranteeing message integrity. |
| FCT-1228 to FCT-1232 | BSN-048 | Enabling | Calculate meaningful variations and account for population changes and external modifications. |
| FCT-1233 to FCT-1234 | BSN-048, BSN-049 | Mixed | Qualify comparison limits and distinguish attributable effects from unknown causes. |
| FCT-1235 to FCT-1247 | BSN-050 | Mixed | Preserve and consult historical indicators, track trends and link observations to events while checking comparability. |
| FCT-1248 to FCT-1256 | BSN-047, BSN-049 | Mixed | Measure coverage, evaluated accuracy, precision, recall, abstention, corrections, conflicts and errors; distinguish reliability from correctness. |
| FCT-1257 to FCT-1263 | BSN-047, BSN-049 | Enabling | Identify evaluation scope and limitations, compare compatible measurements and prevent unsupported accuracy claims. |
| FCT-1264 to FCT-1266 | BSN-049 | Direct | Identify observed benefits and measure automation and organizational changes. |
| FCT-1267 to FCT-1272 | BSN-016, BSN-049 | Mixed | Estimate manual effort and net time savings including verification and correction costs; estimation does not itself reduce effort. |
| FCT-1273 to FCT-1277 | BSN-049 | Mixed | Record optional declared benefits and qualify assumptions and attribution. |
| FCT-1278 to FCT-1292 | BSN-049 | Enabling | Measure or estimate resource consumption and external costs as inputs to benefit assessment, distinguishing unavailable information. |
| FCT-1293 | BSN-044 | Direct | Generate overall mailbox reports. |
| FCT-1294 | BSN-006, BSN-047 | Direct | Present audit and diagnosis results supplied by DOM-03. |
| FCT-1295 | BSN-028 | Direct | Report simulations and scenario comparisons. |
| FCT-1296 | BSN-034, BSN-048 | Direct | Report migration operations and verified outcomes. |
| FCT-1297 | BSN-033, BSN-050 | Direct | Report periodic maintenance activity. |
| FCT-1298 | BSN-047 | Direct | Report available classification quality measurements. |
| FCT-1299 | BSN-027, BSN-033 | Direct | Report authorized activity and security events. |
| FCT-1300 to FCT-1301 | BSN-049, BSN-050 | Mixed | Report costs, resources, organizational evolution and evaluated benefits. |
| FCT-1302 to FCT-1307 | BSN-039, BSN-044 | Mixed | Configure and generate reusable reports on demand or periodically. |
| FCT-1308 to FCT-1312 | BSN-044, BSN-050 | Enabling | Preserve, consult, compare, export and retain authorized reports; report export is not rule portability. |
| FCT-1313 to FCT-1322 | BSN-044, BSN-045, BSN-012 | Mixed | Explore underlying populations through filters and drill-down and reuse DOM-13 search; retrieval is an enabling contribution. |
| FCT-1323 | BSN-024 | Enabling | Enforce applicable authorization boundaries for underlying information. |
| FCT-1324 to FCT-1338 | BSN-044, BSN-047, BSN-049 | Enabling | Expose indicator definitions, scope, sources, methods, freshness, coverage and limitations; prevent invalid or misleading calculations. |

## Cross-domain boundary

DOM-03 supplies audit observations and diagnoses to DOM-12 for statistical presentation and reporting. DOM-12 also defines accumulation analysis and quality evaluation, so a presentation-only boundary would be inaccurate. Review shared calculation and analysis responsibilities during the final catalog audit; do not merge or delete identifiers at this stage.

## Review limitations

Statistical coverage is not verified accuracy; measured activity is not measured benefit. Report export does not establish BSN-054. The mappings are proposals based on the current catalog, not historical validation. Exact identifier coverage and need existence were checked; individual applicability and completeness of secondary associations were not.
