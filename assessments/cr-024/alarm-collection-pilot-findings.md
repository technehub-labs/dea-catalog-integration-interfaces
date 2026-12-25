# CR-024 Alarm Collection Interface evidence review

## Scope and pinned binding

This tranche reviews the service-bound interface:

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-alarm-collection`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-fault-management-service-assurance-alarm-collection`
- Exposure relationship: `rel:if-0571-exposes`
- Declared systems: Ericsson OSS & Network Management, Nokia and Huawei.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `event-stream`, `internal-machine` and `streaming`; it is `active/proposed`. The bound ISS service is also `active/proposed`, with `service_contract.contract_status: published`. Its offering is: “Collect alarms and events from network elements.” Its declared consumers are internal machines and integrations of the Telecom Operations Support System.

The pinned ISS service record lists this interface in `exposed_via`. The pinned Integration Interface relationship registry contains active `rel:if-0571-exposes` from the Alarm Collection Service to this interface. The binding is consistent across the interface, service and relationship registry. It establishes association and exposure, not a complete event contract or production admission.

## Vendor evidence findings

### Ericsson OSS & Network Management

Ericsson's Transport Automation Controller product material describes alarm collection directly from network nodes or through Ericsson Network Manager, including alarm-to-link correlation and fault analytics. Ericsson's technology review on cloud-native observability describes legacy fault-management alarm interfaces and explains that telecom alarm/alert data commonly uses SNMP while other observability data uses a range of standard and proprietary encodings and transports.

This supports the declared alarm-collection capability and, importantly, demonstrates that the Ericsson landscape is not one uniform stream protocol. The public sources reviewed do not define the exact vendor-neutral interface's event envelope, schema, ordering, replay, acknowledgement or delivery guarantee.

### Nokia

Nokia's 5529 OSS Alarm Dispatcher retrieves alarm and state information from its access EMS, aggregates and formats alarms, then dispatches them to client OSS applications in real time or batch mode. The product page identifies a SOAP/XML northbound interface using MTOSI alarm formats, alarm retrieval and synchronization, acknowledgement support, and optional forwarding as SNMP traps.

This is the strongest public protocol evidence in the pilot. It is product-specific and includes both real-time and batch operation. The public page does not establish that Ericsson or Huawei expose the same SOAP/MTOSI contract, nor does it specify a common event-stream delivery guarantee, ordering, replay, retry or idempotency model.

### Huawei

Huawei's OSS Integration Service material describes a multi-vendor and multi-domain OSS stack that includes Fault Management. The Fault Management capability integrates EMS/network elements, provides centralized alarm management and a single alarm view, and supports cross-domain alarm handling, correlation rules and automatic ticket-creation rules.

The page supports the broad fault-management and alarm-collection capability. It does not publish a protocol, event schema, streaming behavior, acknowledgement model or delivery contract. It is solution-level evidence rather than a technical interface specification, and its product release currency is not disclosed.

## Cross-vendor and boundary assessment

The three declared vendors support the broad capability of collecting and managing network alarms and fault events. Their public evidence differs materially:

- Nokia documents a specific northbound SOAP/XML interface using MTOSI, with optional SNMP trap forwarding and both real-time and batch dispatch.
- Ericsson documents alarm collection from nodes or through ENM and describes a heterogeneous telecom alarm interface landscape including SNMP and other standardized or proprietary mechanisms.
- Huawei documents multi-vendor EMS integration and centralized alarm management but does not publish the technical protocol or event contract in the reviewed public material.

The service contract says “Collect alarms and events from network elements,” while the declared interface is an event stream for internal machine consumers. The records do not clarify whether the interface is the southbound collection boundary from network elements/EMS, the northbound normalized alarm stream to OSS consumers, or a composite of both. Nokia's public evidence explicitly concerns northbound dispatch from an EMS to client OSS applications, whereas Ericsson's product evidence includes collection directly from nodes or through ENM.

The service binding and active exposure relationship are correct. They do not establish that materially different vendor products expose the same event-stream boundary. The substitutability assertion is therefore not independently substantiated at the technical interface level.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Define whether southbound network-element/EMS ingestion and northbound normalized alarm delivery are separate interfaces.
2. Specify transport, framing, event envelope, schema and versioning rules.
3. Define alarm identity, managed-object/source identity, severity, probable cause and specific-problem vocabularies.
4. Distinguish stateful alarms from stateless events, and define raise, update, clear, acknowledgement and synchronization semantics.
5. Specify subscription/filtering, sequence, ordering, replay, retry, deduplication, idempotency and delivery guarantees.
6. Define backpressure, malformed-event/dead-letter handling, security, operator/tenant isolation, retention and audit lineage.
7. Map each vendor product and supported northbound/southbound connector to the exact contract. If protocols or directions differ materially, split the boundary or narrow the vendor-neutral interface identity.

## Governance posture

This assessment is limited to the immutable source revisions listed above. It does not change the Integration Interface record, ISS service record, lifecycle state, approval state or exposure relationship. The reviewer recommendation is not an owner decision. The interface and service remain `active/proposed`; owner admission remains controlled by [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

Vendor evidence register: `vendor-source-evidence-alarm-collection-pilot.csv`.

Interface assessment register: `interface-boundary-assessment-alarm-collection-pilot.csv`.
