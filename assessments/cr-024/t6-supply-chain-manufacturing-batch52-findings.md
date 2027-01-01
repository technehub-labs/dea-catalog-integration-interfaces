# CR-024 Tranche 6 batch 52 findings: T6 supply chain and manufacturing batch 52

Review date: 2026-12-31. Scope: Tranche 6 batch 52: supply chain control tower, track-and-trace event ingestion, carrier master and rate, carrier performance, dangerous goods compliance, delivery appointment.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 14 partial / 2 capability_only / 0 contradictory / 0 unsupported / 2 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- P4-VIS-004, FKT-VIS-004 and SPO-VIS-004 each retain four T6 memberships across Bill of Lading Automation, ETA Sharing, Exception Alerting and Supply Chain Control Tower. Batch 52 reviews Supply Chain Control Tower and completes the batch-level collision review; no identifier was rewritten and maintainer/owner review remains required.
- TM-TRP-008, OFU-TRP-008 and BYJ-TRP-008 each retain three T6 memberships across Carrier Performance, Delivery Appointment and Freight Charge Calculation. Batch 52 reviews the first two; collision review remains open for Freight Charge Calculation in batch 53. No identifier was rewritten and maintainer/owner review remains required.
- First-party evidence is product, release and page specific. SAP carrier-performance and master-data evidence uses legacy TM 9.2 and 9.3 pages; SAP appointment evidence is SAP EWM, not SAP TM; Oracle scorecard evidence is a Transportation Intelligence dashboard; Blue Yonder evidence is a German procurement page. No generic declared-system or cross-vendor contract is inferred.
- The complete Blue Yonder procurement read supports carrier-rate and adjacent performance evidence only. It does not establish dangerous-goods compliance or delivery-appointment capability; those rows are unavailable evidence assessments, not findings of capability absence. Truncated, loading-only, duplicate and unusable captures support no claim.
- The review date remains 2026-12-31; new saved first-party reads were retrieved in full on 2027-01-01. Reused complete reads retain their original retrieval dates and received exact phrase checks for the new scoped claims.

## Record assessments

### Supply Chain Control Tower

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-supply-chain-control-tower`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Monitors network-wide flow and exception KPIs.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common supply chain control tower resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. P4-VIS-004 retains 4 T6 memberships; FKT-VIS-004 retains 4 T6 memberships; SPO-VIS-004 retains 4 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-004**: `partial`. The project44 and o9 Solutions page describes real-time, high-fidelity data and predictive insights across transportation modes, with agile planning, scenario management and delivery-performance improvement across the supply chain.
    - Limit: The named project44 page concerns a joint o9 Solutions control-tower offering dated 2021-05-10. It supports network-wide visibility and performance capability, but not exception-KPI resources, response schemas or the generic declared system internal-analyst REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: o9 Solutions’ Control Tower and project44: Real-Time Visibility, Alerts, and Resolution: https://www.project44.com/resources/o9-solutions-control-tower-and-project44-real-time-visibility-alerts-and-resolution/

  - **FourKites / FKT-VIS-004**: `partial`. FourKites Shipment Twin describes a live replica of every in-transit load across the global network, combining predicted arrival, exception status and carrier performance, with reliability scoring by carrier, lane, mode and season.
    - Limit: The named FourKites evidence supports network-wide flow, exception and carrier-performance visibility, but not a control-tower KPI REST resource, response schema or the generic declared system internal-analyst request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shipment Twin | Fourkites: https://www.fourkites.ai/platform/digital-twins/shipment-twin

  - **Shippeo / SPO-VIS-004**: `partial`. Shippeo describes standardized milestones and real-time shipment information across modes, carrier-network monitoring, root-cause analysis of delays across carriers, lanes and sites, and interactive dashboards with digests and alerts.
    - Limit: The named Shippeo evidence supports network-wide monitoring and dashboard capability, but not a defined exception-KPI REST resource, response schema or the generic declared system internal-analyst request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shippeo | Real-time Supply Chain Visibility & AI-Powered Orchestration: https://www.shippeo.com/en/platform/predictive-visibility

### Track-and-Trace Event Ingestion

- Interface: `dea:integration-interface-supply-chain-visibility-platform-visibility-network-track-and-trace-event-ingestion`.
- Declared boundary: `event-stream` / `internal-machine` / `streaming`; Declared consumer class internal-machine; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the Visibility Network sub-system of a Supply Chain Visibility Platform: Ingest track-and-trace events from carriers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common track-and-trace event ingestion resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **project44 / P4-VIS-001**: `partial`. project44 Customs Broker Visibility describes a tracking-history endpoint returning shipment events, positions, stops and route segments, with customs events collected through APIs, EDI and other exchange methods.
    - Limit: The named project44 evidence is scoped to ocean customs-broker visibility and a tracking-history retrieval endpoint, not carrier track-and-trace ingestion through the generic declared system internal-machine streaming boundary. Topic schemas, push delivery and streaming semantics remain unverified; suite-wide and cross-vendor proof is not inferred.
    - Source: Customs Broker Visibility - project44 Developer Portal: https://developers.project44.com/guides/shippers/visibility/ocean/customs-broker-visibility

  - **FourKites / FKT-VIS-001**: `partial`. FourKites describes consuming real-time carrier status updates and ingesting shipment data from varied sources including API, EDI and ELD, with carrier exceptions and milestones captured for LTL loads.
    - Limit: The named FourKites LTL FAQ supports carrier-event ingestion capability, but not the generic declared system internal-machine streaming contract, event-topic schema, delivery semantics or current-release behavior. Product-scope differences remain, and suite-wide and cross-vendor proof is not inferred.
    - Source: FAQs about FourKites’ LTL Shipment Tracking | FourKites: https://www.fourkites.ai/blogs/faqs-about-fourkites-ltl-shipment-tracking

  - **Shippeo / SPO-VIS-001**: `partial`. Shippeo describes connecting and managing a carrier network, standardized milestones and real-time shipment information across road, parcel, rail, ocean and air, with APIs, EDI, file-based exchanges and carrier or telematics connections.
    - Limit: The named Shippeo evidence supports multi-carrier milestone and shipment-data ingestion capability, but not the generic declared system internal-machine streaming boundary, event schema or push-delivery semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shippeo | Real-time Supply Chain Visibility & AI-Powered Orchestration: https://www.shippeo.com/en/platform/predictive-visibility

### Carrier Master & Rate

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-carrier-master-rate`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Maintain carrier master and rate tables.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common carrier master and rate resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-005**: `partial`. SAP TM Master Data Cockpit describes agreements and charge-management master data by business partner, current agreements and rate tables, rates for a purchasing organization and specific carrier, and mass changes to rate values.
    - Limit: The named legacy SAP TM 9.3 evidence supports carrier-specific rate visibility and rate maintenance, but not a complete carrier-master and rate-table REST resource, payload schema or the generic declared system internal-application request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Master Data Cockpit - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/20/0eb461974749a6b8c8f2df5c714e00/content.htm?no_cache=true

  - **Oracle / OFU-TRP-005**: `partial`. Oracle Transportation Management Service Provider Manager describes tools to define and manage carriers and their service geographies, edit service-provider information, and associate service providers with rate offerings and shipments.
    - Limit: The named Oracle evidence supports carrier master and rate-offering association capability, but not rate-table maintenance resources, request or response schemas or the generic declared system internal-application REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Service Provider Manager: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/location_manager/create_sp.htm?agt=index

  - **Blue Yonder / BYJ-TRP-005**: `partial`. Blue Yonder Transportation Procurement describes unified carrier-relationship management, detailed carrier capability and requirement collection, and seamless activation of awarded rates in execution.
    - Limit: The named German Blue Yonder procurement page supports carrier-relationship and awarded-rate capability, but not a carrier-master and rate-table REST resource, payload schema or the generic declared system internal-application request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Carrier Performance

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-carrier-performance`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Scores carriers on tender acceptance and on-time delivery.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common carrier performance resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TM-TRP-008 retains 3 T6 memberships; OFU-TRP-008 retains 3 T6 memberships; BYJ-TRP-008 retains 3 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-008**: `partial`. SAP TM Carrier Performance Analysis describes carrier ranking using KPI profiles, including delivery reliability and invoice discrepancy, and graphs of pickup and delivery delays for carrier selection in freight-agreement RFQs.
    - Limit: The named legacy SAP TM 9.2 evidence supports carrier-performance analysis, but not tender-acceptance scoring, an internal-analyst REST resource, response schema or the generic declared system request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Carrier Performance Analysis - SAP Documentation: https://help.sap.com/saphelp_tm92/helpdata/en/d0/68025292009a33e10000000a44538d/content.htm?no_cache=true

  - **Oracle / OFU-TRP-008**: `partial`. Oracle Transportation Management Carrier Scorecard Dashboard describes an overall carrier score based on on-time delivery, on-time pickup and tender acceptance, with separate tender-acceptance and on-time-delivery reports.
    - Limit: The named Oracle evidence is a Transportation Intelligence dashboard, not an internal-analyst REST resource. It does not verify request or response schemas or the generic declared system request-response contract; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Carrier Scorecard Dashboard: https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/business_intelligence/reference_guide/dashboard_reports/carrier_scorecard_dashboard.htm

  - **Blue Yonder / BYJ-TRP-008**: `capability_only`. Blue Yonder Transportation Procurement describes optimized carrier decisions based on performance and management of historical TMS transactions for fact-based procurement decisions.
    - Limit: The named German Blue Yonder evidence supports adjacent performance-informed carrier selection only; it does not verify tender-acceptance and on-time-delivery scoring, an internal-analyst REST resource, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Dangerous Goods Compliance

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-dangerous-goods-compliance`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Check dangerous goods compliance.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common dangerous goods compliance resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-006**: `partial`. SAP TM describes automatic and manual dangerous-goods checks for business documents against defined rules and blocks freight units with dangerous-goods errors for planning and execution.
    - Limit: The named legacy SAP TM 9.3 evidence supports dangerous-goods check capability, but not a compliance-check REST resource, request or response schema or the generic declared system internal-application request-response contract. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Dangerous Goods Checks with ERP Logistics Integration - SAP Documentation: https://help.sap.com/saphelp_tm93/helpdata/en/0f/dd2f5960d04ae89735dd778b127884/content.htm?no_cache=true

  - **Oracle / OFU-TRP-006**: `partial`. Oracle Transportation Management Hazardous Item Manager describes a hazardous-material library, validation of hazardous items on shipments, and database checks when a hazardous shipment is built.
    - Limit: The named Oracle evidence supports hazardous-material validation capability, but not a dangerous-goods compliance REST resource, request or response schema or the generic declared system internal-application request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Hazardous Item: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/hazmat_manager/create_haz_item.htm?agt=index

  - **Blue Yonder / BYJ-TRP-006**: `unavailable`. No dangerous-goods compliance claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tenders, awarded rates and carrier relationships without a scoped dangerous-goods check.
    - Limit: The complete named Blue Yonder read does not establish dangerous-goods compliance evaluation, compliance payloads or the generic declared system internal-application request-response boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

### Delivery Appointment

- Interface: `dea:integration-interface-transportation-management-system-tms-transportation-freight-delivery-appointment`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Transportation & Freight sub-system of a Transportation Management System (TMS): Schedules delivery appointments with consignees.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common delivery appointment resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TM-TRP-008 retains 3 T6 memberships; OFU-TRP-008 retains 3 T6 memberships; BYJ-TRP-008 retains 3 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / TM-TRP-008**: `capability_only`. SAP EWM Dock Appointment describes planned and executed start and end time slots and Create Dock Appointment and Cancel Dock Appointment operations before processing starts.
    - Limit: The named evidence is for SAP EWM, not SAP TM, and supports adjacent dock-appointment capability only. It does not verify consignee delivery scheduling, an external-customer REST resource, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Dock Appointment - SAP Documentation: https://help.sap.com/doc/saphelp_ewm900/9.0/en-US/17/b4982fbef411da2b24000f20dac9ef/content.htm?no_cache=true

  - **Oracle / OFU-TRP-008**: `partial`. Oracle Transportation Management describes pickup and delivery appointments arranged by a service provider and recorded manually, through XML integration, or through service-provider shipment-tracking events.
    - Limit: The named Oracle evidence supports appointment recording capability, but not consignee scheduling through the declared external-customer REST request-response resource, payload schema or generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Set Appointments: https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/general/appointments.htm

  - **Blue Yonder / BYJ-TRP-008**: `unavailable`. No delivery-appointment claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tenders, awarded rates and carrier relationships without a scoped delivery-appointment contract.
    - Limit: The complete named Blue Yonder read does not establish consignee delivery-appointment scheduling, appointment payloads or the generic declared system external-customer request-response boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://info.blueyonder.com/transportation-management/what-is-blue-yonder-network-appointment-scheduling | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-blue-yonder-business-analysis-for-transportation | unavailable_or_unusable | The saved first-party candidate was unavailable, returned no readable document body, or resolved to a not-found page; it supports no claim or absence inference. |
| https://blueyonder.com/resources/detailed-scheduling | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/solutions/transportation-management/transportation-execution | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://de.blueyonder.com/solutions/transportation-management/transportation-execution | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-blue-yonder-logistics-procurement | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://now.blueyonder.com/TMS-Blue-Yonder-Network.html | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/resources/transportation-management-solution-with-blue-yonder-network | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-blue-yonder-transportation-planner | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://de.blueyonder.com/solutions/transportation-management/transportation-planning | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://medialibrarycdn.blueyonder.com/-/media/files/blue%20yonder/master/knowledge%20center%20documents/solution%20sheet/logistics%20procurement%20solution%20sheet.pdf?rev=-1 | unavailable_or_unusable | The saved first-party candidate was unavailable, returned no readable document body, or resolved to a not-found page; it supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-specialized-transportation-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://de.blueyonder.com/why-blue-yonder/blue-yonder-network/supplier-network | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://de.blueyonder.com/solutions/transportation-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://medialibrarycdn.blueyonder.com/-/media/files/blue%20yonder/master/knowledge%20center%20documents/solution%20sheet/transportation%20management%20solution%20sheet.pdf?rev=-1 | unavailable_or_unusable | The saved first-party candidate was unavailable, returned no readable document body, or resolved to a not-found page; it supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-the-blue-yonder-transportation-management-solution | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://blueyonder.com/solutions/transportation-management | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://info.blueyonder.com/transportation-management/what-is-transportation-analytics | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://docs.oracle.com/en/cloud/saas/transportation/24b/otmol/general/appointments.htm | unavailable_or_unusable | The saved Oracle URL resolved to a generic Get Started shell rather than the requested scoped document body; it supports no claim or absence inference. |
| https://docs.oracle.com/en/cloud/saas/transportation/24a/otmol/business_intelligence/reference_guide/dashboard_reports/carrier_scorecard_dashboard.htm | unavailable_or_unusable | The saved Oracle URL resolved to a generic Get Started shell rather than the requested scoped document body; it supports no claim or absence inference. |
| https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/procurement/rate_maintenance/rate_maintenance_overview.htm | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/7a/c50b6a0edc4cb686e0a1585d5116ee/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/d068025292009a33e10000000a44538d.html | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/c23549e8989646d7b223984eb980d952.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/docs/r/54cf405c9d9e4c96bf091967ea29d6a7/9.5.0/en-US/0fdd2f5960d04ae89735dd778b127884.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/docs/business-network-freight-collaboration/application-help/dock-appointment-scheduling | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/doc/e1b2026259d84fc29e6e6760da815011/LBN/en-US/515eb86b3b024a87a62fdf63e47d3b77.html | unavailable_or_unusable | The saved first-party candidate was unavailable, returned no readable document body, or resolved to a not-found page; it supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_TRANSPORTATION_MANAGEMENT/54cf405c9d9e4c96bf091967ea29d6a7/200eb461974749a6b8c8f2df5c714e00.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/5b/2dd77075064051999b153603ad1f41/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e3dc5400c1cc41d1bc0ae0e7fd9aa5a2/5b2dd77075064051999b153603ad1f41.html | unavailable_or_unusable | The saved first-party candidate was unavailable, returned no readable document body, or resolved to a not-found page; it supports no claim or absence inference. |
| https://help.sap.com/saphelp_tm93/helpdata/en/8f/239f5ae0054cbba9f458e7e12cb602/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/docs/sap_transportation_management/54cf405c9d9e4c96bf091967ea29d6a7/3dbac2009df0459da845e03e6802817f.html | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://shippeo.com/en/platform/multimodal-tracking | duplicate | The saved Shippeo URL resolved to the same complete platform-overview body as the selected predictive-visibility read; it is a duplicate capture and supports no independent claim or absence inference. |
| https://www.shippeo.com/platform/products/performance-insights | duplicate | The saved Shippeo URL resolved to the same complete platform-overview body as the selected predictive-visibility read; it is a duplicate capture and supports no independent claim or absence inference. |

## Source appendix

- https://www.project44.com/resources/o9-solutions-control-tower-and-project44-real-time-visibility-alerts-and-resolution/
- https://www.fourkites.ai/platform/digital-twins/shipment-twin
- https://www.shippeo.com/en/platform/predictive-visibility
- https://developers.project44.com/guides/shippers/visibility/ocean/customs-broker-visibility
- https://www.fourkites.ai/blogs/faqs-about-fourkites-ltl-shipment-tracking
- https://help.sap.com/saphelp_tm93/helpdata/en/20/0eb461974749a6b8c8f2df5c714e00/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/location_manager/create_sp.htm?agt=index
- https://de.blueyonder.com/solutions/transportation-management/transportation-procurement
- https://help.sap.com/saphelp_tm92/helpdata/en/d0/68025292009a33e10000000a44538d/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26c/otmol/business_intelligence/reference_guide/dashboard_reports/carrier_scorecard_dashboard.htm
- https://help.sap.com/saphelp_tm93/helpdata/en/0f/dd2f5960d04ae89735dd778b127884/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/planning/hazmat_manager/create_haz_item.htm?agt=index
- https://help.sap.com/doc/saphelp_ewm900/9.0/en-US/17/b4982fbef411da2b24000f20dac9ef/content.htm?no_cache=true
- https://docs.oracle.com/en/cloud/saas/transportation/26a/otmol/general/appointments.htm

## Coverage and handoff

Coverage becomes 328 reviewed / 299 unreviewed / 984 vendor-source rows. T6 is 36/56 reviewed. Batch 53 should review the next 6 T6 records (freight charge calculation, freight order, freight settlement, load tender, shipment tracking, transport optimization) after updated main and green CI are confirmed. 6 shared identifiers retain their exact preflight memberships (membership sizes [3, 4]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
