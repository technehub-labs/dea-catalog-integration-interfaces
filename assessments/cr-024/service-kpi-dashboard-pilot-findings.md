# Service KPI Dashboard Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-performance-management-service-kpi-dashboard`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-performance-management-service-kpi-dashboard`
- Exposure assertion: `rel:if-0586-exposes`
- Integration Interfaces baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-performance-management-service-kpi-dashboard/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-performance-management-service-kpi-dashboard/service.yaml`

The interface `service_binding`, pinned ISS `exposed_via` declaration and active `rel:if-0586-exposes` assertion resolve to the same service/interface pair. The published service offering is: “Serves service KPI dashboards to operations teams.” The interface and service are `active` with `governance.approval_status: proposed`. Binding consistency confirms identity only; it does not establish owner approval or a complete API contract.

## Declared boundary

The interface declares `rest-api`, `internal-application` and `request-response`. The Performance Management sub-system of the Telecom Operations Support System (OSS) is the provider; internal OSS applications are the declared consumers.

A material ambiguity exists between the service offering and the interface kind. “Serves service KPI dashboards” could mean (1) a REST API that returns KPI data to a separately rendered internal dashboard application, (2) a REST API for dashboard definitions/configuration, or (3) a hosted operator dashboard/UI. These are different interaction boundaries. A GUI dashboard does not itself establish a REST API, and the co-existence of dashboard and REST capabilities in a vendor product does not prove that the REST API implements the dashboard contract.

## Vendor evidence

### Ericsson

Ericsson Network IQ Statistics is described as a multi-vendor, multi-technology performance-management application. Ericsson documents collection and processing of data for performance reporting and resource planning, historical trend analysis, standard reports, and flexible custom reports for business-critical KPIs. The page also describes flexible KPI retrieval and visualisation through Gen AI Performance Insights. ENIQ Statistics supports ASCII, XML and ASN.1 data interfaces, with data transfer usually through a file interface or a network-element manager such as Ericsson Network Manager.

Source: [Ericsson Network IQ Statistics](https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-iq-statistics)

This strongly corroborates KPI reporting and performance-information retrieval. It does not document the declared vendor-neutral REST API, dashboard query resources, request/response schema, authentication model or API operation semantics. File/element-manager data interfaces are not equivalent to an analyst-facing or internal-application REST dashboard API.

### Nokia

Nokia NSP 25.11 documents a Network Health view that presents network-element and service KPIs in dashboard dashlets. Examples include total and unhealthy network elements/services and misaligned services. KPI selections link to filtered service or network-element lists, and the view refreshes every 30 seconds. Visibility is subject to user access-control settings.

Source: [NSP 25.11 Network and Service Assurance Guide: How do I get a quick view of my network health?](https://documentation.nokia.com/nsp/25-11/NSP_Network_and_Service_Assurance_Guide/nhdNetHealthStart.html)

This directly corroborates an operator-facing service KPI dashboard, KPI-to-object drill-down and refresh behaviour. It describes a Nokia-specific dashboard workflow, not a common REST request-response API for internal applications. It does not specify a shared KPI query endpoint, response schema or cross-vendor dashboard contract.

### Huawei

Huawei's iMaster NCE-IP Lite V100R024C00 data sheet describes a GUI for monitoring key network indicators and displaying collected performance statistics, with performance monitoring at network-element and network levels. It also documents RESTful northbound APIs for network performance monitoring and network monitoring, accessed through a unified API gateway. The same data sheet describes dashboard orchestration capabilities, including a dashboard designer and data catalogue.

Source: [HUAWEI iMaster NCE-IP Lite Data Sheet, V100R024C00](https://e.huawei.com/marketingcloud/pep/asset/20000001/Material/69298dc847294cbb8513272b8dc15d32/M3T1A590N1047085201440321785/HUAWEI%20iMaster%20V100R024C00%20NCE-IP%20Lite%20Data%20Sheet.pdf)

This is the clearest evidence that one vendor platform combines KPI/performance dashboard presentation with RESTful integration surfaces. The data sheet does not identify a specific REST operation or resource that serves the dashboard, nor a canonical KPI model or equivalent API boundary across vendors. The source is product- and release-specific; later lifecycle/support status is not established by this data sheet.

## Cross-vendor assessment

All three vendors corroborate the broad service capability of monitoring and reporting service/network KPIs, but the evidence describes different product surfaces:

- Ericsson documents KPI retrieval, performance reporting, standard/custom reports and file/element-manager data interfaces.
- Nokia documents an operator-facing dashboard, KPI drill-down and refresh behaviour.
- Huawei documents a KPI monitoring GUI, dashboard orchestration and RESTful northbound APIs for network performance/network monitoring.

The reviewed evidence does not establish a common REST request-response contract that serves a service KPI dashboard to internal applications. In particular, it does not establish whether the API returns KPI data, dashboard definitions, or a hosted dashboard surface. Nor does it establish shared KPI identifiers, metric semantics, dimensions, query parameters, response envelopes, access-control behaviour or refresh/freshness guarantees.

## Boundary findings and material gaps

1. **Boundary identity:** decide whether the interface is a KPI-data query API, dashboard-definition/configuration API, or hosted UI. Do not conflate these.
2. **Provider and consumer:** identify whether the OSS returns KPI data to an independently rendered internal application or renders/hosts the dashboard itself.
3. **REST contract:** define resources, methods, query parameters, request/response schemas, content negotiation and operation semantics.
4. **KPI identity:** define canonical KPI identifiers, catalogue ownership, vendor mappings and deprecation rules.
5. **Metric semantics:** define value types, units, formulas, aggregation, dimensions, thresholds and health-state vocabulary.
6. **Scope and correlation:** define service/resource identifiers, customer/tenant scope, topology relationships and drill-down references.
7. **Time semantics:** define time range, resolution, timezone, event/measurement time and treatment of late or missing data.
8. **Freshness and refresh:** define update latency, refresh interval, cache policy, staleness indicators and consistency expectations.
9. **Query behaviour:** define filtering, sorting, pagination, grouping, aggregation and limits on expensive queries.
10. **Response and errors:** define response envelopes, partial-data handling, empty results, validation errors, authorization failures and retry semantics.
11. **Security:** define authentication, authorization, resource-level visibility, tenant isolation and audit requirements.
12. **Versioning:** define API versioning, schema evolution and compatibility guarantees.
13. **Provenance:** identify source systems, collection time, calculation version and lineage for displayed KPI values.
14. **Vendor adaptation:** define which KPI concepts can be normalized and where vendor-specific KPI definitions or dashboard features remain explicit extensions.

## Recommendation

`remediate_boundary_definition`.

The service capability is corroborated by Ericsson, Nokia and Huawei. However, the public evidence establishes product dashboards, KPI reporting and (for Huawei) REST integration capability, not one shared REST API boundary. Resolve whether the consumer receives KPI data or dashboard content, then specify the canonical KPI/query contract, metric and time semantics, freshness, access control and response behaviour. If the intended boundary is only an operator GUI, the declared `rest-api` and `internal-application` classification should be reassessed through the owner-governed catalogue process rather than assumed correct.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; no source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-service-kpi-dashboard-pilot.csv`
- `interface-boundary-assessment-service-kpi-dashboard-pilot.csv`

The review uses the immutable Integration Interfaces, ISS and ISC pins listed above. Sources were reviewed on 2026-12-28. Reviewer recommendation is not owner approval; Issue #12 remains the controlling owner-admission workstream.
