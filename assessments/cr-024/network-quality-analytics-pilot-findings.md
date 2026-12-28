# Network Quality Analytics Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-performance-management-network-quality-analytics`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-performance-management-network-quality-analytics`
- Exposure assertion: `rel:if-0583-exposes`
- Integration Interfaces baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-performance-management-network-quality-analytics/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-performance-management-network-quality-analytics/service.yaml`

The interface `service_binding`, pinned ISS `exposed_via` declaration and active `rel:if-0583-exposes` assertion resolve to the same service/interface pair. The service contract is published and states: “Analyzes quality trends across the network.” The interface and service are `active` with `governance.approval_status: proposed`. The binding is consistent; it does not establish owner approval or a complete API contract.

## Declared boundary

The interface declares `rest-api`, `internal-analyst` and `request-response`. The Performance Management sub-system of the Telecom Operations Support System (OSS) is the provider; internal analysts across the Telecommunications organization are the consumers.

The service capability is corroborated by all three declared vendors. The material issue is the exact API boundary. The available public materials describe performance-data collection, KPI analysis, trend reporting, dashboards, telemetry subscriptions and product integration frameworks. They do not establish one common vendor-neutral REST request-response contract for analyst-facing network-quality analytics.

## Vendor evidence

### Ericsson

Ericsson Network IQ Statistics is described as a multi-vendor, multi-technology performance-management application. Ericsson documents collection and processing of performance data, historical trend analysis, standard reports, custom KPI reports and Gen AI Performance Insights for natural-language KPI retrieval and report generation. The product page identifies ASCII, XML and ASN.1 data interfaces and says data transfer is usually via a file interface or a network element manager such as Ericsson Network Manager.

Sources:
- [Ericsson Network IQ Statistics](https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-iq-statistics)
- [Ericsson Network Manager](https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-manager)

This is strong capability evidence for network performance analytics and quality trends. It does not document the external REST query/report operation, resource model, request/response schema, pagination, authorization or error semantics required by the declared interface. Data-ingestion interfaces and interactive query/reporting functionality must not be conflated with a published REST API boundary.

### Nokia

Nokia NSP Network Operations Analytics collects, stores and aggregates event, performance and volumetric data. It provides L0-L7 visualizations, prepackaged reports and dashboards, ad-hoc reporting, and immediate and trend-based views. Nokia's Data Collection and Analysis Guide documents RESTCONF APIs for telemetry collection and aggregation, including subscriptions and access to historical and real-time telemetry. Nokia NetAct Reporting Suites also describe service-quality and performance reports based on collected performance-management data and KPIs.

Sources:
- [NSP 26.4 System Architecture Guide: Network Operations](https://documentation.nokia.com/nsp/26-4/NSP_System_Architecture_Guide/netfns.html)
- [NSP 24.8 Data Collection and Analysis Guide: Telemetry collection](https://documentation.nokia.com/nsp/24-8/NSP_Data_Collection_and_Analysis_Guide/collect_stats.html)
- [NetAct Reporting Suites](https://customer.nokia.com/support/s/product2/netact-reporting-suites/01t41000004g8aEAAQ)

Nokia provides the strongest explicit API evidence in this review through RESTCONF telemetry collection/aggregation and telemetry data access. Those APIs do not, on the evidence reviewed, establish a common analyst-facing analytics query/report REST contract equivalent to the service offering. Telemetry subscriptions, data access, analytics reporting and dashboards are related but distinct surfaces.

### Huawei

Huawei describes automatic and semi-automatic rule-based network performance management, including performance monitoring, troubleshooting and analysis. Its OSS Integration Service material identifies a standard performance-management integration framework for external systems, including service-quality management. Huawei's PRS case material describes KPI monitoring, automatic performance-fault detection, KPI alarms, KPI trend analysis, high-priority-cell analysis and fault-cause analysis.

Sources:
- [Huawei OSS Integration Service](https://carrier.huawei.cn/en/delete/services/system-integration-service/bss-integration-service)
- [Huawei PRS network performance analysis case study](https://carrier.huawei.com/en/success-stories/wireless-network/SingleOSS/New-Vision-for-MBB)

The sources substantiate network performance management and quality-analysis capability. The reviewed public materials do not expose a current REST API contract, analyst-facing query operations, request/response schema or report-resource semantics. The PRS case material is historical and is capability evidence only; it does not establish current product/API currency.

## Cross-vendor assessment

All three declared vendors corroborate network performance and quality analytics, including KPI monitoring, trend analysis and reporting:

- Ericsson provides strong performance-statistics, KPI and report-generation evidence, but describes ASCII/XML/ASN.1 data interfaces and file/element-manager transfer rather than the declared external REST contract.
- Nokia provides analytics reports/dashboards and explicit RESTCONF telemetry collection/aggregation APIs. These are not demonstrated to be the same analyst-facing query/report operation.
- Huawei provides performance monitoring, KPI analysis and an integration framework, but the reviewed sources do not disclose a current operation-level REST contract.

This is capability corroboration, not proof of a common REST API. The vendors expose heterogeneous surfaces: data interfaces and query/report features, telemetry subscription/collection APIs and analytics dashboards, and product-level integration frameworks. The evidence does not establish common resources, operations, payloads or semantics.

## Boundary findings and material gaps

1. **Analytic scope:** network domains, service domains and analytic subjects are not enumerated.
2. **Metric semantics:** no KPI/KQI catalogue, stable identifiers, units, formula/version, aggregation policy or provenance is specified.
3. **Time semantics:** time range, timezone, granularity, retention, late-arriving data and freshness are undefined.
4. **Query model:** filters, dimensions, grouping, aggregation, comparison and query-validation semantics are absent.
5. **Request/response contract:** no API Contract entity, operation set, request schema, response/result schema or report resource is identified.
6. **Execution model:** synchronous versus asynchronous execution, query handles, report generation lifecycle and cancellation are unspecified.
7. **Result handling:** pagination, sorting, result limits, partial results and consistency/completeness guarantees are absent.
8. **Security and access:** analyst identity, authorization, network/operator scoping and data entitlements are unspecified.
9. **Errors and resilience:** no error taxonomy, retry guidance, rate limits or degradation semantics are defined.
10. **Vendor mapping:** no mapping is provided between the common analytic model and Ericsson, Nokia or Huawei product-specific telemetry, KPI and reporting constructs.

## Recommendation

`remediate_boundary_definition`.

The service capability is strongly corroborated, but the declared REST API/request-response boundary is not established as a common substitutable vendor contract by the reviewed public evidence. Obtain and pin the authoritative API Contract for this boundary or define it before treating the interface as implementation-ready. Separate telemetry ingestion/subscription APIs from analyst-facing analytics query/report APIs. Where vendor implementations require adapters, record vendor-specific mappings rather than claiming equivalent native APIs.

At minimum, define analytic subjects and domains; KPI/KQI identifiers and calculation semantics; time-window and granularity rules; query/filter/aggregation behavior; request and response schemas; synchronous/asynchronous execution; pagination and result limits; freshness and completeness; authorization and data scoping; errors, rate limits and versioning; and metric provenance.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; no source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-network-quality-analytics-pilot.csv`
- `interface-boundary-assessment-network-quality-analytics-pilot.csv`

The review uses the immutable Integration Interfaces, ISS and ISC pins listed above. Source publication/update dates are stated where available; otherwise the review records date-not-disclosed and the retrieval date. Sources were reviewed on 2026-12-28. Reviewer recommendation is not owner approval; Issue #12 remains the controlling owner-admission workstream.
