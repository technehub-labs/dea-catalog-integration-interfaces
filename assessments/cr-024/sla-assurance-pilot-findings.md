# SLA Assurance Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-sla-assurance`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-fault-management-service-assurance-sla-assurance`
- Exposure assertion: `rel:if-0575-exposes`
- Integration Interface baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-fault-management-service-assurance-sla-assurance/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-fault-management-service-assurance-sla-assurance/service.yaml`

The pinned interface binds to the named SLA Assurance Service. The pinned service lists the interface in `exposed_via`, and active `rel:if-0575-exposes` independently asserts the same service-to-interface relationship. The interface and service are both `active` with `governance.approval_status: proposed`; the service contract is `published`. The binding and exposure are internally consistent. This does not constitute owner approval or technical contract evidence.

## Declared boundary

The interface declares `rest-api`, `internal-analyst` and `request-response`. The service contract is: “Track service degradation against SLAs.” The interface description asserts that materially different vendor implementations pass a substitutability test.

The provider-consumer direction can reasonably be read as an internal analyst querying the Fault Management & Service Assurance service for service-performance and SLA-compliance information. The records do not establish whether the API is read-only, invokes active measurement tests, configures assurance policies, or supports all of these. No API contract entity, endpoint, operation, request/response schema, error model or authorization profile is identified.

## Vendor evidence

### Ericsson

Ericsson's OSS discussion describes SLA-driven service assurance: monitoring whether a service meets contracted quality, correlating monitoring KPIs with a Network Slice Instance, reacting to SLA non-compliance and exposing the relevant capabilities through APIs. Its dependable-networks material distinguishes SLA, SLO and SLI and explains the relationship between contractual commitments and measurable indicators.

Sources:
- [Using OSS to catalyze network value – Ericsson and Vodafone](https://www.ericsson.com/en/blog/2022/11/catalyze-5g-network-value-oss)
- [Achieving network dependability: the path forward](https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/dependable-networks)

This supports SLA-aware assurance capability and an API-exposure direction. It does not identify the declared ERO-FM-004 API, REST resources, operations, schemas, authentication, query semantics or breach-state model for internal analysts.

### Nokia

Nokia's Network Services Platform documentation describes Service Assurance for continuous SLA compliance, multi-vendor service monitoring and troubleshooting, and service-level tests. Nokia separately documents REST/RESTCONF APIs for OSS clients and CRUD operations on NSP objects. Its Service Assurance Agent measures latency, jitter, response time and packet loss, with results stored in SNMP tables queried by CLI or a management system.

Sources:
- [NSP Network Operations](https://documentation.nokia.com/nsp/26-4/NSP_System_Architecture_Guide/netfns.html)
- [NSP APIs](https://documentation.nokia.com/nsp/25-8/NSP_System_Architecture_Guide/NSP-APIs.html)
- [Service Assurance Agent overview](https://documentation.nokia.com/sas/26-9/books/dk-oam-diag/oam-saa.html)

This is the strongest explicit evidence of an OSS-facing REST/RESTCONF surface alongside SLA assurance capability. However, the reviewed material does not establish that the published REST operations expose the specific SLA measurements, SLO evaluation or breach records claimed by this interface. The documented SAA results path is SNMP-table based, and API availability depends on NSP installation options.

### Huawei

Huawei's IP Network Digital Map white paper describes SLA awareness, exception demarcation and location, service-quality measurement using IFIT and telemetry, and recovery/optimization to meet service SLAs. Huawei's next-generation OSS material describes real-time per-service/per-user SLA and KPI/KQI analysis, with service assurance able to trigger fulfillment and resource scheduling. Huawei's NCE material describes northbound APIs for integration with upper-layer OSS/orchestrators and tenant-level end-to-end service-performance measurement and visualization.

Sources:
- [IP Network Digital Map White Paper](https://carrier.huawei.com/~/media/cnbgv2/download/products/networks/ip-network-digital-map-white-paper-en-2024.pdf)
- [Next-gen OSS: Unleashing Network Potential](https://carrier.huawei.com/en/technical-topics/service/SolutionTopic/OSS/OSS1)
- [IP Private Line](https://info.support.huawei.com/info-finder/encyclopedia/en/IP%2BPrivate%2BLine.html)

This supports SLA measurement and assurance capability with northbound integration APIs. It does not publish the exact REST operations, payloads, SLA/SLO/SLI schema, breach query semantics, authorization model or lifecycle contract for the declared internal-analyst consumer.

## Boundary assessment

Three distinct first-party vendor publishers substantiate the general SLA assurance capability. Nokia and Huawei provide explicit API integration evidence, while Ericsson describes API exposure at architecture level. Nevertheless, the evidence does not establish that the three implementations expose the same SLA assurance REST boundary or that the declared internal-analyst request-response interaction is implemented through equivalent operations and data contracts.

The service contract is materially under-specified. At minimum, the boundary requires:

- SLA identity, contractual/operational scope and system of record;
- service, tenant, customer, network-slice and resource identifiers;
- SLO/SLI definitions, units, thresholds and measurement provenance;
- measurement sources, sampling interval, aggregation and evaluation windows;
- availability, latency, packet loss, jitter and other KPI semantics;
- breach detection, start/duration, severity, recovery and acknowledgement states;
- historical queries, reporting periods and evidence lineage;
- distinction between passive telemetry queries and active service-level test invocation;
- API operations, request/response schemas, filtering, pagination and timestamp semantics;
- authentication, authorization, audit, consistency, error handling and event-notification responsibilities.

The current records also conflate SLA definition/management with SLA monitoring and assurance. These are related but distinct responsibilities. The interface must state whether it reads existing SLA commitments and assurance results, manages SLA/SLO definitions, invokes tests, or initiates remediation.

## Reviewer recommendation

`remediate_boundary_definition`.

The vendor evidence supports the business capability and partial API integration patterns, but not the declared common REST contract. The substitutability assertion is not independently substantiated. Define the precise consumer use cases, SLA data model, operations and semantics, then obtain API-level evidence for the declared vendor implementations.

This is an assessment-only recommendation. It is not an owner decision. No source catalogue record, lifecycle state, approval state or relationship is changed. Owner admission remains controlled separately through [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

## Evidence registers

- `vendor-source-evidence-sla-assurance-pilot.csv`
- `interface-boundary-assessment-sla-assurance-pilot.csv`
