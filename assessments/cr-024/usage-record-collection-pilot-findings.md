# CR-024 Usage Record Collection Interface evidence review

## Scope and pinned binding

This tranche reviews the service-bound interface:

- Interface: `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-usage-record-collection`
- Bound service: `dea:information-system-service-telecom-business-support-system-bss-mediation-charging-usage-record-collection`
- Exposure relationship: `rel:if-0548-exposes`
- Declared systems: Amdocs BSS Suite, DigitalRoute MediationZone and MATRIXX.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `event-stream`, `internal-machine` and `streaming`; it is `active/proposed`. The bound ISS service is also `active/proposed`, with `service_contract.contract_status: published`. Its offering is: “Collect usage records from network elements.”

The pinned ISS service record lists this interface in `exposed_via`. The pinned Integration Interface relationship registry contains active `rel:if-0548-exposes` from the Usage Record Collection Service to this interface. The binding is consistent across the interface, service and relationship registry. It establishes association and exposure, not a complete event contract or production admission.

## Vendor evidence findings

### Amdocs BSS Suite

Amdocs' *Charging Ahead in Real Time* white paper describes Amdocs Convergent Charging and Billing as part of its BSS suite, with real-time charging, usage queries and service control. The architecture places mediation alongside charging, billing and policy control. Amdocs' current Monetization material describes real-time charging, billing and event-based monetization capabilities.

The evidence supports the broad BSS charging and usage-processing context. The older white paper is not current API evidence, and the current product-family material does not document the exact declared Amdocs BSS Suite identifier's Usage Record Collection event-stream interface. No event envelope, protocol, schema or delivery semantics are published in the sources reviewed.

### DigitalRoute MediationZone

DigitalRoute's MediationZone product material explicitly describes collecting usage events from networks, systems and devices, then normalizing, validating, deduplicating, enriching and distributing usage records to billing, charging, analytics and operational platforms. It describes telecom use cases involving CDR/xDR, counters, charging, roaming and interconnect, and supports both batch and real-time processing.

This is the strongest public corroboration of the collection and mediation capability. However, the public product pages do not establish the exact interface's transport, event envelope, schema/version, ordering, replay, acknowledgement, backpressure or delivery guarantee. MediationZone supports multiple specialized formats and protocols; that is not evidence of one common vendor-neutral stream contract.

### MATRIXX

MATRIXX's technical datasheet describes its platform as a 5G Converged Charging System and 4G Online Charging System. It includes offline control and post-event ingestion of service usage from any network or type of charge. Its Dynamic Billing summary describes event ingestion from any network or source and real-time processing of network and consumption events.

This supports usage-event ingestion and charging capability. The public material does not specify the Usage Record Collection event-stream interface, a producer/consumer contract, message schema, transport, ordering, replay or delivery semantics.

## Cross-vendor and boundary assessment

The three declared vendors support overlapping capabilities in usage collection, mediation, event ingestion and charging. Their public evidence is not equivalent in depth or scope:

- DigitalRoute provides the clearest public description of collection, normalization, mediation and downstream distribution.
- MATRIXX documents post-event usage ingestion and real-time charging, but not the same collection or delivery interface contract.
- Amdocs documents BSS charging and usage processing, but the strongest source located is dated and its current product-family page does not publish the exact event interface.

The interface is labelled `event-stream` and `streaming`, but neither the interface nor the published ISS service contract identifies a protocol, event schema, delivery guarantee or consumer acceptance contract. The offering “Collect usage records from network elements” does not clarify whether the exposed interface is the southbound collection boundary, the northbound delivery of normalized records to internal consumers, or a composite of both.

The service binding and active exposure relationship are correct. They do not establish that materially different vendor implementations expose the same event-stream boundary. The substitutability assertion is therefore not independently substantiated at the technical interface level.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Define the interface direction and boundary: network-element ingestion, normalized-record delivery to internal consumers, or separate interfaces for each.
2. Specify the transport, framing, event envelope, schema and versioning rules.
3. Define event identity, source identity, subscriber/service correlation, units, timestamps and sequence semantics.
4. Specify ordering, partitioning, deduplication, idempotency, late-arriving/corrected events, replay and reprocessing.
5. Define acknowledgement, retry, delivery guarantees, backpressure, malformed-event handling and dead-letter behavior.
6. Define authentication, authorization, tenant/operator isolation, retention, audit lineage and consumer acceptance.
7. Map each declared vendor product and connector to the exact contract. If the vendor products expose materially different ingestion and delivery surfaces, narrow the interface or split it into distinct boundaries.

## Governance posture

This assessment is limited to the immutable source revisions listed above. It does not change the Integration Interface record, ISS service record, lifecycle state, approval state or exposure relationship. The reviewer recommendation is not an owner decision. The interface and service remain `active/proposed`; owner admission remains controlled by [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

Vendor evidence register: `vendor-source-evidence-usage-record-collection-pilot.csv`.

Interface assessment register: `interface-boundary-assessment-usage-record-collection-pilot.csv`.
