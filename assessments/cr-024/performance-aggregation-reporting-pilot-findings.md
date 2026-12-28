# Performance Aggregation & Reporting Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-performance-management-performance-aggregation-reporting`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-performance-management-performance-aggregation-reporting`
- Exposure assertion: `rel:if-0584-exposes`
- Integration Interfaces baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-performance-management-performance-aggregation-reporting/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-performance-management-performance-aggregation-reporting/service.yaml`

The interface `service_binding`, pinned ISS `exposed_via` declaration and active `rel:if-0584-exposes` assertion resolve to the same service/interface pair. The published service contract states: “Aggregate and report network performance.” The interface and service are `active` with `governance.approval_status: proposed`. Binding consistency does not establish owner approval or a complete batch contract.

## Declared boundary

The interface declares `file-transfer`, `internal-analyst` and `batch`. The Performance Management sub-system of the Telecom Operations Support System (OSS) is the provider; internal analysts across the Telecommunications organization are the consumers.

The three declared vendor references all support performance aggregation and reporting capability. The unresolved issue is not whether vendors can produce performance reports. It is whether the declared boundary specifies a common machine-to-machine batch file exchange that materially different vendor implementations can fulfil with predictable, interoperable artefacts and delivery semantics.

## Vendor evidence

### Ericsson

Ericsson Network IQ Statistics is described as a multi-vendor, multi-technology performance-management application. It collects and processes performance data for reporting and resource planning, supports historical trend analysis, standard reports and flexible custom KPI reports. Ericsson identifies ASCII, XML and ASN.1 data interfaces and says data transfer is usually via a file interface or a network element manager such as Ericsson Network Manager.

Source: [Ericsson Network IQ Statistics](https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-iq-statistics)

This directly supports performance aggregation/reporting and demonstrates file-mediated data interfaces in the product ecosystem. It does not define the interface's outbound batch package, report schema, schedule, manifest, delivery acknowledgement, retry/replay or retention contract. The existence of ASCII/XML/ASN.1 data interfaces is not evidence that the same formats, structures or semantics are used for the declared service's report delivery.

### Nokia

Nokia NSP Analytics generates reports and dashboard views from collected raw and aggregated data. Aggregation levels vary by report type and include hourly, daily and monthly granularity. Reports can be scheduled or saved for rerun, and exported in formats including Excel, CSV, DOCX, RTF, ODT, ODS and PPTX. Nokia's Network Operations Analytics documentation describes collection, storage and aggregation of event, performance and volumetric data, with prepackaged and ad-hoc reports and dashboards.

Sources:
- [NSP 25.8 Analytics: What is Analytics?](https://documentation.nokia.com/nsp/25-8/Analytics/usingapp.html)
- [NSP 25.4 Analytics: What are reports and dashboards?](https://documentation.nokia.com/nsp/25-4/Analytics/What-are-reports-and-dashboards.html)
- [NSP 26.4 System Architecture Guide: Network Operations](https://documentation.nokia.com/nsp/26-4/NSP_System_Architecture_Guide/netfns.html)

Nokia provides the clearest evidence of aggregation granularity, scheduled/rerunnable report generation and export formats. However, product-level report scheduling and user export do not establish a common machine-to-machine file-transfer contract, shared report schema, delivery manifest, handoff protocol, acknowledgement, retry/replay or retention semantics.

### Huawei

Huawei's iManager U2000 product page describes collection of performance indicators, performance monitoring, trend analysis of historical performance data and performance analysis reports. Its iWeb report system supports template-based report development, web-based report generation, distribution and management; reports may be generated automatically or manually and saved in multiple formats with charts and tables.

Source: [Huawei iManager U2000](https://enterprise.huawei.com/nla/products/network/network-management/imanager/hw-144337.htm)

This corroborates performance aggregation/reporting capability and configurable report generation/distribution. The page does not define the common batch file-exchange contract, output schema, schedule/delivery guarantees, manifest, acknowledgements, retries or retention. U2000 is a legacy product-family evidence anchor; the reviewed page does not establish its current lifecycle or present-day deployment status. It must not be treated as proof of current product support or implementation equivalence with Ericsson and Nokia.

## Cross-vendor assessment

All three declared vendors corroborate the service capability:

- Ericsson provides performance statistics, KPI reporting, historical trends and file-mediated data interfaces.
- Nokia provides the most detailed current release documentation for aggregation intervals, report scheduling, reruns and downloadable report formats.
- Huawei documents performance indicators, historical trend analysis and automatic/manual report generation and distribution, but the evidence relates to the U2000 product family and does not establish current support status.

This is capability corroboration, not proof of a common batch file-transfer boundary. The products expose different report catalogues, aggregation controls, data interfaces and delivery surfaces. No reviewed source establishes a common file package, report schema, schedule, delivery guarantee or reconciliation model.

## Boundary findings and material gaps

1. **Report catalogue:** report identifiers, definitions, ownership and versioning are not specified.
2. **Metric semantics:** KPI identifiers, units, formulas, calculation versions and provenance are undefined.
3. **Aggregation semantics:** interval, timezone, cut-off, window alignment, late data and correction policy are unspecified.
4. **Selection semantics:** dimensions, filters, grouping, scope and report parameter validation are absent.
5. **Output schema:** no canonical file format, schema, schema version or per-report mapping is referenced.
6. **Batch packaging:** file naming, partitioning, package layout, manifest, encoding, compression, encryption and signing are unspecified.
7. **Transfer mechanism:** no endpoint, protocol profile, transfer ownership, network zone or handoff procedure is defined.
8. **Scheduling and delivery:** schedule, cut-off, delivery window, atomicity and completeness rules are absent.
9. **Integrity and receipt:** no checksum, acknowledgement, receipt, retry, replay, idempotency or duplicate-handling semantics are stated.
10. **Failure and reconciliation:** no failure notification, error report, reconciliation process or partial-batch handling is defined.
11. **Retention and security:** retention, archival, deletion, data classification and access control are unspecified.
12. **Vendor mapping:** no mapping is provided between the canonical report model and Ericsson, Nokia or Huawei native report/data structures.

## Recommendation

`remediate_boundary_definition`.

The service capability is strongly corroborated, but the declared `file-transfer` / `batch` boundary is not established as a common interoperable vendor contract by the reviewed public evidence. Define and pin a batch file-exchange contract before treating the interface as implementation-ready. Distinguish product UI export from machine-to-machine batch delivery. Where vendor implementations require adapters or different report formats, specify canonical mappings while retaining source-native artefacts.

At minimum, define report catalogue and KPI semantics; aggregation interval and timezone; reporting periods and late-data handling; filters and dimensions; output formats and schema versions; file naming, partitioning and manifests; encoding, compression, encryption and signing; transfer channel and endpoint ownership; schedule, cut-off and delivery window; completeness, integrity and acknowledgement; retry, replay and idempotency; failure notification and reconciliation; retention and access control; and versioning.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; no source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-performance-aggregation-reporting-pilot.csv`
- `interface-boundary-assessment-performance-aggregation-reporting-pilot.csv`

The review uses the immutable Integration Interfaces, ISS and ISC pins listed above. Publication/update dates are stated where available; otherwise the review records date-not-disclosed and the retrieval date. Sources were reviewed on 2026-12-28. Reviewer recommendation is not owner approval; Issue #12 remains the controlling owner-admission workstream.
