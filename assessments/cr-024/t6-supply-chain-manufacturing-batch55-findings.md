# CR-024 Tranche 6 batch 55 findings: T6 supply chain and manufacturing batch 55

Review date: 2026-12-31. Scope: Tranche 6 batch 55: pack and cartonization, pick task generation, putaway, replenishment, returns authorization, slotting optimization.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 8 partial / 3 capability_only / 0 contradictory / 0 unsupported / 7 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- MA-WHO-002, BYJ-WHO-002 and S4-WHO-002 each retain five T6 memberships across Dock Scheduling, Labor Standards, Putaway, Wave Planning and Yard Management. Batch 55 reviews Putaway; collision review remains open for Wave Planning and Yard Management in batch 56. No identifier was rewritten and maintainer/owner review remains required.
- First-party evidence is product, release and page specific. SAP evidence uses complete legacy EWM 9.0 pages; Manhattan evidence uses current developer documentation and a 2023 role-based training brief. No generic declared-system or cross-vendor contract is inferred.
- No complete first-party Blue Yonder WMS read was saved for this batch. All six Blue Yonder rows are unavailable evidence assessments, not findings of capability absence. The reused complete Transportation Procurement read documents source scope only and supports no WMS claim; truncated, loading-only and unusable captures support no claim.
- Manhattan pack and cartonization is capability_only because the Locus page places order cubing before WM work release without identifying the pack component or API. Replenishment is capability_only for adjacent restocking, and returns authorization is capability_only for adjacent inbound disposition handling. Slotting optimization is unavailable because robot travel optimization does not establish velocity-based inventory slotting. None implies capability absence.
- The pinned Returns Authorization offering also repeats Calculate labor standards and performance wording. This assessment preserves the pinned source and reviews the returns-authorization scope; maintainer/owner review must resolve that source anomaly without an unapproved catalogue edit.
- 0 repeated capture(s) of the same URL were deduplicated and support no separate claim. The review date remains 2026-12-31; new saved first-party reads were retrieved in full on 2027-01-01, and reused complete reads retain their original retrieval dates.

## Record assessments

### Pack & Cartonization

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-pack-cartonization`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Pack and cartonize shipments.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common pack and cartonization resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-005**: `capability_only`. The Manhattan Locus developer page states that orders are cubed into optimal shipping containers before WM releases work, and documents REST/JSON OrderJob messages for downstream picking.
    - Limit: The named Manhattan page provides adjacent cubing and shipping-container context but does not identify the component or API that performs pack and cartonization. It does not verify the generic declared system internal-application REST request-response pack contract, payloads or idempotency. This is not a capability-absence finding; current-release and cross-vendor proof is not inferred.
    - Source: Manhattan Warehouse Management Locus Robotics Developer Documentation: https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/locus-robotics/

  - **Blue Yonder / BYJ-WHO-005**: `unavailable`. No pack-and-cartonization claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-005**: `partial`. SAP EWM Packing at the Work Center describes packing products into handling units and handling units into other handling units, creating and repacking handling units, transmitting exact weight from connected scales, and printing handling-unit documents.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific packing and handling-unit operations, but not the generic declared system internal-application REST request-response pack-and-cartonization contract, resource schema, delivery responses or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Packing at the Work Center (SAP Library - Handling Unit (HU)): https://help.sap.com/saphelp_ewm900/helpdata/en/d4/d83d41d19bf623e10000000a155106/content.htm?no_cache=true

### Pick Task Generation

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-pick-task-generation`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Generate pick tasks by strategy; Plan and release pick waves.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common pick task generation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-004**: `partial`. Manhattan Warehouse Management developer documentation describes direct Locus integration over REST with standard JSON messages, WM work release with picking details through OrderJob.New, pick confirmation, priority update and cancellation messages.
    - Limit: The named Manhattan developer evidence supports product-specific pick-task exchange with an external robotics system, but not the generic declared system internal-application file-transfer batch contract, batch file schema, wave-planning file or delivery semantics. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Manhattan Warehouse Management Locus Robotics Developer Documentation: https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/locus-robotics/

  - **Blue Yonder / BYJ-WHO-004**: `unavailable`. No pick-task-generation or pick-wave claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-004**: `partial`. SAP EWM describes creating warehouse tasks for stock removal from outbound delivery orders, using stock-removal strategies, releasing waves, automatic creation through the Post Processing Framework, and manual task creation.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific pick-task generation and wave release, but not the generic declared system internal-application file-transfer batch contract, batch files, schemas or delivery semantics. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Creation of Warehouse Tasks for Stock Removal (SAP Library - Goods Issue): https://help.sap.com/saphelp_ewm900/helpdata/en/6c/657c4177f1030de10000000a1550b0/content.htm?no_cache=true

### Putaway

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-putaway`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Allocate and execute putaway tasks.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common putaway resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. MA-WHO-002 retains 5 T6 memberships; BYJ-WHO-002 retains 5 T6 memberships; S4-WHO-002 retains 5 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-002**: `partial`. Manhattan Warehouse Management developer documentation describes direct Grey Orange integration over REST with standard JSON messages, putaway allocation details in Put Expectation, storage-location assignment, and Put Complete confirmation.
    - Limit: The named Manhattan developer evidence supports product-specific putaway exchange with an external robotics system, but not the generic declared system internal-application REST request-response boundary direction, common resource schema or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Manhattan Warehouse Management Grey Orange Developer Documentation: https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/grey-orange/

  - **Blue Yonder / BYJ-WHO-002**: `unavailable`. No putaway-allocation or putaway-execution claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-002**: `partial`. SAP EWM describes automatically creating putaway warehouse tasks from inbound-delivery warehouse requests, determining storage bins with putaway strategies, grouping tasks into warehouse orders, and supporting Post Processing Framework or manual creation.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific putaway task allocation and execution, but not the generic declared system internal-application REST request-response contract, resource payloads, delivery responses or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Creation of Warehouse Tasks for Putaway (SAP Library - Goods Receipt): https://help.sap.com/saphelp_ewm900/helpdata/en/08/802f418378ef23e10000000a155106/content.htm?no_cache=true

### Replenishment

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-replenishment`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Manage min/max replenishment moves.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common replenishment resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-011**: `capability_only`. The Manhattan Locus developer page describes directed robotic picking and restocking, with travel optimization supporting putaway and picking processes.
    - Limit: The named Manhattan page supports adjacent restocking and travel-optimization capability only; it does not verify min/max replenishment moves, replenishment batch files or the generic declared system internal-application file-transfer batch contract. This is not a capability-absence finding; current-release and cross-vendor proof is not inferred.
    - Source: Manhattan Warehouse Management Locus Robotics Developer Documentation: https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/locus-robotics/

  - **Blue Yonder / BYJ-WHO-011**: `unavailable`. No min/max-replenishment claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-011**: `partial`. SAP EWM Replenishment Control describes filling picking areas according to demand, minimum and maximum quantities, minimum replenishment quantities, planned or order-related replenishment in the background, and automatic replenishment after warehouse-task confirmation.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific min/max replenishment, but not the generic declared system internal-application file-transfer batch contract, file schemas, delivery responses or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Replenishment Control (SAP Library - Goods Issue): https://help.sap.com/saphelp_ewm900/helpdata/en/fb/4017416584f06fe10000000a1550b0/content.htm?no_cache=true

### Returns Authorization

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-returns-authorization`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Calculate labor standards and performance; Process returns authorization (RMA).
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common returns authorization resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-009**: `capability_only`. The Manhattan Active Warehouse Management role-based training brief lists inbound disposition issues and ASN or receiving variances among the topics for warehouse leaders and supervisors.
    - Limit: The named Manhattan training brief supports adjacent inbound exception and disposition handling only; it does not verify returns authorization, an RMA resource or the generic declared system internal-application REST request-response contract. This is not a capability-absence finding; current-release and cross-vendor proof is not inferred.
    - Source: Manhattan Active Warehouse Management Role-Based Training for Warehouse Leaders and Supervisors: https://www.manh.com/siteassets/3-column-card-container-block/warehouse-manager-training.pdf

  - **Blue Yonder / BYJ-WHO-009**: `unavailable`. No returns-authorization or RMA claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-009**: `partial`. SAP Advanced Returns Management describes returns orders and returns stock transport orders, managing returns stock at storage-bin level, ERP creation of returns orders, inbound delivery receipt in EWM, inspection, and putaway or other logistical follow-up actions.
    - Limit: The named SAP evidence supports product-specific returns processing, but not the generic declared system internal-application REST request-response returns-authorization resource, RMA payloads, delivery responses or idempotency. The pinned offering also repeats labor-standard wording; no catalogue correction is made here. Current-release and cross-vendor proof is not inferred.
    - Source: Advanced Returns Management - SAP Documentation: https://help.sap.com/saphelp_ewm900/helpdata/en/57/0d7a28ff3e465d9780b3afcf1cab78/content.htm?no_cache=true

### Slotting Optimization

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-slotting-optimization`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Optimize inventory slotting by velocity.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common slotting optimization resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 2 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-008**: `unavailable`. The complete Manhattan Locus read describes directed robotic picking, restocking and travel optimization, but no inventory-slotting-by-velocity claim is made from that adjacent material.
    - Limit: The named Manhattan read does not establish velocity-based inventory slotting, slotting analysis files or the generic declared system internal-analyst file-transfer batch boundary. This is an evidence limitation, not capability absence; current-release and cross-vendor proof is not inferred.
    - Source: Manhattan Warehouse Management Locus Robotics Developer Documentation: https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/locus-robotics/

  - **Blue Yonder / BYJ-WHO-008**: `unavailable`. No velocity-based-slotting claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-008**: `partial`. SAP EWM Rearrangement describes moving fast-moving items to optimal storage bins, comparing current storage parameters with slotting parameters, sorting search sequences by slotting index, planning rearrangement as a wave, and background execution.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific slotting-related rearrangement, but not velocity-based optimization analytics or the generic declared system internal-analyst file-transfer batch contract, file schemas or delivery semantics. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Rearrangement (SAP Library - Goods Receipt): https://help.sap.com/saphelp_ewm900/helpdata/en/9c/872041c877f623e10000000a155106/content.htm?no_cache=true

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/ | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://www.manh.com/our-insights/resources/product-tour-hub/pack-station | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://www.manh.com/solutions/supply-chain-planning-software/inventory-replenishment-system | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://www.manh.com/solutions/omnichannel-software-solutions/order-management-system/returns-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://interactive.manh.com/products/slotting-optimization | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://www.manh.com/en-in/our-solutions/supply-chain-management-software/warehouse-management-system/slotting-optimization | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://www.manh.com/en-sg/our-solutions/supply-chain-management-software/warehouse-management-system | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://help.sap.com/saphelp_ewm900/helpdata/en/4f/4c0f1befea13ade10000000a421937/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/4bc46aed5a304b41e10000000a42189e.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9832125c23154a179bfa1784cdc9577a/9a252af31a3f4c00a3de772b9ed01cf7.html | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://help.sap.com/saphelp_ewm900/helpdata/en/48/890776d2b21b5ae10000000a42189c/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |

## Source appendix

- https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/locus-robotics/
- https://de.blueyonder.com/solutions/transportation-management/transportation-procurement
- https://help.sap.com/saphelp_ewm900/helpdata/en/d4/d83d41d19bf623e10000000a155106/content.htm?no_cache=true
- https://help.sap.com/saphelp_ewm900/helpdata/en/6c/657c4177f1030de10000000a1550b0/content.htm?no_cache=true
- https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/grey-orange/
- https://help.sap.com/saphelp_ewm900/helpdata/en/08/802f418378ef23e10000000a155106/content.htm?no_cache=true
- https://help.sap.com/saphelp_ewm900/helpdata/en/fb/4017416584f06fe10000000a1550b0/content.htm?no_cache=true
- https://www.manh.com/siteassets/3-column-card-container-block/warehouse-manager-training.pdf
- https://help.sap.com/saphelp_ewm900/helpdata/en/57/0d7a28ff3e465d9780b3afcf1cab78/content.htm?no_cache=true
- https://help.sap.com/saphelp_ewm900/helpdata/en/9c/872041c877f623e10000000a155106/content.htm?no_cache=true

## Coverage and handoff

Coverage becomes 346 reviewed / 281 unreviewed / 1038 vendor-source rows. T6 is 54/56 reviewed. Batch 56 should review the next 2 T6 records (wave planning, yard management) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [5]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
