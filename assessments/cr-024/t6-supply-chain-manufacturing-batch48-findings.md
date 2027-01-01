# CR-024 Tranche 6 batch 48 findings: T6 supply chain and manufacturing batch 48

Review date: 2026-12-31. Scope: Tranche 6 batch 48: edge gateway, fleet deployment, iot analytics, message routing and rules, mqtt message delivery, ota firmware update.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 9 unique declared identifiers. Ratings are 4 partial / 5 capability_only / 0 contradictory / 0 unsupported / 9 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- AWI-AWD-002, AIH-AWD-002 and PTC-AWD-002 complete their five-record collision review across Device Certificate Lifecycle in batch 47 and Edge Gateway, IoT Analytics, MQTT Message Delivery and OTA Firmware Update in this batch. No identifier was rewritten; maintainer/owner review remains required and owner decisions remain not_decided.
- The saved AWS MQTT read is truncated and supports no claim. Complete alternate reads are used only for the scoped claims and explicit limitations recorded in each row.
- No scoped PTC capability claim is made. The complete official PTC read returned a blog index, and excluded reads imply no capability absence.
- Azure telemetry routing, job queries, direct-method topics and twin workflows are qualified against the declared edge, deployment, analytics, routing, MQTT and file-transfer boundaries; none establishes a common cross-vendor contract.

## Record assessments

### Edge Gateway

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-edge-gateway`.
- Declared boundary: `event-stream` / `internal-machine` / `streaming`; Declared consumer class internal-machine; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Bridges field protocols to cloud telemetry endpoints.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common edge gateway resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. AWI-AWD-002 retains 5 T6 memberships; AIH-AWD-002 retains 5 T6 memberships; PTC-AWD-002 retains 5 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-002**: `unavailable`. No edge-gateway protocol-bridging claim is made from the complete AWS remote-operations read; it describes Jobs-based remote actions rather than field-protocol to cloud telemetry bridging.
    - Limit: The complete AWS read is adjacent remote-action evidence only. It does not support edge protocol bridging or the generic declared system event-stream boundary. No capability absence is inferred; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is a remote operation? - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html

  - **Microsoft / AIH-AWD-002**: `capability_only`. Azure IoT Hub message routing describes device telemetry and events sent to built-in or custom endpoints with query-based filtering.
    - Limit: This supports cloud telemetry routing only, not field-protocol bridging or the generic declared system event-stream edge-gateway contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub Message routing - Azure IoT Hub: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-messages-d2c

  - **PTC / PTC-AWD-002**: `unavailable`. No scoped PTC edge gateway claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### Fleet Deployment

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-fleet-deployment`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Declared consumer class internal-machine; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Deploy jobs across device fleets; Deploy modules to edge devices.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common fleet deployment resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-006**: `partial`. AWS IoT Device Management Jobs describes scalable remote actions on targeted registered devices, delivered as OTA updates through MQTT or HTTP.
    - Limit: The named AWS Jobs evidence supports fleet remote actions but does not verify module deployment, file-transfer batch manifests or the generic declared system batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is a remote operation? - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html

  - **Microsoft / AIH-AWD-006**: `capability_only`. Azure IoT Hub provides a SQL-like query language for jobs and per-device job details.
    - Limit: This is job query evidence only. It does not verify fleet or module deployment, file-transfer batch payloads or the generic declared system deployment contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand the Azure IoT Hub Query Language: https://learn.microsoft.com/en-us/azure/iot-hub/query-twins

  - **PTC / PTC-AWD-006**: `unavailable`. No scoped PTC fleet deployment claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### IoT Analytics

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-iot-analytics`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Analyzes telemetry for fleet health and anomalies.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common iot analytics resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. AWI-AWD-002 retains 5 T6 memberships; AIH-AWD-002 retains 5 T6 memberships; PTC-AWD-002 retains 5 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-002**: `capability_only`. AWS IoT Core fleet indexing describes indexing, searching and aggregating device data, with fleet metrics for aggregate state monitoring.
    - Limit: This supports indexed device aggregation, not telemetry anomaly analysis, analytics file manifests or the generic declared system file-transfer batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Fleet indexing - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/iot-indexing.html

  - **Microsoft / AIH-AWD-002**: `capability_only`. Azure IoT Hub message routing describes device telemetry and events sent to Azure services with query-based filtering before routing.
    - Limit: This supports telemetry routing, not analytics processing, anomaly detection, batch files or the generic declared system analytics contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub Message routing - Azure IoT Hub: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-messages-d2c

  - **PTC / PTC-AWD-002**: `unavailable`. No scoped PTC iot analytics claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### Message Routing & Rules

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-message-routing-rules`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Filter and transform messages with rules engine SQL; Route messages to downstream endpoints.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common message routing and rules resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 2 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-003**: `unavailable`. No message rules-engine claim is made from the complete AWS remote-operations read; it describes Jobs-based remote actions rather than message filtering, transformation or routing rules.
    - Limit: The saved AWS MQTT read is truncated and excluded. The complete Jobs read does not support message rules or the generic declared system REST request-response routing contract. No absence is inferred; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is a remote operation? - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html

  - **Microsoft / AIH-AWD-003**: `partial`. Azure IoT Hub message routing describes rich queries that filter data before routing messages to built-in or custom endpoints.
    - Limit: The named Azure evidence supports filtering and routing but not rules-engine transformation, common REST resources or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub Message routing - Azure IoT Hub: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-messages-d2c

  - **PTC / PTC-AWD-003**: `unavailable`. No scoped PTC message routing and rules claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### MQTT Message Delivery

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-mqtt-message-delivery`.
- Declared boundary: `message-topic` / `internal-machine` / `event-subscribe`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-subscribe provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Deliver messages via MQTT broker.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-subscribe contract is established. Common mqtt message delivery resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-subscribe boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. AWI-AWD-002 retains 5 T6 memberships; AIH-AWD-002 retains 5 T6 memberships; PTC-AWD-002 retains 5 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-002**: `unavailable`. No general AWS MQTT broker-delivery claim is made from the complete remote-operations read; MQTT is mentioned only as a protocol for Jobs-based remote actions.
    - Limit: The saved AWS MQTT read is truncated and excluded. The complete Jobs read does not establish broker topics, subscription semantics or the generic declared system event-subscribe boundary. No absence is inferred; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is a remote operation? - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html

  - **Microsoft / AIH-AWD-002**: `capability_only`. Azure IoT Hub direct methods describes device-specific MQTT topics used to deliver direct method requests to devices.
    - Limit: This is method-specific topic evidence, not general MQTT broker delivery, subscription semantics or the generic declared system event-subscribe contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub direct methods: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-direct-methods

  - **PTC / PTC-AWD-002**: `unavailable`. No scoped PTC mqtt message delivery claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### OTA Firmware Update

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-ota-firmware-update`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Declared consumer class internal-machine; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Delivers over-the-air firmware updates to device fleets.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common ota firmware update resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. AWI-AWD-002 retains 5 T6 memberships; AIH-AWD-002 retains 5 T6 memberships; PTC-AWD-002 retains 5 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-002**: `partial`. AWS IoT Device Management Jobs describes remote operations including software OTA updates, with jobs pushed to targeted devices through MQTT or HTTP.
    - Limit: The named AWS Jobs evidence supports OTA remote actions but not file-transfer batch manifests, firmware payloads or the generic declared system batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is a remote operation? - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html

  - **Microsoft / AIH-AWD-002**: `partial`. Azure IoT Hub device twins describes desired and reported properties used to synchronize and track long-running operations such as firmware updates.
    - Limit: This supports update workflow state, not firmware file transfer, batch manifests, payload schemas or the generic declared system batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub device twins - Azure IoT Hub: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-device-twins

  - **PTC / PTC-AWD-002**: `unavailable`. No scoped PTC ota firmware update claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.aws.amazon.com/iot/latest/developerguide/mqtt.html | truncated | The saved AWS MQTT read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://www.ptc.com/en/products/thingworx/iot-device-management | unavailable_or_unusable | The saved read reports too many redirects and supports no claim or absence inference. |
| https://support.ptc.com/help/thingworx/platform/r9/en/ThingWorx/Help/Composer/Security/Authenticators/EdgeDeviceAuthenticators.html | truncated | The saved PTC read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://community.ptc.com/t5/ThingWorx-Developers/Invoke-command-from-Thingworx-server-to-Edge-Device/td-p/527413 | secondary | The saved PTC Community discussion is not official vendor-contract documentation; it supports no claim and implies no absence. |
| https://developer.thingworx.com/en/resources/guides/low-level-device-connection | loading_only | The saved read returned a generic PTC Community listing rather than the requested device-connection document; it supports no claim and implies no absence. |
| https://support.ptc.com/help/thingworx/edge_sdk_java/en/java_sdk/c_javasdk_properties_modifying.html | loading_only | The saved read returned navigation material rather than a usable scoped document body; it supports no claim and implies no absence. |
| https://support.ptc.com/help/thingworx/edge_microserver/en/c_sdk/c_wsems_property_subscriptions.html | unavailable_or_unusable | The saved read is unavailable or has no readable document body and supports no claim or absence inference. |
| https://support.ptc.com/help/thingworx/platform/r9/en/ThingWorx/Help/Composer/Security/Provisioning/Provisioning.html | truncated | The saved PTC read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://support.ptc.com/help/thingworx/platform/r9/en/ThingWorx/Help/Composer/Security/Provisioning/ProvisioningMethods.html | truncated | The saved PTC read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://support.ptc.com/help/thingworx/platform/r9.6/en/ThingWorx/Help/Composer/Services/QueryImplementingThingsWithData.html | unavailable_or_unusable | The saved read has no usable scoped document body and supports no claim or absence inference. |
| https://support.ptc.com/help/thingworx/platform/r9/en/ThingWorx/Help/Composer/Things/ThingServices/RemoteThingServices.html | truncated | The saved PTC read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://support.ptc.com/help/thingworx/platform/r9/en/ThingWorx/Help/REST_API/ThingWorxRESTAPI.html | truncated | The saved PTC read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://community.ptc.com/t5/ThingWorx-Developers/ThingWorx-REST-API-Cheat-Sheet/td-p/532533 | secondary | The saved PTC Community cheat sheet is not official vendor-contract documentation; it supports no claim and implies no absence. |
| https://www.ptc.com/en/support/article/CS329281 | unavailable_or_unusable | The saved read reports too many redirects and supports no claim or absence inference. |
| https://support.ptc.com/help/thingworx_hc/javadoc_8/com/thingworx/resources/queries/Searcher.html | truncated | The saved PTC read is explicitly truncated and cannot support a complete claim or imply absence. |
| http://support.ptc.com/help/thingworx/edge_sdk_c/en/c_sdk/c_csdk_secure_connections_setup.html | unavailable_or_unusable | The saved read is blocked or has no readable document body and supports no claim or absence inference. |
| https://support.ptc.com/help/thingworx/edge_sdk_java/en/java_sdk/c_thingworx_synchronization_framework.html | unavailable_or_unusable | The saved read is unavailable or has no readable document body and supports no claim or absence inference. |
| https://support.ptc.com/help/thingworx/platform/r9/en/ThingWorx/Help/Composer/Things/thing_groups_services.html | truncated | The saved PTC read is explicitly truncated and cannot support a complete claim or imply absence. |

## Source appendix

- https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html
- https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-messages-d2c
- https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio
- https://learn.microsoft.com/en-us/azure/iot-hub/query-twins
- https://docs.aws.amazon.com/iot/latest/developerguide/iot-indexing.html
- https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-direct-methods
- https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-device-twins

## Coverage and handoff

Coverage becomes 304 reviewed / 323 unreviewed / 912 vendor-source rows. T6 is 12/56 reviewed. Batch 49 should review the next 6 T6 records (bom handover, compliance label printing, dispatch scheduling, downtime tracking, genealogy and traceability, nonconformance and capa) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [5]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
