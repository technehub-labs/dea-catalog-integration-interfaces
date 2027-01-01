# CR-024 Tranche 6 batch 47 findings: IoT device-connectivity core boundaries

Review date: 2026-12-31. Scope: IoT Tranche 6 batch 47: device certificate lifecycle, fleet index search, provisioning attestation, device-to-cloud telemetry, device twin synchronization, and direct method invocation.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 10 partial / 1 capability_only / 0 contradictory / 0 unsupported / 7 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- AWI-AWD-002, AIH-AWD-002 and PTC-AWD-002 each retain five T6 memberships across Device Certificate Lifecycle, Edge Gateway, IoT Analytics, MQTT Message Delivery and OTA Firmware Update. The other four records remain for batch 48; no identifier was rewritten and maintainer/owner review remains required.
- The other 15 batch identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- AWS device-to-cloud telemetry evidence is unavailable for claim support because the saved MQTT read is truncated. The complete AWS remote-operations read is used only to document that limitation, not as telemetry proof.
- No scoped PTC capability claim is made. The complete official PTC read returned a blog index, while truncated, loading-only, secondary, redirected or unusable PTC reads are excluded and imply no capability absence.
- Azure X.509 authentication evidence expressly says it is superseded by Azure Device Registry certificate management; this currency limitation is preserved. AWS Jobs evidence is adjacent remote-action capability, not proof of a direct-method request-response contract.

## Record assessments

### Device Certificate Lifecycle

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-device-certificate-lifecycle`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Issues and rotates device certificates.
- Protocol and contract: AWS, Microsoft and PTC rows provide the scoped evidence and limitations recorded below. No common rest-api request-response contract is established. Common certificate resources, registration and revocation payloads, rotation responses, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The three rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common certificate resources, lifecycle payloads, rotation acknowledgements, idempotency and errors remain unverified. AWI-AWD-002, AIH-AWD-002 and PTC-AWD-002 each retain five T6 memberships; batch 48 must review the other four records. No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-002**: `partial`. AWS IoT Core describes X.509 client-certificate registration, unique certificates per device, certificate revocation, and rotation or replacement as certificates expire.
    - Limit: The named AWS IoT Core X.509 guidance supports certificate authentication and lifecycle operations, but not one generic declared system REST request-response boundary or common certificate-resource schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: X.509 client certificates - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/x509-client-certs.html

  - **Microsoft / AIH-AWD-002**: `partial`. Azure IoT Hub describes third-party managed X.509 CA certificate authentication using certificate thumbprints or certificate authorities during TLS connection establishment.
    - Limit: The named Azure IoT Hub article supports X.509 authentication but expressly says it is superseded by Azure Device Registry certificate management. It does not verify the full certificate lifecycle or generic declared system REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Authenticate with X.509 certificates - Azure IoT Hub: https://learn.microsoft.com/en-us/azure/iot-hub/authenticate-authorize-x509

  - **PTC / PTC-AWD-002**: `unavailable`. No scoped PTC device certificate lifecycle claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### Device Fleet Index & Search

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-device-fleet-index-search`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Index and search device fleet.
- Protocol and contract: AWS, Microsoft and PTC rows provide the scoped evidence and limitations recorded below. No common rest-api request-response contract is established. Common index resources, query schemas, aggregation responses, consistency behavior, pagination and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The three rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common index resources, query and aggregation schemas, consistency rules, pagination and errors remain unverified. All three target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / AWI-AWD-005**: `partial`. AWS IoT Core fleet indexing describes indexing, searching and aggregating device data from the registry, Device Shadow, connectivity, software-package catalog and Device Defender sources.
    - Limit: The named AWS fleet-indexing guidance supports indexed search and aggregation, but not one generic declared system REST resource identity, common query schema or cross-vendor contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Fleet indexing - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/iot-indexing.html

  - **Microsoft / AIH-AWD-005**: `partial`. Azure IoT Hub describes a SQL-like query language for device and module twins, jobs and message routing, with eventually consistent device searches and query results.
    - Limit: The named Azure IoT Hub query guidance supports twin, job and routing queries and discloses eventual consistency. It does not establish one generic declared system fleet-index REST contract or common query schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand the Azure IoT Hub Query Language: https://learn.microsoft.com/en-us/azure/iot-hub/query-twins

  - **PTC / PTC-AWD-005**: `unavailable`. No scoped PTC device fleet index and search claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### Device Provisioning & Attestation

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-device-provisioning-attestation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Enroll devices via provisioning attestation; Provision device identities in registry; Register things in device registry.
- Protocol and contract: AWS, Microsoft and PTC rows provide the scoped evidence and limitations recorded below. No common rest-api request-response contract is established. Common enrollment resources, attestation evidence, registration payloads, provisioning responses and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The three rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common enrollment resources, attestation payloads, registration responses, idempotency and errors remain unverified. All three target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / AIH-DVC-007**: `partial`. Azure Device Provisioning Service describes individual and group enrollments, X.509 and symmetric-key attestation, registration IDs and optional certificate policy.
    - Limit: The named Azure DPS glossary supports enrollment and attestation concepts, but not one generic declared system REST request-response provisioning contract or common payload schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Terminology and glossary for Azure DPS - Azure IoT Hub Device Provisioning Service: https://learn.microsoft.com/en-us/azure/iot-dps/concepts-service

  - **AWS / AWI-DVC-007**: `partial`. AWS IoT Core fleet provisioning describes provisioning templates, CreateKeysAndCertificate, CreateCertificateFromCsr and RegisterThing to create certificates and register cloud resources.
    - Limit: The named AWS fleet-provisioning guidance supports template and certificate operations, but not the full generic declared system provisioning and attestation boundary or common payload and error schemas. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Provisioning devices that don't have device certificates using fleet provisioning - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/provision-wo-cert.html

  - **PTC / PTC-DVC-007**: `unavailable`. No scoped PTC device provisioning and attestation claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### Device-to-Cloud Telemetry

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-device-to-cloud-telemetry`.
- Declared boundary: `event-stream` / `internal-machine` / `streaming`; Declared consumer class internal-machine; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Ingest device-to-cloud telemetry streams.
- Protocol and contract: AWS, Microsoft and PTC rows provide the scoped evidence and limitations recorded below. No common event-stream streaming contract is established. Common telemetry topics, event schemas, routing rules, delivery semantics and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The three rows comprise 1 partial, 2 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common telemetry topics, event schemas, routing rules, delivery semantics and errors remain unverified; the truncated AWS MQTT read supports no claim. All three target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / AIH-DVC-002**: `partial`. Azure IoT Hub message routing describes device telemetry and events sent to built-in or custom endpoints, with query-based filtering before routing.
    - Limit: The named Azure IoT Hub routing guidance supports device-to-cloud telemetry and filtering, but profile, endpoint and preview qualifications prevent inference of one generic declared system event-stream contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub Message routing - Azure IoT Hub: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-messages-d2c

  - **AWS / AWI-DVC-002**: `unavailable`. No device-to-cloud telemetry claim is made from the complete AWS remote-operations read; it describes Jobs-based remote actions over OTA using MQTT or HTTP, not a telemetry event-stream contract.
    - Limit: The saved AWS MQTT read is truncated and excluded. This complete adjacent remote-operations read supports only the stated limitation, not telemetry capability or the generic declared system event-stream boundary. No absence is inferred; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is a remote operation? - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html

  - **PTC / PTC-DVC-002**: `unavailable`. No scoped PTC device-to-cloud telemetry claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### Device Twin Synchronization

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-device-twin-synchronization`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Synchronize device twin desired/reported states; Update device shadow reported states; Update digital twin properties.
- Protocol and contract: AWS, Microsoft and PTC rows provide the scoped evidence and limitations recorded below. No common rest-api request-response contract is established. Common twin resources, desired and reported schemas, versioning, conflict handling and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The three rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common twin resources, property schemas, versioning, conflict handling and errors remain unverified. All three target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / AIH-DVC-004**: `partial`. Azure IoT Hub device twins describe JSON state documents with desired and reported properties used to synchronize device configuration and conditions.
    - Limit: The named Azure device-twin guidance supports desired and reported property synchronization and expressly leaves their schema open. It does not establish the declared REST request-response boundary or a common twin schema for the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub device twins - Azure IoT Hub: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-device-twins

  - **AWS / AWI-DVC-004**: `partial`. AWS IoT Device Shadow describes desired and reported state, delta reporting, and get, update and delete actions through reserved MQTT topics and HTTP URLs.
    - Limit: The named AWS Device Shadow guidance supports state synchronization through shadow documents and topics, but not one generic declared system REST request-response twin contract or common schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: AWS IoT Device Shadow service - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/iot-device-shadows.html

  - **PTC / PTC-DVC-004**: `unavailable`. No scoped PTC device twin synchronization claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
    - Limit: The complete official PTC read is a blog index, not scoped product-contract evidence. Truncated, loading-only, secondary, redirected and unusable PTC reads are excluded. No capability absence is inferred for the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: PTC Blog: Embrace Industrial Digital Transformation | PTC..: https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio

### Direct Method Invocation

- Interface: `dea:integration-interface-iot-device-management-platform-device-connectivity-direct-method-invocation`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Device Connectivity sub-system of a IoT Device Management Platform: Invoke direct methods on devices.
- Protocol and contract: AWS, Microsoft and PTC rows provide the scoped evidence and limitations recorded below. No common rest-api request-response contract is established. Common method resources, request and response schemas, timeouts, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The three rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common method resources, payload schemas, timeout and concurrency semantics, idempotency and errors remain unverified. All three target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / AIH-DVC-003**: `partial`. Azure IoT Hub direct methods describe cloud-to-device remote invocation with request-response semantics, service-facing URIs, device topics, timeouts and JSON payloads.
    - Limit: The named Azure direct-method guidance closely supports request-response invocation, but its named IoT Hub URIs, topics, timeouts and payload limits do not establish one generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand Azure IoT Hub direct methods: https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-direct-methods

  - **AWS / AWI-DVC-003**: `capability_only`. AWS IoT Device Management Jobs describes remote actions on registered devices, delivered as OTA updates through MQTT or HTTP.
    - Limit: This named AWS Jobs evidence is adjacent remote-action capability only. It does not verify direct method invocation, immediate request-response semantics or the generic declared system REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is a remote operation? - AWS IoT Core: https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html

  - **PTC / PTC-DVC-003**: `unavailable`. No scoped PTC direct method invocation claim is made from the complete official read; it returned a PTC blog index rather than the requested device-connectivity document.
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

- https://docs.aws.amazon.com/iot/latest/developerguide/x509-client-certs.html
- https://learn.microsoft.com/en-us/azure/iot-hub/authenticate-authorize-x509
- https://www.ptc.com/en/blogs/iiot/5-key-capabilities-of-thingworx-edge-product-portfolio
- https://docs.aws.amazon.com/iot/latest/developerguide/iot-indexing.html
- https://learn.microsoft.com/en-us/azure/iot-hub/query-twins
- https://learn.microsoft.com/en-us/azure/iot-dps/concepts-service
- https://docs.aws.amazon.com/iot/latest/developerguide/provision-wo-cert.html
- https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-messages-d2c
- https://docs.aws.amazon.com/iot/latest/developerguide/jobs-what-is-remote-operation.html
- https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-device-twins
- https://docs.aws.amazon.com/iot/latest/developerguide/iot-device-shadows.html
- https://learn.microsoft.com/en-us/azure/iot-hub/iot-hub-devguide-direct-methods

## Coverage and handoff

Coverage becomes 298 reviewed / 329 unreviewed / 894 vendor-source rows. T6 is 6/56 reviewed. Batch 48 should review the next 6 T6 records (edge gateway, fleet deployment, iot analytics, message routing and rules, mqtt message delivery, ota firmware update) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [5]); no identifier was rewritten and maintainer/owner review remains required. Batch 48 must complete the AWD-002 collision review. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
