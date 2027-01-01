# CR-024 Tranche 6 batch 51 findings: T6 supply chain and manufacturing batch 51

Review date: 2026-12-31. Scope: Tranche 6 batch 51: bill of lading automation, carrier data normalization, customs status, eta sharing, exception alerting, shipment delay prediction.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 16 partial / 2 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- P4-VIS-004, FKT-VIS-004 and SPO-VIS-004 each retain four T6 memberships across Bill of Lading Automation, ETA Sharing, Exception Alerting and Supply Chain Control Tower. Batch 51 reviews the first three; collision review remains open for Supply Chain Control Tower in batch 52. No identifier was rewritten and maintainer/owner review remains required.
- First-party evidence is product- and page-specific. The project44 connectNG normalization source is dated 2017-01-31, the eBOL evidence is product-specific REST API v4 material rather than the declared batch file boundary, and FourKites and Shippeo product pages do not establish generic declared-system or cross-vendor contracts.
- The review date remains 2026-12-31; new saved first-party reads were retrieved in full on 2027-01-01. Truncated, unavailable, loading-only and not-selected reads support no claim and imply no capability absence.

## Record assessments

### Bill of Lading Automation

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-bill-of-lading-automation`.
- Declared boundary: `file-transfer` / `external-partner` / `batch`; Declared consumer class external-partner; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Automate bill of lading documentation.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common bill of lading automation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-partner file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. P4-VIS-004 retains 4 T6 memberships; FKT-VIS-004 retains 4 T6 memberships; SPO-VIS-004 retains 4 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-004**: `partial`. project44 API v4 describes creating, updating and deleting an electronic BOL request to send to a carrier, with JSON request and response bodies.
    - Limit: The named project44 eBOL evidence is a REST API aligned with the Digital LTL Council specification, not the declared external-partner batch file-transfer boundary. It does not verify batch-file naming, delivery responses or the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: LTL: Electronic BOL: https://developers.project44.com/api-reference/api-docs/ltl:-electronic-bol

  - **FourKites / FKT-VIS-004**: `partial`. FourKites describes autonomous shipping-document collection across email, carrier portals, API, EDI and fax, with AI classification and linkage to the Shipment Twin; BOLs are included in the document scope.
    - Limit: The named FourKites evidence supports document lifecycle automation, not bill-of-lading creation or the generic declared system external-partner batch file-transfer resources, payloads and delivery responses. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Centralized Shipping Document Management | FourKites: https://www.fourkites.ai/outcomes/centralized-shipping-document-management

  - **Shippeo / SPO-VIS-004**: `capability_only`. Shippeo describes digitising transport documents, capturing proof of handover and delivery, linking records to shipments, and supporting APIs, EDI and file-based exchanges.
    - Limit: The named Shippeo evidence combines separate platform capabilities and does not verify bill-of-lading automation or the generic declared system external-partner batch file-transfer contract, schemas and responses. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shippeo | Real-time Supply Chain Visibility & AI-Powered Orchestration: https://www.shippeo.com/en/platform/predictive-visibility

### Carrier Data Normalization

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-carrier-data-normalization`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Normalize multi-carrier API data to milestones.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common carrier data normalization resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-002**: `partial`. project44 connectNG describes collecting, normalizing and enriching data from varied carrier providers and supply-chain partners in a standard way.
    - Limit: The named project44 normalization evidence is a dated 2017 platform announcement, not current-release proof of multi-carrier milestone normalization through the declared internal-application batch file-transfer boundary. No batch schema or generic declared system contract is verified; suite-wide and cross-vendor proof is not inferred.
    - Source: project44 Launches the Next Generation of its Supply Chain Visibility and Connectivity Platform: https://www.project44.com/press-releases/project44-launches-next-generation-supply-chain-visibility-connectivity-platform/

  - **FourKites / FKT-VIS-002**: `partial`. FourKites Shipment Twin describes a unified multi-modal shipment object, one API and one set of events, with carrier inputs including ELD, API, mobile and EDI 214.
    - Limit: The named FourKites evidence supports unified carrier-data modeling, not normalization to milestones through the declared internal-application batch file-transfer boundary. It does not verify batch payloads, responses or the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shipment Twin | Fourkites: https://www.fourkites.ai/platform/digital-twins/shipment-twin

  - **Shippeo / SPO-VIS-002**: `partial`. Shippeo describes standardized milestones, data validation, standardisation, enrichment, continuous quality monitoring, and integration through APIs, EDI and file-based exchanges.
    - Limit: The named Shippeo evidence supports data standardization and file-based integration capability, but not multi-carrier normalization to milestones through the declared internal-application batch file-transfer contract. Batch schemas, responses and the generic declared system boundary remain unverified; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shippeo | Real-time Supply Chain Visibility & AI-Powered Orchestration: https://www.shippeo.com/en/platform/predictive-visibility

### Customs Status

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-customs-status`.
- Declared boundary: `message-topic` / `internal-application` / `event-push`; Declared consumer class internal-application; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Surface customs clearance status updates.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common customs status resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-005**: `partial`. project44 Customs Broker Visibility describes real-time customs-clearance events and documentation status for ocean shipments, collected through APIs, EDI and other exchange methods.
    - Limit: The named project44 evidence supports customs-status retrieval and events, including CUSTOMS_CLEARANCE, but not the generic declared system internal-application message-topic event-push boundary, topic schema or delivery semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Customs Broker Visibility - project44 Developer Portal: https://developers.project44.com/guides/shippers/visibility/ocean/customs-broker-visibility

  - **FourKites / FKT-VIS-005**: `partial`. FourKites Shipment Twin includes customs-clearance milestones from freight forwarders and describes status, ETAs and exceptions flowing to TMS, ERP and WMS through REST API, webhooks and EDI.
    - Limit: The named FourKites evidence supports customs milestones and several integration channels, but not the generic declared system internal-application message-topic event-push contract, topic payloads or delivery semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shipment Twin | Fourkites: https://www.fourkites.ai/platform/digital-twins/shipment-twin

  - **Shippeo / SPO-VIS-005**: `partial`. Shippeo Ports and Terminals describes detailed container terminal statuses, including available, released and customs-cleared updates, plus dwell-time visibility.
    - Limit: The named Shippeo evidence supports customs-cleared status visibility, but not the generic declared system internal-application message-topic event-push boundary, topic schema or push-delivery semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Port & Terminal Supply Chain Visibility | Shippeo: https://www.shippeo.com/platform/multimodal-network/ports-terminals

### ETA Sharing

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-eta-sharing`.
- Declared boundary: `rest-api` / `external-partner` / `request-response`; Declared consumer class external-partner; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Shares shipment ETAs with partners and customers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common eta sharing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-partner rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. P4-VIS-004 retains 4 T6 memberships; FKT-VIS-004 retains 4 T6 memberships; SPO-VIS-004 retains 4 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-004**: `partial`. The complete project44 API read describes Truckload Tracking endpoints for customers with predictive ETAs and initialize, track, update, cancel and delete operations, including track through GET.
    - Limit: The named project44 evidence supports shipment ETA retrieval through a product-specific REST API, but not the declared external-partner ETA-sharing resource, response schema or generic declared system request-response contract. The read title is LTL Electronic BOL and the tracking section is not a standalone ETA-sharing specification; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: LTL: Electronic BOL: https://developers.project44.com/api-reference/api-docs/ltl:-electronic-bol

  - **FourKites / FKT-VIS-004**: `partial`. FourKites Shipment Twin describes continuously refined arrival estimates and status, ETAs and exceptions flowing back to TMS, ERP and WMS via REST API, webhooks and EDI.
    - Limit: The named FourKites evidence supports ETA sharing capability through several channels, but not one declared external-partner REST request-response resource, payload schema or generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shipment Twin | Fourkites: https://www.fourkites.ai/platform/digital-twins/shipment-twin

  - **Shippeo / SPO-VIS-004**: `partial`. Shippeo describes real-time ETAs calculated from GPS, telematics and more than 200 data parameters, with customer information use and stated road and ocean ETA accuracy commitments.
    - Limit: The named Shippeo evidence supports predictive ETA capability and customer communication, but not the declared external-partner REST request-response resource, response schema or generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: AI-Powered ETA Predictions & Supply Chain Data Quality | Shippeo: https://www.shippeo.com/platform/data-intelligence/predictive-ai-models

### Exception Alerting

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-exception-alerting`.
- Declared boundary: `message-topic` / `internal-application` / `event-push`; Declared consumer class internal-application; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Alerts on shipment exceptions and dwell events.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common exception alerting resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. P4-VIS-004 retains 4 T6 memberships; FKT-VIS-004 retains 4 T6 memberships; SPO-VIS-004 retains 4 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-004**: `partial`. The project44 Parcel appendix defines DELAYED, ETA and EXCEPTION event types, with EXCEPTION described as a problem with the shipment.
    - Limit: The named project44 evidence supports exception event data for Parcel, but not the generic declared system internal-application message-topic event-push boundary, topic payloads or push-delivery semantics. Product-scope differences remain, and suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Parcel - project44 Developer Portal: https://developers.project44.com/guides/carriers/visibility/parcel/appendix

  - **FourKites / FKT-VIS-004**: `partial`. FourKites describes capturing carrier exception statuses, exceptions and milestones, late reason codes, and notifications and alerts for loads at risk of arriving late.
    - Limit: The named FourKites LTL FAQ supports exception capture and alerting capability, but not the generic declared system internal-application message-topic event-push contract, topic schema or delivery semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: FAQs about FourKites’ LTL Shipment Tracking | FourKites: https://www.fourkites.ai/blogs/faqs-about-fourkites-ltl-shipment-tracking

  - **Shippeo / SPO-VIS-004**: `partial`. Shippeo describes automatically generated missed-milestone exceptions, notifications, in-app disruption alerts and identification of impacted shipments.
    - Limit: The named Shippeo Autumn 2024 release supports exception alerting capability, but in-app alerts do not verify the generic declared system internal-application message-topic event-push boundary, topic payloads or delivery semantics. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Shippeo unveils powerful new features extending shipment visibility - Press releases | Shippeo: https://www.shippeo.com/resources/explore/press-releases/shippeo-unveils-powerful-new-features-extending-shipment-visibility-depth-and-coverage-while-helping-users-navigate-global-supply-chain-risks

### Shipment Delay Prediction

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-shipment-delay-prediction`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Predict shipment arrival delays.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common shipment delay prediction resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-003**: `capability_only`. The complete project44 API read describes Truckload Tracking with predictive ETAs and GET-based shipment tracking operations.
    - Limit: The named project44 evidence supports predictive ETA capability only; it does not verify shipment-delay prediction as a distinct declared internal-analyst REST request-response resource, response schema or generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: LTL: Electronic BOL: https://developers.project44.com/api-reference/api-docs/ltl:-electronic-bol

  - **FourKites / FKT-VIS-003**: `partial`. FourKites describes a proprietary lane-level transit-time prediction model trained on network data, producing predicted transit time with a confidence score and evaluating prediction of shipments likely to be late.
    - Limit: The named FourKites engineering evidence describes a model whose initial deployment is in shadow mode, not a generally available declared internal-analyst REST request-response API. It does not verify request or response schemas or the generic declared system contract; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: How We Predict Transit Times: Proprietary ML on 10+ Years of Network Data | FourKites: https://www.fourkites.ai/engineering-blog/transit-prediction-model

  - **Shippeo / SPO-VIS-003**: `partial`. Shippeo describes machine-learning ETA predictions and states a 90% accuracy commitment for road delay predictions up to 12 hours before delivery, alongside ocean ETA predictions.
    - Limit: The named Shippeo evidence supports delay and arrival prediction capability, but not the declared internal-analyst REST request-response resource, payload schema or generic declared system contract. Accuracy commitments are deployment-specific, and suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: AI-Powered ETA Predictions & Supply Chain Data Quality | Shippeo: https://www.shippeo.com/platform/data-intelligence/predictive-ai-models

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://developers.project44.com/api-reference/api-docs/shipment:-tracking | truncated | The saved Shipment Tracking read contains a Content truncated marker and supports no claim or absence inference. |
| https://developers.project44.com/api-reference/api-docs/shipment:-tracking/getshipmenttrackinghistory | truncated | The saved tracking-history read contains a Content truncated marker and supports no claim or absence inference. |
| https://docs.fourkites.com/fourkites-api-reference | unavailable_or_unusable | The FourKites API reference URL returned 404 Not Found during retrieval; no document body was available and no claim or absence is inferred. |
| https://docs.fourkites.com/fourkites-api-reference/webhooks | unavailable_or_unusable | The FourKites webhooks URL returned 404 Not Found during retrieval; no document body was available and no claim or absence is inferred. |
| https://developer.fourkites.com/ | loading_only | The FourKites developer portal returned only a JavaScript sign-in shell, not API document-body evidence; it supports no claim or absence inference. |
| https://developers.shippeo.com/catalog/all | loading_only | The Shippeo developer catalog returned only a Loading page and portal API error text; it supports no claim or absence inference. |
| https://developers.project44.com/api-reference/api-docs/multi-modal:-document | not_selected | The complete Multi-Modal Document read was captured during discovery but the scoped eBOL evidence was selected instead; this unused read supports no additional claim or absence inference. |
| https://developers.project44.com/guides/carriers/initiate/documents/submit-document | not_selected | The complete document-submission guide was captured during discovery but was not needed for the selected scoped claims; it supports no additional claim or absence inference. |
| https://www.shippeo.com/platform/multimodal-network/ocean-sea-barge-roro | not_selected | The complete Shippeo Ocean page was captured during discovery but narrower selected pages carry the batch claims; this unused read supports no additional claim or absence inference. |
| https://www.shippeo.com/resources/explore/press-releases/shippeo-spring-platform-release-2024 | not_selected | The complete Spring 2024 release was captured during discovery but was not needed for the selected scoped claims; it supports no additional claim or absence inference. |
| https://www.shippeo.com/platform/multimodal-visibility | not_selected | The complete multimodal visibility page was captured during discovery but the selected platform and predictive-AI pages carry the batch claims; this unused read supports no additional claim or absence inference. |

## Source appendix

- https://developers.project44.com/api-reference/api-docs/ltl:-electronic-bol
- https://www.fourkites.ai/outcomes/centralized-shipping-document-management
- https://www.shippeo.com/en/platform/predictive-visibility
- https://www.project44.com/press-releases/project44-launches-next-generation-supply-chain-visibility-connectivity-platform/
- https://www.fourkites.ai/platform/digital-twins/shipment-twin
- https://developers.project44.com/guides/shippers/visibility/ocean/customs-broker-visibility
- https://www.shippeo.com/platform/multimodal-network/ports-terminals
- https://www.shippeo.com/platform/data-intelligence/predictive-ai-models
- https://developers.project44.com/guides/carriers/visibility/parcel/appendix
- https://www.fourkites.ai/blogs/faqs-about-fourkites-ltl-shipment-tracking
- https://www.shippeo.com/resources/explore/press-releases/shippeo-unveils-powerful-new-features-extending-shipment-visibility-depth-and-coverage-while-helping-users-navigate-global-supply-chain-risks
- https://www.fourkites.ai/engineering-blog/transit-prediction-model

## Coverage and handoff

Coverage becomes 322 reviewed / 305 unreviewed / 966 vendor-source rows. T6 is 30/56 reviewed. Batch 52 should review the next 6 T6 records (supply chain control tower, track-and-trace event ingestion, carrier master and rate, carrier performance, dangerous goods compliance, delivery appointment) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [4]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
