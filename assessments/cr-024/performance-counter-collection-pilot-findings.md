# Performance Counter Collection Interface: CR-024 evidence and boundary review

## Review identity and immutable baseline

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-performance-management-performance-counter-collection`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-performance-management-performance-counter-collection`
- Exposure assertion: `rel:if-0585-exposes`
- Integration Interfaces baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Interface record: `entities/v1-alpha/interfaces/telecom-operations-support-system-oss/telecom-operations-support-system-oss-performance-management-performance-counter-collection/interface.yaml`
- Service record: `entities/v1-alpha/services/telecom-operations-support-system-oss/dea-information-system-service-telecom-operations-support-system-oss-performance-management-performance-counter-collection/service.yaml`

The interface `service_binding`, pinned ISS `exposed_via` declaration and active `rel:if-0585-exposes` assertion resolve to the same service/interface pair. The published service contract is: “Collect performance counters and KPIs.” The interface and service are `active` with `governance.approval_status: proposed`. This confirms identity and binding only; it does not establish owner approval or a complete stream contract.

## Declared boundary

The interface declares `event-stream`, `internal-machine` and `streaming`. The Performance Management sub-system of the Telecom Operations Support System (OSS) is the provider; internal OSS machines and integrations are the consumers.

The key assessment distinction is between (1) collecting counter measurements from network elements into an OSS and (2) exposing collected measurements as a stream to internal machine consumers. These may be separate interaction boundaries and may use different protocols, subjects, schemas and delivery guarantees. The current service contract does not disambiguate them.

## Vendor evidence

### Ericsson

Ericsson's technical article on next-generation network dimensioning describes Performance Management counters as normally used to monitor network behaviour. It explains that CSCF PM counters are used to derive traffic-model figures and that the data is produced in an aggregated manner based on a preconfigured granularity period. Ericsson's energy-efficiency research also describes PM counter datasets in time-series form.

Sources:
- [Network dimensioning: Next-gen AI-driven solutions](https://www.ericsson.com/en/blog/2022/3/next-gen-ai-driven-network-dimensioning-solution)
- [Creating energy-efficient networks with AI techniques](https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/ensuring-energy-efficient-networks-with-ai)

This supports the existence and operational use of PM counters, including time-series analysis and configured granularity. It does not document a continuous event-stream integration protocol, subscription lifecycle, event envelope, ordering, replay or consumer notification contract. A time-series dataset is not, by itself, evidence of a streaming interface.

### Nokia

Nokia NSP 25.8 Data Collection and Analysis documentation describes telemetry collection using SNMP and cloud-native telemetry. For cloud-native telemetry, gNMI uses gRPC, with NSP acting as the client and the network element as the server. Telemetry subscriptions select network elements and objects; NSP can register Kafka subscriptions to transfer telemetry and publish telemetry data to Kafka topics for subscriber notification. YANG artefacts and device adaptation bundles define supported telemetry types and mappings; collected data can be output to Postgres, Vertica and Kafka.

Source: [NSP 25.8 Data Collection and Analysis Guide: How does NSP support telemetry management?](https://documentation.nokia.com/nsp/25-8/NSP_Data_Collection_and_Analysis_Guide/management_intro.html)

This is the strongest direct evidence for a streaming telemetry path and internal subscriber notification. It is, however, a Nokia-specific architecture involving gNMI/gRPC, Kafka, YANG definitions and device adaptation artefacts. It does not establish a vendor-neutral counter event schema, common topic model, subscription contract, delivery guarantees, retention/replay semantics or equivalent implementation across the other declared vendors.

### Huawei

Huawei's eSight AppBase Operation Guide describes configurable performance monitoring templates and tasks for managed network elements. Network elements collect performance data and report it periodically to eSight. The eSight PRESTAT module processes the original data, stores results in a performance database and can report results to a superior network management system. The guide also describes querying latest and historical performance data.

Source: [Huawei eSight AppBase Operation Guide, Performance Management](https://enterprise.huawei.com/ucmf/groups/entpublic/documents/enterprise_en_webasset/hw_124875.pdf)

This corroborates configurable counter collection and northbound performance-data handling. The documented mechanism is periodic NE reporting and database-backed query/export, not a defined event-stream interface. The guide is dated September 2011 and is treated as a legacy first-party evidence anchor; it does not establish current eSight product lifecycle or support status.

## Cross-vendor assessment

All three declared vendors corroborate the underlying performance-counter collection capability, but the reviewed sources reveal materially different delivery patterns:

- Ericsson describes PM counters and time-series use at configured granularity, without establishing the declared event-stream boundary.
- Nokia documents gNMI/gRPC telemetry subscriptions and Kafka-based subscriber notification, the strongest direct match to streaming.
- Huawei documents periodic NE reporting into eSight and database-backed performance-data access, not the same streaming contract.

The evidence supports the service capability but does not establish that materially different vendor implementations can fulfil one common event-stream boundary without an explicit adapter and canonical contract. In particular, it does not establish whether the interface represents the NE-to-OSS collection leg, the OSS-to-internal-consumer publication leg, or both.

## Boundary findings and material gaps

1. **Direction and boundary placement:** distinguish network-element-to-OSS collection from OSS-to-internal-consumer publication; identify provider and consumer for each leg.
2. **Transport and protocol:** specify supported profiles, such as gNMI/gRPC, Kafka or another transport, and define whether they are alternatives or separate boundaries.
3. **Subscription lifecycle:** define creation, modification, renewal, cancellation, authorization and ownership of subscriptions.
4. **Counter identity:** define canonical counter identifiers, managed-object scope, dimensions, units, formulas and vendor mapping.
5. **Event model:** define the event envelope, payload encoding, schema registry/reference, schema versioning and compatibility rules.
6. **Time semantics:** define event time versus processing time, timezone, clock quality, sampling interval, aggregation and measurement granularity.
7. **Ordering and partitioning:** define ordering scope, partition keys, sequence numbers and treatment of out-of-order measurements.
8. **Delivery semantics:** define at-most-once/at-least-once/exactly-once expectations, duplicate handling, idempotency and acknowledgement responsibilities.
9. **Flow control:** define buffering, backpressure, rate limits, batching and overload behaviour.
10. **Retention and replay:** define retention windows, offsets/checkpoints, replay permissions and recovery after consumer outage.
11. **Filtering and scope:** define object selection, counter filters, subscription changes and multi-tenant boundaries.
12. **Security:** define authentication, authorization, encryption, key/certificate handling and consumer isolation.
13. **Completeness and reconciliation:** define gap detection, counter resets, missing intervals, late data, failure notification and reconciliation.
14. **Vendor adaptation:** define canonical mappings from Ericsson, Nokia and Huawei native counter models and distinguish source-native telemetry from the canonical consumer stream.

## Recommendation

`remediate_boundary_definition`.

The service capability is corroborated by Ericsson, Nokia and Huawei. Nokia provides a clear example of streaming telemetry and Kafka subscriber notification, but the other reviewed vendor evidence does not establish the same event-stream interaction. The current contract also leaves the collection leg and internal publication leg conflated. Define the boundary direction, transport profile, canonical counter/event model, subscription semantics and delivery/recovery guarantees before treating this interface as implementation-ready. If the two legs have distinct consumers or contracts, model them as separate interaction boundaries rather than hiding them behind one ambiguous stream.

This is a reviewer recommendation only. The interface and service remain `active/proposed`; no source catalogue record, lifecycle, approval or relationship has been modified by this assessment.

## Reproducibility

Machine-readable evidence is recorded in:
- `vendor-source-evidence-performance-counter-collection-pilot.csv`
- `interface-boundary-assessment-performance-counter-collection-pilot.csv`

The review uses the immutable Integration Interfaces, ISS and ISC pins listed above. Source publication dates are stated where available; otherwise the evidence records the retrieval date and known currency limitations. Sources were reviewed on 2026-12-28. Reviewer recommendation is not owner approval; Issue #12 remains the controlling owner-admission workstream.
