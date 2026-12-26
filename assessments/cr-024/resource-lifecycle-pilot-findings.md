# Resource Lifecycle Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-resource-lifecycle`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-network-inventory-topology-resource-lifecycle`
- Exposure assertion: `rel:if-0581-exposes`
- Integration Interfaces baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-network-inventory-topology-resource-lifecycle/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-network-inventory-topology-resource-lifecycle/service.yaml`

The interface record binds to the Resource Lifecycle Service. The pinned ISS service lists this interface in `exposed_via`, and active `rel:if-0581-exposes` independently asserts the same service-to-interface relationship. The service contract is published and states: “Manage resource status and lifecycle states.” The interface and service are `active` with `governance.approval_status: proposed`. Binding and exposure are consistent; they do not constitute owner approval or prove a complete API contract.

## Declared boundary

The interface declares `rest-api`, `internal-application` and `request-response`. The Network Inventory & Topology subsystem of the Telecom Operations Support System (OSS) is the provider; internal OSS applications are consumers.

The service capability is plausible and supported at a product-capability level. The material ambiguity is the object whose lifecycle is managed. Vendor materials distinguish physical/logical/virtual inventory resources, services and service tunnels, and virtual network functions or cloud-native network functions. Those are related operational subjects, but their lifecycle models and authorities are not interchangeable.

## Vendor evidence

### Ericsson

Ericsson Adaptive Inventory is described as a service and resource inventory management solution spanning physical, logical and virtual network and service resources. Its product brief describes inventory lifecycle management and standards-based service/resource inventory models and REST APIs. The current portfolio description also covers lifecycle management, real-time inventory, planning, federation and reconciliation.

Sources:
- [Ericsson Adaptive Inventory product brief](https://www.ericsson.com/4a8442/assets/local/oss-bss/doc/ericsson-adaptive-inventory-product-brief.pdf)
- [Ericsson Adaptive Inventory portfolio description](https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/orchestration/adaptive-inventory)

This is the strongest direct evidence for lifecycle management of inventory resources and REST API implementation. Public materials do not expose the exact resource-specific state vocabulary, transition graph, transition guards, API paths, payloads, authorization or error semantics for this catalogue boundary.

### Nokia

Nokia NSP 26.4 documentation describes granular service lifecycle management. Services can be defined without deployment, planned with resources reserved, deployed with intended configuration synchronized to the network, and removed without being deleted entirely. Users can inspect services in lifecycle states and view deployed operational state. Nokia also states that service-management functions are available to OSS through programmable APIs and points to REST API reference material.

Sources:
- [NSP 26.4 Service Management Guide: overview](https://documentation.nokia.com/nsp/26-4/NSP_Service_Management_Guide/dt_sm_overview.html)
- [NSP 26.4 Service Management Guide: API support](https://documentation.nokia.com/nsp/26-4/NSP_Service_Management_Guide/dt_api_support.html)
- [NSP 24.11 Service Management Guide: service and tunnel lifecycle states](https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/3HE20028AAACTQZZA_V1_NSP%2024.11%20Service%20Management%20Guide.pdf)

This supports lifecycle management and programmable API access for services and service tunnels. It does not directly establish a generic resource lifecycle API or common lifecycle state machine for physical/logical inventory resources. Nokia's documentation also cautions that displayed lifecycle values depend on supported product intents and system configuration.

### Netcracker

Netcracker Core Domain Orchestration describes lifecycle orchestration of core services, network slices and VNFs/CNFs from onboarding and design through deployment, assurance and optimization. The solution combines service and network orchestration with Digital OSS functions including Active Resource Inventory, Configuration Management and Resource Monitoring. Netcracker's Digital OSS summary describes Active Resource Inventory as a real-time federated inventory and describes lifecycle actions for virtualized RAN functions, including onboarding, upgrading, decommissioning and moving network functions between management instances.

Sources:
- [Netcracker Core Domain Orchestration](https://netcracker.com/portfolio/solutions/intelligent-operations-automation/core-domain-orchestration)
- [Netcracker Digital OSS solution summary](https://www.netcracker.com/documents/pdf/analysys_mason_netcracker_digital_oss.pdf)

This supports lifecycle orchestration for services and virtualized network functions, with inventory as a supporting capability. It does not establish that Active Resource Inventory itself exposes a common resource lifecycle REST API or a resource-state transition model matching this interface.

## Cross-vendor assessment

All three declared vendors substantiate lifecycle-related capabilities in telecom inventory or orchestration products, but the evidence concerns different managed subjects and different layers:

- Ericsson directly describes lifecycle management for physical, logical and virtual inventory resources and standards-based REST APIs.
- Nokia directly documents service and service-tunnel lifecycle states and programmable API access.
- Netcracker documents lifecycle orchestration for services and VNFs/CNFs, supported by Active Resource Inventory.

This corroborates the broad operational need to manage lifecycle state across telecom resources and services. It does not establish a common REST resource model, lifecycle state vocabulary, transition graph, command semantics or authority model. In particular, service lifecycle and VNF/CNF orchestration should not be treated as equivalent to the lifecycle of generic inventory resources.

## Boundary findings and material gaps

1. **Managed subject:** the contract does not specify whether the lifecycle subject is a physical, logical or virtual resource, a service, a tunnel, a network function, or a defined subset.
2. **State model:** no canonical state vocabulary, state-machine graph, transition guards, preconditions or terminal-state rules are identified.
3. **Operation semantics:** no API paths, methods, command model, request/response schemas or asynchronous operation model are identified.
4. **Authority:** the contract does not say whether the service is authoritative for resource state or records/reflects changes mastered by another inventory, orchestration or domain system.
5. **Authorization and accountability:** actor/role permissions, approval requirements for consequential transitions, separation of duties and audit obligations are unspecified.
6. **Temporal semantics:** effective time, planned versus observed state, state history, reconciliation and stale/conflicting updates are not defined.
7. **Concurrency and idempotency:** transition concurrency, duplicate commands, retries, conflict handling and optimistic locking are unspecified.
8. **Interoperability:** vendor state models and lifecycle subjects differ. A vendor-specific mapping to a canonical state model is not evidenced.
9. **API security and operations:** authentication, authorization, error/status model, rate limits, retry behavior, versioning and deprecation are not specified.

## Recommendation

`remediate_boundary_definition`.

The service capability is corroborated, but the interface boundary is not yet sufficiently specified for implementation-level substitutability. Identify the authoritative API contract or explicitly declare a logical boundary realized through vendor-specific APIs. Define the managed subject, resource identity, lifecycle states and transitions, authority, authorization, audit/history, temporal semantics, concurrency, asynchronous operation handling and API error/versioning behavior. Require vendor-specific mappings that distinguish inventory-resource lifecycle from service and VNF/CNF orchestration.

The accountable owner should clarify whether this service controls authoritative resource lifecycle state or coordinates/records lifecycle changes mastered elsewhere. Any changes to source catalogue records require a separate owner-governed catalogue change.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; no source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-resource-lifecycle-pilot.csv`
- `interface-boundary-assessment-resource-lifecycle-pilot.csv`

The review uses the immutable Integration Interfaces, ISS and ISC pins listed above. Source publication dates are stated where available; otherwise retrieval currency is recorded. All three source pages were retrievable on 2026-12-26. Reviewer recommendation is not owner approval; Issue #12 remains the controlling owner-admission workstream.
