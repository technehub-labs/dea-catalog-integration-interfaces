# Capacity Reporting Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-capacity-reporting`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-network-inventory-topology-capacity-reporting`
- Exposure assertion: `rel:if-0577-exposes`
- Integration Interface baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-network-inventory-topology-capacity-reporting/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-network-inventory-topology-capacity-reporting/service.yaml`

The pinned interface binds to the named Capacity Reporting Service. The pinned service lists the interface in `exposed_via`, and active `rel:if-0577-exposes` independently asserts the same service-to-interface relationship. The interface and service are both `active` with `governance.approval_status: proposed`; the service contract is `published`. Binding and exposure are internally consistent. This is not owner approval or technical contract evidence.

## Declared boundary

The interface declares `file-transfer`, `internal-analyst` and `batch`. The service contract is: “Reports network capacity and utilization by region.”

The provider is the Network Inventory & Topology OSS service and the consumer class is internal analysts. A reasonable interpretation is that the service produces regional capacity/utilization reports for analyst consumption. The source records do not say whether analysts request reports, retrieve scheduled outputs, subscribe to delivery, or receive pushed files. They also do not define report formats, measures, regional roll-up semantics, transport or delivery guarantees.

## Vendor evidence

### Ericsson

Ericsson Network IQ Statistics is described as a multi-vendor, multi-technology performance-statistics application. Ericsson identifies historical trends and capacity-utilization analysis, standard reports, flexible custom reporting and file-based data transfer. Adaptive Inventory separately provides network/resource inventory, capacity management, capacity forecasting and planning capabilities.

Sources:
- [Ericsson Network IQ Statistics](https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-iq-statistics)
- [Ericsson Adaptive Inventory](https://www.ericsson.com/en/oss-bss/orchestration/ericsson-adaptive-inventory)

These sources substantiate capacity analytics and reporting. They do not identify the declared ERO-NI-002 batch file schema, report catalogue, regional aggregation rules, delivery protocol, schedule, naming convention, data dictionary or export contract for internal analysts. Network IQ Statistics and Adaptive Inventory are distinct product capabilities; they should not be treated as one proven implementation of the declared interface.

### Nokia

Nokia NSP documentation describes generated and scheduled port/interface utilization reports, including capacity-planning use cases. NSP inventory supports equipment inventory and license-capacity tracking. Nokia's Analytics product information describes report execution, export and distribution, alongside OSS integration surfaces.

Sources:
- [NSP Ports and Interfaces Utilization Summary report](https://documentation.nokia.com/nsp/26-4/Analytics/PortsInterfacesUtilSummaryReport.html)
- [NSP Inventory overview](https://documentation.nokia.com/nsp/25-8/User_Guide/Overview-MngngInvnt.html)
- [Nokia NSP Analytics product information](https://onestore.nokia.com/asset/f/202101/)

The sources substantiate report outputs and capacity-planning use, including exports. They do not establish a common regional network-capacity report format, file-transfer protocol, complete topology/resource scope, batch delivery contract or report schema equivalent to other vendors.

### Netcracker

Netcracker describes Active Resource Inventory as a federated, real-time view of network topology, services and resources, with capacity capabilities, automated resource assignment, discovery and network synchronization. Its Digital OSS material describes capacity management and resource optimization as part of network operations.

Sources:
- [Netcracker Active Resource Inventory on AWS](https://netcracker.com/documents/pdf/netcracker_active_resource_inventory_on_aws.pdf)
- [Netcracker Digital OSS solution summary](https://www.netcracker.com/documents/pdf/analysys_mason_netcracker_digital_oss.pdf)

The evidence supports inventory and capacity-management capability. It does not demonstrate the declared batch capacity-reporting interface, report output format, regional utilization aggregation, export/delivery mechanism or a consumer-facing contract equivalent to the Ericsson and Nokia reporting surfaces.

## Boundary assessment

Three distinct first-party vendor publishers substantiate adjacent capacity-management and reporting capabilities. Ericsson and Nokia document report generation and export/file-oriented patterns. Netcracker's public evidence is stronger for real-time active inventory, capacity capability and resource optimization than for analyst-oriented batch report delivery. The three implementations therefore do not independently establish one substitutable batch file-transfer interface.

The current boundary combines several related but distinct information products and functions: inventory-derived capacity, performance-statistics utilization, forecasting, planning and resource assignment. The service contract does not say which are in scope.

At minimum, the boundary requires:

- regional hierarchy, geography and roll-up rules;
- network domain, technology and resource coverage;
- definitions and units for capacity, utilization, headroom and reservations;
- separation of observed, forecast and reserved capacity;
- measurement windows, sampling, aggregation and snapshot semantics;
- source provenance, freshness, reconciliation and data-quality rules;
- report catalogue, parameters and consumer use cases;
- file format, schema, encoding, naming, versioning and metadata;
- transfer protocol, endpoint, authentication, encryption and integrity checks;
- scheduling, delivery acknowledgement, retry, retention and replay semantics;
- large-report partitioning, pagination and completeness controls;
- authorization, audit and ownership of report definitions.

## Reviewer recommendation

`remediate_boundary_definition`.

The evidence supports capacity analytics, utilization reporting and network inventory capabilities, but not a common regional batch file-transfer contract. Define the report products, measures, scope, output schema and delivery semantics, then obtain implementation-level evidence for the declared vendor systems. Consider separating reporting from forecasting, planning and resource assignment where those are not part of the same consumer boundary.

This is an assessment-only recommendation. It is not an owner decision. No source catalogue record, lifecycle state, approval state or relationship is changed. Owner admission remains controlled separately through [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

## Evidence registers

- `vendor-source-evidence-capacity-reporting-pilot.csv`
- `interface-boundary-assessment-capacity-reporting-pilot.csv`
