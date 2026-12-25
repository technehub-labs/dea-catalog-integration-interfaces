# Impact Analysis Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-impact-analysis`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-network-inventory-topology-impact-analysis`
- Exposure assertion: `rel:if-0578-exposes`
- Integration Interface baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-network-inventory-topology-impact-analysis/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-network-inventory-topology-impact-analysis/service.yaml`

The pinned interface is bound to the named Impact Analysis Service. The pinned ISS service declares the interface in `exposed_via`, and active `rel:if-0578-exposes` independently asserts the same service-to-interface relationship. The interface and service are `active` with `governance.approval_status: proposed`; the service contract is `published`. The binding and exposure are internally consistent. They do not constitute owner approval or proof of a technical API contract.

## Declared boundary

The interface declares `rest-api`, `internal-application` and `request-response`. The published service contract is: “Assesses affected services from inventory topology.”

The provider is the Network Inventory & Topology OSS service and the consumer class is internal OSS applications. The intended outcome is an impact assessment identifying services affected by a resource, network condition or topology dependency. However, the source records do not identify the request subject or define whether the analysis concerns an active fault, planned maintenance, configuration change, topology change, reroute or another scenario.

## Vendor evidence

### Ericsson

Ericsson Expert Analytics correlates metrics and events from network nodes, probes, devices, OSS/BSS and other sources for subscriber-centric analysis. Ericsson describes predicting, prioritizing and resolving subscriber-impacting events. Its unified inventory/topology material explains how physical, logical and virtual resource dependencies support reasoning about affected customers and services.

Sources:
- [Ericsson Expert Analytics](https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/data-and-ai/expert-analytics)
- [Unified inventory: a critical data foundation for AI agents](https://www.ericsson.com/en/blog/2026/9/enabling-ai-agents-why-unified-real-time-inventory-is-the-foundation-for-autonomous-networks)

The evidence supports subscriber/service impact analysis and the topology/inventory dependency context. It does not define the declared Impact Analysis REST resource, request/response schema, query parameters, affected-service representation, dependency traversal semantics, authorization, pagination or error contract.

### Nokia

Nokia NSP CPAM documentation explicitly describes analyzing the impact of network failures on services, IP paths and LSPs, as well as configuration changes, dynamic LSP changes and reroutes over a specified period. Nokia's Service Inventory report identifies services affected by network/access interface changes or outages. Its Network and Service Assurance materials describe root-cause and impact-analysis workflows.

Sources:
- [NSP CPAM Impact Analysis overview](https://documentation.nokia.com/nsp/24-8/CPAM_User_Guide/ai8g7jjmsx.html)
- [NSP Service Inventory report](https://documentation.nokia.com/nsp/25-8/Analytics/ServiceInventoryReport.html)
- [NSP Network and Service Assurance](https://www.nokia.com/learning/solutions/nsp/network-service-assurance/)

This is the strongest direct corroboration of the declared capability. It does not establish a vendor-neutral REST operation or common API resource, request/response schema, impact severity taxonomy, service/customer identity model, dependency expansion rules, temporal consistency or error semantics matching this catalogue interface.

### Netcracker

Netcracker E2E Service Orchestration and Cross Domain Service Orchestration & Assurance describe service-level root-cause and impact analysis using events, metrics and telemetry across networks and cloud platforms. Netcracker's Active Resource Inventory provides a federated topology, service and resource view.

Sources:
- [E2E Service Orchestration](https://netcracker.com/portfolio/solutions/intelligent-operations-automation/e2e-service-orchestration)
- [Cross Domain Service Orchestration & Assurance](https://netcracker.com/portfolio/solutions/ai-native-autonomous-operations/cross-domain-service-orchestration-assurance)
- [Netcracker Digital OSS solution summary](https://www.netcracker.com/documents/pdf/analysys_mason_netcracker_digital_oss.pdf)

The evidence substantiates impact-analysis capability in a service-assurance/orchestration context and the inventory/topology foundation. It does not identify the declared standalone Network Inventory & Topology Impact Analysis REST interface, operations, request/response schema, impacted-service model, dependency semantics or equivalence to the Nokia and Ericsson implementation boundaries.

## Boundary assessment

Three distinct first-party vendor publishers support the broad capability of determining service impact from network conditions, events or topology dependencies. Nokia provides the most direct public description of impact analysis against services, paths and LSPs, including failure, configuration and reroute scenarios. Ericsson provides subscriber-impacting event analysis and topology dependency context. Netcracker documents service-level impact analysis in cross-domain assurance/orchestration.

This is capability corroboration, not proof of one substitutable REST boundary. The declared interface says REST API and request-response, but the reviewed sources do not establish the specific API endpoint, HTTP operation, request/response model or common result semantics. A platform's generic REST northbound interface must not be treated as evidence that this particular impact-analysis operation is exposed through it.

The service contract also leaves important semantics open:

- analysis subject and scenario types (fault, maintenance, configuration change, topology delta, reroute);
- topology scope and physical/logical/virtual resource coverage;
- resource-to-service/customer dependency graph and provenance;
- treatment of shared resources, redundancy, protection paths and cascading dependencies;
- topology snapshot/version, analysis time window and temporal consistency;
- affected service, customer, resource and path result identities;
- severity, impact extent, confidence and explanatory evidence;
- synchronous versus asynchronous execution and job/correlation identifiers;
- REST paths/methods, request/response schemas, filtering, pagination and versioning;
- authorization, tenant/operator scope, errors, partial results and stale-data semantics.

## Reviewer recommendation

`remediate_boundary_definition`.

The evidence supports the broad service-impact-analysis capability, but not a common standalone REST request-response contract. Define the analysis scenarios, dependency and temporal semantics, result model and API operations. Then obtain implementation-level evidence that each cited vendor system exposes the same boundary, rather than merely offering related analytics or assurance workflows.

This is an assessment-only recommendation. It is not an owner decision. No source catalogue record, lifecycle state, approval state or relationship is changed. Owner admission remains controlled separately through [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

## Evidence registers

- `vendor-source-evidence-impact-analysis-pilot.csv`
- `interface-boundary-assessment-impact-analysis-pilot.csv`
