# Topology Discovery & Modeling Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-topology-discovery-modeling`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-network-inventory-topology-topology-discovery-modeling`
- Exposure assertion: `rel:if-0582-exposes`
- Integration Interfaces baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-network-inventory-topology-topology-discovery-modeling/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-network-inventory-topology-topology-discovery-modeling/service.yaml`

The interface `service_binding`, pinned ISS `exposed_via` declaration and active `rel:if-0582-exposes` assertion resolve to the same service/interface pair. The published service contract states: “Discover and model network topology.” The interface and service are `active` with `governance.approval_status: proposed`. The binding is consistent; it does not establish owner approval or a complete exchange contract.

## Declared boundary

The interface declares `file-transfer`, `internal-machine` and `batch`. The Network Inventory & Topology sub-system of the Telecom Operations Support System (OSS) is the provider; internal machine consumers and integrations of the OSS are consumers.

The broad service capability is well corroborated. The material issue is the declared integration mechanism. The reviewed vendor materials describe adapter-based near-real-time discovery, database-backed topology synchronization, REST API operations, protocol-mediated discovery and export of inventory object lists. They do not establish a common batch file-transfer topology exchange contract.

## Vendor evidence

### Ericsson

Ericsson Adaptive Inventory provides a discovery framework for building and managing inventory through adapters. The product brief describes it as a central topology information database with predefined multi-layer topology models, covering wireless RAN and core, fixed networks, IP Layer 2/3 and ETSI NFV domains. It describes near-real-time inventory, discovery and reconciliation, and standards-based service/resource inventory models and REST APIs.

Sources:
- [Ericsson Adaptive Inventory product brief](https://www.ericsson.com/4a8442/assets/local/oss-bss/doc/ericsson-adaptive-inventory-product-brief.pdf)
- [Ericsson Adaptive Inventory portfolio description](https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/orchestration/adaptive-inventory)

This directly supports topology discovery, modelling and reconciliation. The material describes adapter-based near-real-time discovery and a central topology model, not a common batch file-transfer exchange or a published vendor-neutral topology export schema for this interface.

### Nokia

Nokia NSP exposes equipment, service and network-topology inventories covering network elements, cards, ports, links, LSPs, services and service components. Object lists can be filtered and exported to CSV. Separately, the IGP Topology Discovery Service synchronizes with VSR-NRC and populates an NSP PostgreSQL database with topology information. Nokia documents REST APIs for selected topology cleanup operations. Its Multi-layer Discovery and Visualization feature supports IP/optical topology discovery and T-API-based integration with optical domain controllers.

Sources:
- [NSP 26.4 Network and Service Assurance Guide: Network Search and Inventory](https://documentation.nokia.com/nsp/26-4/NSP_Network_and_Service_Assurance_Guide/nhdDataPage.html)
- [NSP 26.4 System Architecture Guide: Network Operations](https://documentation.nokia.com/nsp/26-4/NSP_System_Architecture_Guide/netfns.html)
- [NSP 25.11 System Architecture Guide: Resource Control and Multi-layer Discovery](https://documentation.nokia.com/nsp/25-11/NSP_System_Architecture_Guide/resctl.html)

This supports topology discovery, inventory and modelling/storage. CSV export is documented for inventory object lists; it does not prove a standardized batch topology file-exchange contract between OSS applications. The topology discovery service is service-mediated and database-backed, with REST APIs used for selected operations.

### Netcracker

Netcracker Active Resource Inventory is described as a real-time federated view of network topology, services and resources across physical, virtual and cloud-native network functions. The Digital OSS solution summary describes real-time discovery and network synchronization using NETCONF, BGP-LS, LLDP and CLI. Netcracker's Network Domain Orchestration material describes active inventory for real-time network discovery and open APIs in a cloud-native microservices architecture.

Sources:
- [Netcracker Digital OSS solution summary](https://www.netcracker.com/documents/pdf/analysys_mason_netcracker_digital_oss.pdf)
- [Netcracker Network Domain Orchestration](https://www.netcracker.com/portfolio/solutions/intelligent-operations-automation/network-domain-orchestration)

This is strong evidence for topology discovery and federated modelling, but the synchronization is protocol/adaptor-driven and real-time. The reviewed sources do not establish a shared batch file-transfer topology exchange, canonical file schema or common batch delivery semantics.

## Cross-vendor assessment

All three declared vendors corroborate the service capability of network topology discovery and modelling:

- Ericsson provides adapter-based discovery, near-real-time reconciliation and a central multi-layer topology model.
- Nokia documents topology inventory, IGP discovery/synchronization, exportable inventory object lists and selected REST operations.
- Netcracker documents real-time federated topology inventory and discovery/synchronization using network protocols.

This is capability corroboration, not proof of the declared common `file-transfer` / `batch` boundary. The mechanisms evidenced by the vendors are heterogeneous: adapters and near-real-time reconciliation, service-mediated synchronization and REST operations, CSV export of inventory lists, and protocol-driven real-time discovery. None of these, alone or together, specifies a shared topology file exchange.

## Boundary findings and material gaps

1. **Topology scope:** the service does not specify which topology domains/layers and entity classes are in scope.
2. **Canonical model:** node, link, endpoint, termination, relationship, attribute and identifier semantics are unspecified.
3. **Authority and federation:** no source-of-truth, multi-source precedence, federation or conflict-resolution rules are stated.
4. **Discovery/reconciliation:** discovery scope, cadence, reconciliation, stale-object handling and consistency requirements are undefined.
5. **Batch semantics:** no batch window, cadence, snapshot/delta distinction, effective time or ordering guarantee is defined.
6. **File contract:** no format, encoding, compression, naming, partitioning, manifest or schema/version contract is identified.
7. **Transfer and security:** no transfer protocol, endpoint, authentication, authorization, encryption or integrity control is identified.
8. **Delivery reliability:** no completeness check, checksum, acknowledgement, retry, replay, idempotency or duplicate handling is specified.
9. **Validation and error handling:** no rejection report, partial acceptance rule, error taxonomy or recovery procedure is defined.
10. **Vendor mapping:** no mapping is provided between the canonical topology model and vendor-specific discovery adapters, protocols or exported inventory objects.

## Recommendation

`remediate_boundary_definition`.

The service capability is strongly corroborated, but the declared batch file-transfer mechanism is not established as a common substitutable vendor boundary. Provide the authoritative batch file-transfer specification, or explicitly identify the catalogue interface as a logical boundary realized through vendor-specific adapters and protocols. Any change to the declared interface kind or interaction pattern must be made through a separate owner-governed source-catalogue change, not this assessment.

At minimum, define topology scope and canonical model; source authority and reconciliation; snapshot/delta and effective-time semantics; file format and schema versioning; batch schedule and transfer protocol; security and integrity; acknowledgements, retries and replay; validation/rejection; and vendor-specific mappings. Distinguish inventory object-list export from a full topology snapshot/delta contract.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; no source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-topology-discovery-modeling-pilot.csv`
- `interface-boundary-assessment-topology-discovery-modeling-pilot.csv`

The review uses the immutable Integration Interfaces, ISS and ISC pins listed above. Source publication dates are stated where available; otherwise retrieval currency is recorded. The cited public sources were retrievable on 2026-12-26. Reviewer recommendation is not owner approval; Issue #12 remains the controlling owner-admission workstream.
