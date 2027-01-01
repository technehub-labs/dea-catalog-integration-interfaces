# CR-024 Tranche 6 batch 53 findings: T6 supply chain and manufacturing batch 53

Review date: 2026-12-31. Scope: Tranche 6 batch 53: freight charge calculation, freight order, freight settlement, load tender, shipment tracking, transport optimization.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 13 partial / 1 capability_only / 0 contradictory / 0 unsupported / 4 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- TM-TRP-008, OFU-TRP-008 and BYJ-TRP-008 each retain three T6 memberships across Carrier Performance, Delivery Appointment and Freight Charge Calculation. Batch 53 reviews Freight Charge Calculation and completes the batch-level collision review; no identifier was rewritten and maintainer/owner review remains required.
- First-party evidence is product, release and page specific. SAP evidence uses complete legacy TM 9.3 pages and Oracle evidence uses 26A online help; the readable Blue Yonder source is a German procurement page. No generic declared-system or cross-vendor contract is inferred.
- The complete Blue Yonder procurement read supports awarded-rate activation and procurement tendering only. Freight Order, Freight Settlement, Shipment Tracking and Transport Optimization are unavailable evidence assessments for Blue Yonder, not findings of capability absence. Truncated, loading-only, duplicate and unusable captures support no claim.
- The review date remains 2026-12-31; new saved first-party reads were retrieved in full on 2027-01-01. The reused complete Blue Yonder read retains its original retrieval date and received exact phrase checks for the new scoped claims.

## Record assessments

### Freight Charge Calculation

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-freight-charge-calculation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Calculate freight charges per rate agreement.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common freight charge calculation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TM-TRP-008 retains 3 T6 memberships; OFU-TRP-008 retains 3 T6 memberships; BYJ-TRP-008 retains 3 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-008**: `partial`. SAP TM Charge Calculation describes calculating transportation charges from maintained rate tables using agreements, calculation sheets and rate tables, with charge calculation triggered from Freight Order Management and mass calculation for multiple freight orders.
    - Limit: The named legacy SAP TM 9.3 evidence supports product-specific charge calculation, but not a freight-charge REST resource, request or response schema or the generic declared system internal-application request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Charge Calculation - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/75/46cc5219dcd142e10000000a4450e5/content.htm?no_cache=true

  - **Oracle / OFU-TRP-008**: `partial`. Oracle Transportation Management Rate Offering describes matching a released order shipment with qualifying rates under constraint checks and defines a rate offering as a service-provider contract that can include multiple charges.
    - Limit: The named Oracle 26A evidence supports rating and rate-offering capability, but not a freight-charge calculation REST resource, request or response schema or the generic declared system internal-application request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Rate Offering: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/rate_manager/create_rate_offering.htm

  - **Blue Yonder / BYJ-TRP-008**: `capability_only`. The complete German Blue Yonder Transportation Procurement page describes seamless activation of awarded rates in execution and integration of award results into Blue Yonder TMS with data export.
    - Limit: The named Blue Yonder evidence supports adjacent awarded-rate activation only; it does not verify freight-charge calculation, a REST resource, payloads or the generic declared system internal-application request-response contract. This is not a capability-absence finding; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Freight Order

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-freight-order`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Create freight orders from sales orders.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common freight order resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-001**: `partial`. SAP TM Creation and Editing of Freight Orders describes creating, editing and displaying freight orders, including creation from transportation planning, direct creation from a forwarding business document, copying and schedule-based creation.
    - Limit: The named legacy SAP TM 9.3 evidence supports freight-order creation capability, but not the declared sales-order-specific REST resource, request or response schema or the generic declared system internal-application request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Creation and Editing of Freight Orders - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/14/a4c6617d904a3686f5c00ba9b40e54/content.htm?no_cache=true

  - **Oracle / OFU-TRP-001**: `partial`. Oracle Transportation Management Transport Planning describes shipments created from order releases in Order Manager or an external system and bulk planning that determines equipment, costs, stop times, stop sequence and itinerary.
    - Limit: The named Oracle 26A evidence supports order-release and shipment-planning capability, but not sales-order-specific freight-order creation through a REST resource, payloads or the generic declared system internal-application request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transport Planning: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/configuration/setting_up_otm/transport_planning.htm

  - **Blue Yonder / BYJ-TRP-001**: `unavailable`. No freight-order creation claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tender packages, offers, awards and awarded-rate activation rather than a scoped freight-order creation contract.
    - Limit: The complete named Blue Yonder read does not establish creation of freight orders from sales orders, freight-order payloads or the generic declared system internal-application request-response boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Freight Settlement

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-freight-settlement`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Settle freight with carriers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common freight settlement resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-003**: `partial`. SAP TM Freight Settlement Document describes entering transportation invoicing data and forwarding it to SAP ERP for invoice verification through an XI message, with individual, collective and multiple freight settlement documents.
    - Limit: The named legacy SAP TM 9.3 evidence supports product-specific settlement document integration, but not the generic declared system internal-application file-transfer batch contract, file schema, delivery responses or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Freight Settlement Document - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/2f/90ba3c7a8540e59f5ca0959d82e994/content.htm?no_cache=true

  - **Oracle / OFU-TRP-003**: `partial`. Oracle Transportation Management Match or Unmatch Invoice describes manually matching payment invoices to buy shipments or shipment groups and making a matched invoice ready for payment approval.
    - Limit: The named Oracle 26A evidence supports invoice matching and payment-processing capability, but not carrier freight settlement through the generic declared system internal-application file-transfer batch boundary, file schema or delivery semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Match or Unmatch Invoice: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/settlement/25_payment_manager/26_payment_actions/match_invoices.htm

  - **Blue Yonder / BYJ-TRP-003**: `unavailable`. No freight-settlement claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tenders, awards and rates rather than scoped carrier invoice verification or settlement.
    - Limit: The complete named Blue Yonder read does not establish freight settlement, settlement files, payloads or the generic declared system internal-application file-transfer batch boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Load Tender

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-load-tender`.
- Declared boundary: `rest-api` / `external-partner` / `request-response`; Declared consumer class external-partner; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Tender loads to carriers with acceptance tracking.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common load tender resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-partner rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-002**: `partial`. SAP TM Shipment-Based Tendering describes initiating tendering for a shipment-based freight order and returning the tendering result to SAP ERP using IDoc SHPMNT05, including carrier acceptance status and confirmed details.
    - Limit: The named legacy SAP TM 9.3 evidence supports product-specific tendering and result integration, but not an external-partner REST tender resource, request or response schema or the generic declared system request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Shipment-Based Tendering - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/de/30a565fbbf462894407907c805ffd0/content.htm?no_cache=true

  - **Oracle / OFU-TRP-002**: `partial`. Oracle Transportation Management Secure Resources describes automatically approving and tendering a shipment to a service provider, selecting the lowest-cost qualifying provider and opening historic tender response and acceptance analysis.
    - Limit: The named Oracle 26A evidence supports tendering and acceptance-analysis capability, but not an external-partner REST tender resource, payload schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Secure Resources: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/shipment_manager/secure_resources.htm

  - **Blue Yonder / BYJ-TRP-002**: `partial`. The complete German Blue Yonder Transportation Procurement page describes optimized tender packages, carrier invitations, offer upload and submission, and integration of award results into Blue Yonder TMS with data export.
    - Limit: The named Blue Yonder evidence supports procurement tendering capability, but not load tendering through an external-partner REST request-response resource, acceptance-tracking payload or the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Shipment Tracking

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-shipment-tracking`.
- Declared boundary: `event-stream` / `internal-application` / `streaming`; Declared consumer class internal-application; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Integrate shipment event tracking visibility.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common shipment tracking resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-007**: `partial`. SAP TM Tracking of Freight Orders and Freight Bookings describes expected execution events, carrier event messages that update freight orders or bookings, and SAP Event Management alerts when delays occur.
    - Limit: The named legacy SAP TM 9.3 evidence supports product-specific execution tracking, but not the generic declared system internal-application event-stream streaming contract, event schema, delivery semantics or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Tracking of Freight Orders and Freight Bookings - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/5f/c387909b084b9cac585fef3ee423eb/content.htm?no_cache=true

  - **Oracle / OFU-TRP-007**: `partial`. Oracle Transportation Management Shipment Execution describes tracking events analogous to EDI X12-214, with responsible party, event, reason, time and location, and real-world information from supply-chain parties matched to shipments and other business objects.
    - Limit: The named Oracle 26A evidence supports tracking-event capability, but not the generic declared system internal-application event-stream streaming contract, topic schema, push-delivery semantics or idempotency. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shipment Execution: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/configuration/setting_up_otm/shipment_execution.htm

  - **Blue Yonder / BYJ-TRP-007**: `unavailable`. No scoped shipment-tracking event-stream claim is made from the complete Blue Yonder Transportation Procurement read; its procurement, tender and award content does not establish a shipment tracking event contract.
    - Limit: The complete named Blue Yonder read does not establish shipment tracking events, streaming payloads or the generic declared system internal-application event-stream boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Transport Optimization

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-transport-optimization`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Run transportation plan optimization.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common transport optimization resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-004**: `partial`. SAP TM VSR Optimization describes cost-effective assignment of freight units to capacities under constraints, generation of a transportation plan with planned freight orders, and return of the best solution found at the end of the planning run.
    - Limit: The named legacy SAP TM 9.3 evidence supports product-specific transportation optimization, but not the generic declared system internal-analyst file-transfer batch contract, input or output file schema or delivery semantics. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: VSR Optimization - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/4a/5a56e958b14204b9d9a65fed58ea6f/content.htm?no_cache=true

  - **Oracle / OFU-TRP-004**: `partial`. Oracle Transportation Management Bulk Plan Network Routing describes logic that optimizes routes for order releases by considering all order releases and network-leg options simultaneously.
    - Limit: The named Oracle 26A evidence supports network-route optimization capability, but not transportation optimization through the generic declared system internal-analyst file-transfer batch boundary, file payloads or delivery responses. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Bulk Plan Network Routing: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/bulk_plan_manager/bulk_plan_algorithm/network_based_routing.htm

  - **Blue Yonder / BYJ-TRP-004**: `unavailable`. No transportation-plan optimization claim is made from the complete Blue Yonder Transportation Procurement read; its scenario and award-allocation optimization content does not establish a scoped transportation optimization contract.
    - Limit: The complete named Blue Yonder read does not establish transportation-plan optimization, batch input or output files or the generic declared system internal-analyst file-transfer boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://blueyonder.com/blog/2026/blue-yonder-named-a-leader-in-the-gartner-magic-quadrant-for-tms | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://success.blueyonder.com/s/article/Understanding-Auto-Tender-and-Carrier-Sequential-Tendering?language=en_US | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/customers/betagro | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/why-blue-yonder/blue-yonder-network/carrier-lsp-network | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://success.blueyonder.com/s/article/What-is-Freight-Order-Management?language=en_US | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/customers/linfox | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://success.blueyonder.com/s/article/How-to-check-the-LTL-rate-configuration-in-Manu-TMS-application?language=en_US | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-blue-yonder-transportation-manager | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-blue-yonder-transportation-optimization | unavailable_or_unusable | The saved first-party candidate was unavailable or returned no readable document body; it supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-a-transportation-management-system | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-blue-yonder-network-transportation-visibility | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/bulk_plan_manager/bulk_plan.htm | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/bulk_plan_manager/bulk_plan_algorithm/bulk_plan_algorithm.htm | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/9f/52e452eb13ec2de10000000a423f68/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/8f/9e26550767a92de10000000a44538d/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/ff/8bbbea9bd0421b9f833793d8d52b3d/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/25/7f0399a7a14795ac3f993ac2a22430/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/15/d84140b0fe11df375c000f20fcb6a9/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |

## Source appendix

- https://help.sap.com/saphelp_tm93/helpdata/en/75/46cc5219dcd142e10000000a4450e5/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/rate_manager/create_rate_offering.htm
- https://de.blueyonder.com/solutions/transportation-management/transportation-procurement
- https://help.sap.com/saphelp_tm93/helpdata/en/14/a4c6617d904a3686f5c00ba9b40e54/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/configuration/setting_up_otm/transport_planning.htm
- https://help.sap.com/saphelp_tm93/helpdata/en/2f/90ba3c7a8540e59f5ca0959d82e994/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/settlement/25_payment_manager/26_payment_actions/match_invoices.htm
- https://help.sap.com/saphelp_tm93/helpdata/en/de/30a565fbbf462894407907c805ffd0/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/shipment_manager/secure_resources.htm
- https://help.sap.com/saphelp_tm93/helpdata/en/5f/c387909b084b9cac585fef3ee423eb/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/configuration/setting_up_otm/shipment_execution.htm
- https://help.sap.com/saphelp_tm93/helpdata/en/4a/5a56e958b14204b9d9a65fed58ea6f/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/bulk_plan_manager/bulk_plan_algorithm/network_based_routing.htm

## Coverage and handoff

Coverage becomes 334 reviewed / 293 unreviewed / 1002 vendor-source rows. T6 is 42/56 reviewed. Batch 54 should review the next 6 T6 records (cross-dock, cycle counting, dock scheduling, inbound receiving, labor standards, outbound manifest) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [3]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
