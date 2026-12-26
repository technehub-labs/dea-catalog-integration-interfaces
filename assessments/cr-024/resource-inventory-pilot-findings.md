# Resource Inventory Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-resource-inventory`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-network-inventory-topology-resource-inventory`
- Exposure assertion: `rel:if-0580-exposes`
- Integration Interfaces baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-network-inventory-topology-resource-inventory/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-network-inventory-topology-resource-inventory/service.yaml`

The pinned interface is bound to the named Resource Inventory Service. The pinned ISS service lists this interface in `exposed_via`, and active `rel:if-0580-exposes` independently asserts the same service-to-interface relationship. The service contract is published and states: “Maintain network resource inventory.” The interface and service records are `active` with `governance.approval_status: proposed`. The binding and exposure are internally consistent; they do not constitute owner approval or prove a fully specified API contract.

## Declared boundary

The interface declares `rest-api`, `internal-application` and `request-response`. The provider is the Network Inventory & Topology OSS service; consumers are internal applications of the Telecom Operations Support System (OSS).

The service capability is coherent and well supported: maintain a network resource inventory. The unresolved question is not whether vendors provide resource inventory. They do. The question is whether the catalogue defines a sufficiently precise, vendor-neutral REST boundary that internal OSS applications can consume without depending on undocumented product-specific resource models or operations.

## Vendor evidence

### Ericsson

Ericsson Adaptive Inventory is described as a service and resource inventory management solution spanning physical, logical and virtual network and service resources. The product brief describes standards-based service and resource inventory models and REST APIs supporting different vendors and technologies. Ericsson's portfolio description also covers inventory lifecycle management, real-time inventory, multi-vendor/multi-technology networks, resource relationships, federation and reconciliation.

Sources:
- [Ericsson Adaptive Inventory product brief](https://www.ericsson.com/4a8442/assets/local/oss-bss/doc/ericsson-adaptive-inventory-product-brief.pdf)
- [Ericsson Adaptive Inventory portfolio description](https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/orchestration/adaptive-inventory)

This is strong evidence for both resource inventory capability and a REST API implementation approach. The public material does not expose the specific API paths, HTTP methods, resource representations, query/filter semantics, pagination, authentication profile, error model or exact service contract represented by this catalogue boundary.

### Nokia

Nokia NSP documentation describes equipment, service and network-topology inventory. The documented inventory includes managed network elements, shelves, fans, power supplies, slots, cards, modules, ports, LAGs, services, service sites, service endpoints, tunnel bindings and links. Nokia's Device Management Guide states that NE inventory information is also available through RESTCONF APIs. The network-wide inventory documentation describes searchable object lists and inventory categories.

Sources:
- [NSP 25.8 Enterprise Guide: Network Inventory](https://documentation.nokia.com/nsp/25-8/NSP_Enterprise_Guide/NSP_Enterprise_Guide_Issue_1.pdf)
- [NSP 25.4 Device Management Guide: NE inventory](https://documentation.nokia.com/nsp/25-4/NSP_Device_Management_Guide/NSP_Device_Management_Guide_Issue_3.pdf)
- [NSP 26.4: Network Search and Inventory](https://documentation.nokia.com/nsp/26-4/NSP_Network_and_Service_Assurance_Guide/nhdDataPage.html)

This is strong evidence for network resource inventory and a RESTCONF-based resource-access surface. It does not establish the exact RESTCONF/YANG resources, common resource identity and relationship model, API operations or contract equivalence with Ericsson and Netcracker. RESTCONF is not automatically interchangeable with an unspecified REST/JSON contract.

### Netcracker

Netcracker Active Resource Inventory is described as a real-time, federated, multi-layer view of physical and logical resource inventory, location, equipment, capacity, IT infrastructure and network topology. Its product material describes dynamic discovery and synchronization through BGP-LS, LLDP, NETCONF and CLI. Netcracker also describes active inventory as a consistent source of resource data for the BSS/OSS and enterprise application ecosystem.

Sources:
- [Netcracker Active Resource Inventory on AWS](https://www.netcracker.com/documents/pdf/netcracker_active_resource_inventory_on_aws.pdf)
- [Dynamic Networks Require a New Breed of Resource Inventory](https://netcracker.com/blog/dynamic-networks-require-a-new-breed-of-resource-inventory)
- [Netcracker Digital OSS solution summary](https://netcracker.com/documents/pdf/analysys_mason_netcracker_digital_oss.pdf)

This is strong evidence for resource inventory capability and broad integration. The reviewed public sources do not disclose the specific REST API resources, operations, payload schemas, filters, pagination, authorization or error semantics for this service boundary. Protocol-based discovery and synchronization do not themselves establish the REST contract.

## Cross-vendor assessment

All three declared vendors substantiate resource inventory capabilities across network resources, topology and operational processes. Ericsson explicitly documents standards-based REST APIs; Nokia documents RESTCONF access to inventory; Netcracker documents federated multi-layer inventory with dynamic discovery and synchronization.

This evidence supports the service's conceptual boundary and its role in the OSS. It does not establish that the three products expose equivalent REST resources, operations, payloads or semantics. REST and RESTCONF are implementation approaches, not proof of a common contract. Nor does the evidence determine whether “Maintain” includes authoritative mutation, or whether this service is principally a read/query interface over inventory mastered elsewhere.

## Boundary findings and material gaps

1. **API contract identity:** no canonical API contract or OpenAPI/YANG artifact is identified by the interface record.
2. **Resource model:** resource types, canonical identifiers, attributes, polymorphism and resource lifecycle states are unspecified.
3. **Relationship model:** parent/child, containment, connectivity, topology and service/resource associations need defined semantics and navigation rules.
4. **Operation scope:** the service offering “Maintain network resource inventory” does not distinguish read/query access from create/update/delete authority, or identify which internal applications may mutate inventory.
5. **Query semantics:** filters, sorting, pagination, bulk retrieval, partial representations and consistency of multi-resource queries are not defined.
6. **Interoperability:** vendor REST and RESTCONF models may differ in resource naming, identifiers, relationships, state, extensions and supported operations. A mapping to a canonical contract is not evidenced.
7. **Concurrency and versioning:** ETags, optimistic concurrency, API versioning, backward compatibility and deprecation policy are unspecified.
8. **Security and error handling:** authentication, authorization, audit, error/status model, rate limits and retry semantics are not defined.
9. **Data authority and freshness:** source-of-truth precedence, federation behavior, update propagation, freshness objectives and reconciliation semantics need to be explicit.

## Recommendation

`remediate_boundary_definition`.

The conceptual resource-inventory service is corroborated across all three vendors, and Ericsson/Nokia provide direct evidence of API-based access. The catalogue should identify the authoritative API contract or explicitly declare this as a logical interface realized through vendor-specific APIs. It should define resource types, identifiers, relationships, operation scope, query semantics, versioning, concurrency, security, errors and data-authority/freshness semantics. Vendor-specific mappings should demonstrate how each implementation realizes the canonical boundary and where extensions or non-equivalent behavior remain.

The accountable owner should clarify whether “Maintain” means read/query access, mutation, or both. If mutation is in scope, authority and lifecycle rules must be explicit. Any changes to source catalogue records require a separate owner-governed catalogue change.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; the published service contract and active exposure relationship are not approval. No source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-resource-inventory-pilot.csv`
- `interface-boundary-assessment-resource-inventory-pilot.csv`

The review uses the immutable Integration Interface, ISS and ISC pins listed above. Dates are recorded from source publication metadata where disclosed; otherwise the source's publication date is marked as not disclosed or approximate and the retrieval/review date is 2026-12-26.
