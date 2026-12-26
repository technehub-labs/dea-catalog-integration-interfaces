# Inventory Synchronization Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-inventory-synchronization`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-network-inventory-topology-inventory-synchronization`
- Exposure assertion: `rel:if-0579-exposes`
- Integration Interface baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-network-inventory-topology-inventory-synchronization/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-network-inventory-topology-inventory-synchronization/service.yaml`

The pinned interface is bound to the named Inventory Synchronization Service. The pinned ISS service declares the interface in `exposed_via`, and active `rel:if-0579-exposes` independently asserts the same service-to-interface relationship. The interface and service are `active` with `governance.approval_status: proposed`; the service contract is `published`. The binding and exposure are internally consistent. They do not constitute owner approval or proof of a technical file-transfer contract.

## Declared boundary

The interface declares `file-transfer`, `internal-machine` and `batch`. The published service offering is: “Synchronize inventory with network discovery.”

The provider is the Network Inventory & Topology OSS service; consumers are internal machines and integrations of the OSS. The intended outcome is synchronization of the OSS inventory with discovered network state. The record does not define a file producer/consumer, transfer direction, file format, batch trigger or schedule, snapshot/delta semantics, acknowledgement, retry or reconciliation-result contract.

The central boundary question is material: does the interface represent a batch file exchange, or does it represent network discovery and reconciliation performed through continuous or near-real-time platform functions and network protocols? The distinction affects interface kind, interaction pattern, operational semantics and substitutability.

## Vendor evidence

### Ericsson

Ericsson Adaptive Inventory describes a discovery framework and discovery/reconciliation capability supporting near-real-time inventory, federation and reconciliation of actual network resources against planned network design. Its product material describes a multi-vendor inventory platform and configurable adapter/integration capabilities.

Sources:
- [Ericsson Adaptive Inventory product brief](https://www.ericsson.com/4a8442/assets/local/oss-bss/doc/ericsson-adaptive-inventory-product-brief.pdf)
- [Ericsson Adaptive Inventory](https://www.ericsson.com/en/oss-bss/orchestration/ericsson-adaptive-inventory)

The evidence supports network discovery, reconciliation and inventory synchronization as a capability. It does not substantiate the catalogue's declared batch file-transfer boundary, nor a file format, batch schedule, file hand-off, acknowledgement, retry or reconciliation-result contract. Configurable adapters and SDKs do not prove this specific boundary.

### Nokia

Nokia NSP documentation describes active discovery rules that scan network address ranges, model-driven and classic device discovery, network mediation, and RESTCONF APIs for device discovery and management. Nokia's architecture documentation also describes an internal data synchronization framework that keeps the NSP network infrastructure view current and consistent with actual network configuration.

Sources:
- [NSP 25.8: How do I discover devices?](https://documentation.nokia.com/nsp/25-8/NSP_Device_Management_Guide/disc_rule_config.html)
- [NSP network mediation](https://documentation.nokia.com/nsp/24-8/NSP_System_Architecture_Guide/NSP-network-mediation.html)
- [NSP 24.11 System Architecture Guide](https://documentation.nokia.com/nsp/24-11/NSP_System_Architecture_Guide/NSP_System_Architecture_Guide_Issue_2.pdf)

The evidence supports discovery, mediation, synchronization and API-enabled device management. It does not establish a batch file-transfer interface. The documented discovery and synchronization mechanisms are platform workflows and network protocols; no shared batch file schema, export/import operation, delivery schedule, transfer acknowledgement or error/replay contract is specified.

### Netcracker

Netcracker Active Resource Inventory describes real-time discovery and synchronization with the network using dynamic protocols including BGP-LS, LLDP, NETCONF and CLI. Netcracker's Maxcom announcement identifies Discovery & Reconciliation as a capability supporting inventory and network synchronization.

Sources:
- [Netcracker Active Resource Inventory on AWS](https://www.netcracker.com/documents/pdf/netcracker_active_resource_inventory_on_aws.pdf)
- [NEC and Netcracker deliver additional solutions to expand Maxcom's OSS footprint](https://www.netcracker.com/news/press-releases/nec-and-netcracker-deliver-additional-solutions-to-expand-maxcom-s-end-to-end-oss-footprint)

The evidence directly supports network discovery/reconciliation and dynamic inventory synchronization. It does not substantiate the declared batch file-transfer interaction pattern or a file-based contract. The sources describe dynamic protocol-based synchronization and do not specify a common file payload, batch cadence, delivery semantics or transfer-level error handling.

## Cross-vendor assessment

All three declared vendors corroborate the broad capability of synchronizing OSS inventory with discovered network state. Their public material points to adapter-based discovery/reconciliation, platform synchronization frameworks and dynamic network protocols. This is meaningful capability corroboration, but it is not evidence that all three implement a common batch file-transfer boundary.

No reviewed source establishes a shared file format, transport, batch schedule, full/delta semantics, acknowledgement, retry/replay behavior or reconciliation result model. Nor do the sources prove that a single vendor-neutral file-transfer interface is the actual substitutable boundary across these products.

## Boundary findings and material gaps

1. **Interaction-pattern mismatch:** the catalogue declares batch, while vendor materials primarily describe near-real-time, continuous or protocol-mediated discovery and synchronization.
2. **Interface-kind uncertainty:** the declared `file-transfer` kind is not substantiated by the reviewed vendor evidence. Nokia documents RESTCONF APIs and network mediation; Netcracker documents BGP-LS, LLDP, NETCONF and CLI; Ericsson documents adapter-based discovery and reconciliation.
3. **Contract incompleteness:** no file schema, encoding, packaging, naming, manifest, checksum, versioning, transport, security, delivery or acknowledgement semantics are specified.
4. **Reconciliation semantics:** no common rules are defined for source-of-truth precedence, identity matching, conflict resolution, duplicate detection, deletion/tombstone handling, full versus delta synchronization, ordering or partial failures.
5. **Freshness and consistency:** no synchronization frequency, freshness objective, snapshot boundary, eventual-consistency expectation or drift threshold is defined.
6. **Failure and recovery:** retry, replay, quarantine, idempotency, partial-file handling, operational ownership, audit and retention are unspecified.
7. **Scope:** the service does not state which network domains, resource types, discovery sources or inventory layers are included, or whether topology and service inventory are in scope.

## Recommendation

`remediate_boundary_definition`.

The owner should first decide whether the intended boundary is specifically a batch file exchange or a broader network discovery/reconciliation integration. If batch file transfer is retained, define the complete file contract and transfer lifecycle. If the intended boundary is protocol/API-mediated or continuous synchronization, the interface kind and interaction pattern require an owner-governed catalogue change. If both patterns are genuinely needed, consider separate interface records rather than implying one common contract.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; the published service contract and active exposure relationship are not approval. No source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-inventory-synchronization-pilot.csv`
- `interface-boundary-assessment-inventory-synchronization-pilot.csv`

The review uses the immutable Integration Interface, ISS and ISC pins listed above. Vendor-source publication dates are recorded as not disclosed where the public page does not state one; retrieval/review date is 2026-12-26.
