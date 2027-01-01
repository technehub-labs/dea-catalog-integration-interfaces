# CR-024 Tranche 6 batch 54 findings: T6 supply chain and manufacturing batch 54

Review date: 2026-12-31. Scope: Tranche 6 batch 54: cross-dock, cycle counting, dock scheduling, inbound receiving, labor standards, outbound manifest.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 10 partial / 1 capability_only / 0 contradictory / 0 unsupported / 7 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- MA-WHO-002, BYJ-WHO-002 and S4-WHO-002 each retain five T6 memberships across Dock Scheduling, Labor Standards, Putaway, Wave Planning and Yard Management. Batch 54 reviews the first two; collision review remains open for Putaway, Wave Planning and Yard Management in later batches. No identifier was rewritten and maintainer/owner review remains required.
- First-party evidence is product, release and page specific. SAP evidence uses complete legacy EWM 9.0 pages; Manhattan evidence uses a 2023 yard capability brief, a 2023 role-based training brief and current developer documentation. No generic declared-system or cross-vendor contract is inferred.
- No complete first-party Blue Yonder WMS read was saved for this batch. All six Blue Yonder rows are unavailable evidence assessments, not findings of capability absence. The reused complete Transportation Procurement read documents source scope only and supports no WMS claim; truncated, redirect-only, loading-only, duplicate and unusable captures support no claim.
- Manhattan cycle counting is capability_only because the complete training brief proves adjacent inventory-control discrepancy handling, not a cycle-counting and adjustment batch contract. Manhattan labor standards is unavailable because the complete yard brief proves only adjacent labor visibility. Neither row implies capability absence.
- 3 repeated capture(s) of the same URL were deduplicated and support no separate claim. The review date remains 2026-12-31; new saved first-party reads were retrieved in full on 2027-01-01, while the reused complete Blue Yonder read retains its original retrieval date.

## Record assessments

### Cross-Dock

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-cross-dock`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Process cross-dock flow-through.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common cross-dock resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-010**: `partial`. The Manhattan Active Yard Management capability brief describes automatic trailer prioritization for cross-dock and flow-through operations, use of real-time outbound demand to reduce temporary stock staging, and pre-receipt allocation based on imminent trailer receipts.
    - Limit: The named Manhattan yard-management brief supports yard-orchestrated cross-dock capability, but not a warehouse cross-dock REST resource, request or response schema or the generic declared system internal-application request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Manhattan Active Yard Management Capability Brief: https://www.manh.com/siteassets/content-with-media-row/yard-management_capability-brief-v7.pdf

  - **Blue Yonder / BYJ-WHO-010**: `unavailable`. No cross-dock flow-through claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-010**: `partial`. SAP EWM Cross-Docking describes moving products or handling units from goods receipt to goods issue without putaway, receiving inbound and outbound deliveries, and updating both delivery documents through cross-docking warehouse tasks.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific cross-docking, but not a REST resource, payloads or the generic declared system internal-application request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Cross-Docking (CD) - SAP Documentation: https://help.sap.com/saphelp_ewm900/helpdata/en/47/da5e09338a3c84e10000000a42189c/content.htm?no_cache=true

### Cycle Counting

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-cycle-counting`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Execute cycle counting and adjust inventory.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common cycle counting resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-007**: `capability_only`. The Manhattan Active Warehouse Management role-based training brief lists Inventory Control, mismatches between system and physical inventory, and common RF warnings and errors.
    - Limit: The named Manhattan training brief supports adjacent inventory-control capability only; it does not verify a cycle-counting procedure, inventory adjustment, batch files or the generic declared system internal-application file-transfer batch contract. This is not a capability-absence finding; current-release and cross-vendor proof is not inferred.
    - Source: Manhattan Active Warehouse Management Role-Based Training for Warehouse Leaders and Supervisors: https://www.manh.com/siteassets/3-column-card-container-block/warehouse-manager-training.pdf

  - **Blue Yonder / BYJ-WHO-007**: `unavailable`. No cycle-counting or inventory-adjustment claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-007**: `partial`. SAP EWM Cycle Counting describes product-specific cycle counting, physical inventory at regular intervals during a fiscal year, product classes that determine counting cycles, and progress monitoring in the Warehouse Management Monitor.
    - Limit: The named legacy SAP EWM 9.0 evidence supports cycle counting, but not inventory adjustment, batch input or output files or the generic declared system internal-application file-transfer batch contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Cycle Counting - SAP Documentation: https://help.sap.com/saphelp_ewm900/helpdata/en/4c/b4e7e04c1f1921e10000000a15822b/content.htm?no_cache=true

### Dock Scheduling

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-dock-scheduling`.
- Declared boundary: `rest-api` / `external-partner` / `request-response`; Declared consumer class external-partner; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Schedules dock doors for inbound and outbound appointments.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common dock scheduling resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-partner rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-002**: `partial`. The Manhattan Active Yard Management capability brief describes synchronized door and trailer assignments, Facility Pass access during designated appointment times, and check-in that auto-populates transportation details into the appointment.
    - Limit: The named Manhattan yard-management brief supports dock and appointment coordination, but not an external-partner dock-scheduling REST resource, request or response schema or the generic declared system request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Manhattan Active Yard Management Capability Brief: https://www.manh.com/siteassets/content-with-media-row/yard-management_capability-brief-v7.pdf

  - **Blue Yonder / BYJ-WHO-002**: `unavailable`. No dock-scheduling claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-002**: `partial`. SAP Dock Appointment Scheduling describes loading and unloading appointments, workload overview by loading point, direct carrier appointment planning and updates, and appointment status exchange with SAP EWM through queued remote function calls.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific carrier collaboration, but not an external-partner REST dock-scheduling resource, payloads or the generic declared system request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: SAP Dock Appointment Scheduling - SAP Documentation: https://help.sap.com/saphelp_ewm900/helpdata/en/b0/1229f30240482f9a1acd4ac553bb8a/content.htm?no_cache=true

### Inbound Receiving

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-inbound-receiving`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Receive inbound against advance shipping notice.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common inbound receiving resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-001**: `partial`. The Manhattan Active Warehouse Management role-based training brief covers ASN and receiving variances, appointment issues, disposition issues, and putaway issues involving incompatible locations or zones.
    - Limit: The named Manhattan training brief supports inbound exception-handling capability, but not receiving against an ASN through a REST resource, request or response schema or the generic declared system internal-application request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Manhattan Active Warehouse Management Role-Based Training for Warehouse Leaders and Supervisors: https://www.manh.com/siteassets/3-column-card-container-block/warehouse-manager-training.pdf

  - **Blue Yonder / BYJ-WHO-001**: `unavailable`. No inbound-receiving claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-001**: `partial`. SAP EWM Processing of Inbound Deliveries describes ASN validation in SAP ERP, inbound delivery notification to EWM, and partial or complete goods-receipt posting with confirmation back to SAP ERP.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific ASN and goods-receipt integration, but not a generic internal-application REST receiving resource, payloads or the generic declared system request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Processing of Inbound Deliveries (SAP Library - Delivery Processing): https://help.sap.com/saphelp_ewm900/helpdata/en/97/0f0241bd87ef6fe10000000a1550b0/content.htm?no_cache=true

### Labor Standards

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-labor-standards`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Calculates labor standards and performance.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common labor standards resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 2 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-002**: `unavailable`. The complete Manhattan yard-management brief mentions labor only as a drill-down insight alongside loads and shipments; no engineered labor-standards calculation or labor-performance batch claim is made.
    - Limit: The named Manhattan read does not establish labor-standards calculation, performance evaluation files or the generic declared system internal-analyst file-transfer batch boundary. This is an evidence limitation, not capability absence; current-release and cross-vendor proof is not inferred.
    - Source: Manhattan Active Yard Management Capability Brief: https://www.manh.com/siteassets/content-with-media-row/yard-management_capability-brief-v7.pdf

  - **Blue Yonder / BYJ-WHO-002**: `unavailable`. No labor-standards or labor-performance claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-002**: `partial`. SAP EWM Engineered Labor Standards describes defining activity times, calculating engineered labor standards in planned and executed workload, and evaluating employees by comparing adjusted planned time with actual execution duration.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific labor standards and evaluation, but not the generic declared system internal-analyst file-transfer batch contract, file schemas or delivery semantics. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Engineered Labor Standards (SAP Library - Labor Management (LM)): https://help.sap.com/saphelp_ewm900/helpdata/en/46/25fa8122bb4250e10000000a1553f6/content.htm?no_cache=true

### Outbound Manifest

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-outbound-manifest`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Manifest and label outbound shipments.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common outbound manifest resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-006**: `partial`. Manhattan Warehouse Management developer documentation describes external parcel integration, shipping-label generation and storage, real-time or delayed manifest assignment, manifest documentation, and End of Day carrier-manifest closure.
    - Limit: The named Manhattan developer evidence supports product-specific parcel label and manifest capability, but not the generic declared system internal-application file-transfer batch contract, file schema, delivery responses or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Manhattan Warehouse Management Parcel Carrier Developer Documentation: https://developer.manh.com/docs/reference/app/mawm/parcel-carrier/

  - **Blue Yonder / BYJ-WHO-006**: `unavailable`. No outbound-manifest or shipping-label claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-006**: `partial`. SAP EWM Print Forms in Shipping and Receiving describes printing road waybills and loading lists using PDF-based forms or SAP Smart Forms, with automatic printing controlled through the Post Processing Framework and goods-issue conditions.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific shipping documents, but not carrier manifest and label files through the generic declared system internal-application file-transfer batch boundary or its delivery semantics. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Print Forms in Shipping and Receiving - SAP Documentation: https://help.sap.com/saphelp_ewm900/helpdata/en/4c/cf85aa7b2f404ebc9c6614bf7a1ed3/content.htm?no_cache=true

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://medialibrarycdn.blueyonder.com/-/media/files/blue%20yonder/master/knowledge%20center%20documents/brochure/advanced%20warehouse%20brochure.pdf?rev=-1 | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-logistics-appointment-scheduling | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/blog/2025/thinking-beyond-the-walls-of-the-warehouse | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://success.blueyonder.com/s/article/Which-are-the-types-of-Count-that-Warehouse-Management-System-WMS-uses?language=en_US | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/de-de/solutions/warehouse-management/warehouse-execution | unavailable_or_unusable | The saved first-party candidate is only a redirect response rather than a readable document body; it supports no claim or absence inference. |
| https://blueyonder.com/de-de/solutions/resourcing-and-labor-management/warehouse-labor | unavailable_or_unusable | The saved first-party candidate is only a redirect response rather than a readable document body; it supports no claim or absence inference. |
| https://blueyonder.com/de-de/industries/logistics-service-providers | unavailable_or_unusable | The saved first-party candidate is only a redirect response rather than a readable document body; it supports no claim or absence inference. |
| https://de.blueyonder.com/solutions/workforce-and-labor-management/warehouse-labor | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://de.blueyonder.com/solutions/warehouse-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/de-de/solutions/warehouse-management | unavailable_or_unusable | The saved first-party candidate is only a redirect response rather than a readable document body; it supports no claim or absence inference. |
| https://blueyonder.com/de-de/solutions/warehouse-management/warehouse-management-system | unavailable_or_unusable | The saved first-party candidate is only a redirect response rather than a readable document body; it supports no claim or absence inference. |
| https://blueyonder.com/de-de/solutions/warehouse-management/yard-management | unavailable_or_unusable | The saved first-party candidate is only a redirect response rather than a readable document body; it supports no claim or absence inference. |
| https://education.blueyonder.com/courses/ | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://education.blueyonder.com/ | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/supply-chain-planning/what-is-blue-yonder-flow-through-deployment | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://blueyonder.com/blog/2026/transform-fulfillment-performance-with-ai-built-for-the-warehouse | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://now.blueyonder.com/futurewms | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/warehouse-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/solutions/workforce-and-labor-management/warehouse-labor | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/blog/2024/creating-a-culture-that-engages-and-retains-warehouse-employees | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/workforce-labor-management/what-is-warehouse-labor-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://medialibrarycdn.blueyonder.com/mx/es/-/media/files/blue%20yonder/master/knowledge%20center%20documents/brochure/by-na-wfm-wlm-brochure-v2.pdf?rev=-1 | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://success.blueyonder.com/s/article/Carrier-manifest-cannot-be-closed-Incomplete-Shipments?language=en_US | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/blog/2025/introducing-your-partner-the-warehouse-operations-agent | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://success.blueyonder.com/s/article/RF-Cycle-count?language=en_US | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://medialibrarycdn.blueyonder.com/mx/es/-/media/files/blue%20yonder/master/knowledge%20center%20documents/solution%20sheet/warehouse%20tasking%20solution%20sheet.pdf?rev=667e5d4448d945d3b6f13dd947892ada | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://info.blueyonder.com/warehouse-management/what-is-a-warehouse-management-system | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/it-it/solutions/warehouse-management/warehouse-management-system | unavailable_or_unusable | The saved first-party candidate is only a redirect response rather than a readable document body; it supports no claim or absence inference. |
| https://info.blueyonder.com/warehouse-management/what-is-blue-yonder-warehouse-management-solution | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://medialibrarycdn.blueyonder.com/-/media/files/blue%20yonder/master/knowledge%20center%20documents/solution%20sheet/workforce%20management%20solution%20sheet.pdf?rev=-1 | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://blueyonder.com/resources/blue-yonder-workforce-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://www.manh.com/solutions/supply-chain-management-software/activewarehouse | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://www.manh.com/our-insights/resources/product-tour-hub/receive-inventory-and-cycle-count | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://manh.com/products/hub-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://interactive.manh.com/products/labor-management | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://interactive.manh.com/products/warehouse-management | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://www.manh.com/solutions/supply-chain-management-software/labor-management-system | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://developer.manh.com/docs/reference/app/mawm/ | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://www.manh.com/siteassets/3-column-card-container-block/manh-manhattan-mvp-en.pdf | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://manh.com/solutions/supply-chain-management-software/manhattan-scale?amp=&amp=&amp= | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://www.manh.com/solutions/supply-chain-management-software/warehouse-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://help.sap.com/saphelp_ewm900/helpdata/en/4f/459076a47246bde10000000a42189d/content.htm?no_cache=true | out_of_scope | The complete SAP page concerns quality counting of inbound delivery samples, not the scoped cycle-counting and inventory-adjustment contract; it supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_EXTENDED_WAREHOUSE_MANAGEMENT/3d97bec9bf1649099384bb8167df3cf2/47da5e09338a3c84e10000000a42189c.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/4cb4e7e04c1f1921e10000000a15822b.html | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/b01229f30240482f9a1acd4ac553bb8a.html | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://help.sap.com/saphelp_ewm900/helpdata/en/45/813508513a694ee10000000a155369/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/65c4edc97c5c45048192fb079cfd87f0.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/2d95c3180a974e0aad07556ee4d28e94/a260b6531de6b64ce10000000a174cb4.html | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/a4cacb53ad377114e10000000a174cb4.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/96c8cb53ad377114e10000000a174cb4.html | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://help.sap.com/saphelp_ewm900/helpdata/en/d4/d83d41d19bf623e10000000a155106/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |

## Source appendix

- https://www.manh.com/siteassets/content-with-media-row/yard-management_capability-brief-v7.pdf
- https://de.blueyonder.com/solutions/transportation-management/transportation-procurement
- https://help.sap.com/saphelp_ewm900/helpdata/en/47/da5e09338a3c84e10000000a42189c/content.htm?no_cache=true
- https://www.manh.com/siteassets/3-column-card-container-block/warehouse-manager-training.pdf
- https://help.sap.com/saphelp_ewm900/helpdata/en/4c/b4e7e04c1f1921e10000000a15822b/content.htm?no_cache=true
- https://help.sap.com/saphelp_ewm900/helpdata/en/b0/1229f30240482f9a1acd4ac553bb8a/content.htm?no_cache=true
- https://help.sap.com/saphelp_ewm900/helpdata/en/97/0f0241bd87ef6fe10000000a1550b0/content.htm?no_cache=true
- https://help.sap.com/saphelp_ewm900/helpdata/en/46/25fa8122bb4250e10000000a1553f6/content.htm?no_cache=true
- https://developer.manh.com/docs/reference/app/mawm/parcel-carrier/
- https://help.sap.com/saphelp_ewm900/helpdata/en/4c/cf85aa7b2f404ebc9c6614bf7a1ed3/content.htm?no_cache=true

## Coverage and handoff

Coverage becomes 340 reviewed / 287 unreviewed / 1020 vendor-source rows. T6 is 48/56 reviewed. Batch 55 should review the next 6 T6 records (pack and cartonization, pick task generation, putaway, replenishment, returns authorization, slotting optimization) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [5]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
