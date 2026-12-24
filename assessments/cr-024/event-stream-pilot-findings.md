# CR-024 event-stream evidence review pilot

## Scope

This tranche extends the independent evidence review to two service-bound records in the Event Streaming Platform system class:

1. `dea:integration-interface-event-streaming-platform-event-streaming-platform-audit-event-stream`
2. `dea:integration-interface-event-streaming-platform-event-streaming-platform-stream-processing`

Both are declared as `interface_kind: event-stream` and `interaction_pattern: streaming`. Both are `active/proposed` in the interface baseline. Their pinned ISS services are also `active/proposed` and carry a published offering statement. Neither interface is admitted for new normative consumer references.

This is a two-record representative pilot, not a population-wide review. The work product is a reviewer assessment only.

## Immutable baseline and binding verification

- Integration Interface catalogue: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Application Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

| Interface | Pinned ISS service | Exposure relationship |
|---|---|---|
| Audit Event Stream Interface | `dea:information-system-service-event-streaming-platform-event-streaming-platform-audit-event-stream` | `rel:if-0339-exposes` |
| Stream Processing Interface | `dea:information-system-service-event-streaming-platform-event-streaming-platform-stream-processing` | `rel:if-0347-exposes` |

Both service bindings resolve to the exact service records in the pinned ISS snapshot. Both exposure assertions are active in the pinned Integration Interface relationship registry and target the corresponding interface IDs. The services declare the matching interface IDs in `exposed_via`.

The source contracts are short offering statements, not technical interface specifications:
- Audit Event Stream Service: "Feeds audit and compliance consumers from dedicated streams."
- Stream Processing Service: "Transforms and joins event streams in flight."

The services establish the intended business capability and binding, but do not specify the technical boundary.

## Findings

### 1. Audit Event Stream Interface

The declared interface is an event stream for internal analyst consumers. The service says that it feeds audit and compliance consumers from dedicated streams. The vendor evidence does not establish one common event-stream contract.

**Apache Kafka.** The Apache Kafka 4.4 security model documents authorizer decisions emitted to the `kafka.authorizer.logger` logger. INFO records denied requests; DEBUG also records allowed requests. The request logger provides more detail but is not enabled by default. The documentation states that Kafka has no built-in tamper-evident audit trail and recommends shipping logs to durable append-only storage off-broker. This is broker logging, not a dedicated Kafka audit-event topic with a defined consumer contract.

**Confluent Platform.** Confluent documents a concrete topic-based audit-log capability using Confluent Server Authorizer. Events have a structured envelope and fields describing the event, actor, resource, authorization outcome and routing. The default destination is `confluent-audit-log-events`; default categories are Management and Authorize, while other categories such as produce and consume require explicit configuration. Routing, destination cluster, retention and excluded principals are configurable. This is the closest direct evidence for the catalogue's dedicated-stream wording, but it is a Confluent-specific event model and configuration surface.

**Amazon MSK.** AWS documents broker and authorizer log delivery to CloudWatch Logs, S3 or Amazon Data Firehose, with MSK API calls separately available through CloudTrail. The destination resources must be configured. This is a log-export and control-plane audit arrangement, not evidence of the same topic-based event schema and subscription contract documented by Confluent.

The three publishers are distinct, but their evidence covers different outputs and scopes: broker logger records, structured authorization audit events in Kafka topics, and managed log delivery/control-plane API records. Vendor count does not establish substitutability.

**Recommendation:** `remediate_boundary_definition`.

The owner should decide whether the intended boundary is:
- a normalized audit-event stream for analyst consumers;
- broker authorization/request log forwarding;
- control-plane API audit;
- application/business audit events; or
- a deliberately composed audit collection service with separately specified source adapters and a canonical normalized output.

If a normalized audit-event stream is intended, define event taxonomy and scope, canonical event envelope/schema and versioning, source and consumer roles, protocol, routing, partitioning, ordering and delivery guarantees, retention and replay, integrity/tamper-evidence controls, access control, redaction and failure handling. Preserve source-native distinctions and define any normalization contract explicitly.

### 2. Stream Processing Interface

The declared service contract says that the service transforms and joins event streams in flight. The interface is classified as an event stream with streaming interaction and internal-machine consumers. The evidence does not establish one common processing boundary.

**Apache Kafka.** Kafka Streams is a processing framework that provides stateful operations, joins, aggregations, event-time windows, fault-tolerant local state and exactly-once processing semantics over Kafka topics. It is an application framework/library, not a generic broker-side stream endpoint. Its security boundary is the application that runs it.

**Confluent Platform.** Confluent documents multiple processing runtimes and surfaces, including Kafka Streams, ksqlDB and Apache Flink-based processing. ksqlDB provides a SQL/REST-oriented query and processing layer built on Kafka Streams; Flink applications are deployed and managed through a separate runtime/control surface. These are related capabilities but not one single interface contract.

**Amazon MSK.** The reviewed AWS source shows an Amazon MSK topic being consumed as a KafkaSource by a separate Managed Service for Apache Flink application. The declared reference is Amazon MSK, which is the broker/source in that architecture. The processing engine is the separate AWS Managed Service for Apache Flink product, which is not the product named in the interface's external reference. Therefore the cited Amazon MSK reference does not substantiate MSK itself as the stream-processing service.

The three publishers are distinct, but the third reference is misaligned to the claimed processing capability. The other two references also represent different execution models and API surfaces.

**Recommendation:** `remediate_boundary_definition`.

The owner should decide whether this record denotes:
- a stream-processing runtime service;
- a job/query submission and management API;
- an event ingress/egress data-plane boundary; or
- a composed platform capability whose control and data planes must be represented separately.

Then define the processing runtime and API/DSL, producer and consumer roles, source/sink contracts, schemas, topology, joins/windows, event-time and late-event rules, partition/key semantics, processing guarantees, state and checkpoint/recovery behavior, backpressure, errors and scaling. Correct or replace the Amazon MSK reference if the intended AWS implementation is Managed Service for Apache Flink. Split service/control/data-plane boundaries where necessary.

## Cross-record conclusion

The pilot reveals a recurring modelling risk: `interface_kind: event-stream` and `interaction_pattern: streaming` describe an interaction mode, but do not define the semantics of the boundary.

For audit events, the missing distinction is between audit-event records and diagnostic/control-plane log delivery. For stream processing, the missing distinction is between an event data stream and the processing runtime or control API that transforms it.

A vendor-neutral abstraction needs a canonical contract against which different implementations can be compared. It cannot be inferred from a common product category, a shared Kafka substrate, or three external-reference rows.

## Outcome and governance

- Both interfaces remain `active/proposed`.
- Both pinned ISS services remain `active/proposed`.
- Both recommendations are `remediate_boundary_definition`.
- No source record, lifecycle value, approval value or relationship was changed.
- The owner decision remains outstanding and is controlled by issue #12.
- All unreviewed records remain non-admitted.

The assessment does not recommend blanket promotion or a lifecycle change. It identifies the contract work required before an owner can make an informed record-level decision.

## Source register

### Audit Event Stream
- Apache Kafka, *Security Model*, Audit Logging: https://kafka.apache.org/44/security/security-model/ (last modified 2026-10-22).
- Confluent, *Audit Log Concepts in Confluent Platform 8.1*: https://docs.confluent.io/platform/8.1/security/compliance/audit-logs/audit-logs-concepts.html (last updated 2026-10-22).
- AWS, *Amazon MSK logging*: https://docs.aws.amazon.com/msk/latest/developerguide/msk-logging.html (publication/update date not disclosed; retrieved 2026-12-24).

### Stream Processing
- Apache Kafka, *Kafka Streams Core Concepts*: https://kafka.apache.org/documentation/streams/core-concepts/ (publication/update date not disclosed; retrieved 2026-12-24).
- Confluent, *Confluent Platform for Apache Flink*: https://docs.confluent.io/cp-flink/current/ (last updated 2026-11-04).
- Confluent, *ksqlDB for Confluent Platform*: https://docs.confluent.io/platform/current/ksqldb/overview.html (publication/update date not disclosed; retrieved 2026-12-24).
- AWS, *Add streaming data sources to Managed Service for Apache Flink*: https://docs.aws.amazon.com/managed-flink/latest/java/how-sources.html (publication/update date not disclosed; retrieved 2026-12-24).

Source pages were reviewed on 2026-12-24. Where a page did not disclose a publication or update date, the register records that limitation rather than treating retrieval date as publication date.
