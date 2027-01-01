# CR-024 Tranche 6 batch 56 findings: T6 supply chain and manufacturing batch 56

Review date: 2026-12-31. Scope: Tranche 6 batch 56: wave planning, yard management.

## Scope and method

This batch reviews 2 pinned interface records and 6 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 6 vendor rows but 3 unique declared identifiers. Ratings are 3 partial / 1 capability_only / 0 contradictory / 0 unsupported / 2 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- MA-WHO-002, BYJ-WHO-002 and S4-WHO-002 each retain five T6 memberships across Dock Scheduling, Labor Standards, Putaway, Wave Planning and Yard Management. Batch 56 reviews the final two; all five T6 memberships are now reviewed. The collisions still require maintainer/owner review, no identifier was rewritten, and no T6 membership remains unreviewed.
- First-party evidence is product, release and page specific. SAP evidence uses complete legacy EWM 9.0 wave documentation and ESM EWM 7.02 dock-appointment business-object documentation; Manhattan evidence uses current developer documentation and a 2023 yard capability brief. No generic declared-system or cross-vendor contract is inferred.
- No complete first-party Blue Yonder WMS read was saved for this batch. Both Blue Yonder rows are unavailable evidence assessments, not findings of capability absence. The reused complete Transportation Procurement read documents source scope only and supports no WMS claim; new truncated and loading-only captures support no claim.
- Manhattan wave planning is capability_only because the Locus developer page proves adjacent work release and task-priority messages, not consolidated wave planning or a batch-file contract. Manhattan yard management is partial for product-specific trailer and dock coordination, not a generic REST boundary. Neither row implies suite-wide or current-release proof.
- Authorized T6 scope is complete after this batch. Do not start batch 57 or T7. No duplicate batch-56 URL captures were found (0). The review date remains 2026-12-31; new saved first-party reads were retrieved in full on 2027-01-01, and reused complete reads retain their original retrieval dates.

## Record assessments

### Wave Planning

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-wave-planning`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Plans and releases consolidated pick waves.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common wave planning resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. MA-WHO-002 retains 5 T6 memberships; BYJ-WHO-002 retains 5 T6 memberships; S4-WHO-002 retains 5 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-002**: `capability_only`. Manhattan Warehouse Management developer documentation describes WM work release with picking details through OrderJob.New, plus OrderJob.Update priority changes and OrderJob.Cancel cancellation over REST/JSON.
    - Limit: The named Manhattan developer evidence supports adjacent work-release and task-priority capability only; it does not verify consolidated pick-wave planning, wave-release batch files or the generic declared system internal-application file-transfer batch contract. This is not a capability-absence finding; current-release and cross-vendor proof is not inferred.
    - Source: Manhattan Warehouse Management Locus Robotics Developer Documentation: https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/locus-robotics/

  - **Blue Yonder / BYJ-WHO-002**: `unavailable`. No consolidated-wave-planning or wave-release claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-002**: `partial`. SAP EWM Processing of Waves describes assigning warehouse request items, merging waves, creating warehouse orders and tasks, automatic immediate or manual release, repeated release, and transfer of warehouse orders to a downstream subsystem.
    - Limit: The named legacy SAP EWM 9.0 evidence supports product-specific consolidated wave processing and release, but not the generic declared system internal-application file-transfer batch contract, batch file schemas, delivery responses or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Processing of Waves (SAP Library - Wave Management): https://help.sap.com/saphelp_ewm900/helpdata/en/43/0f66909f115737e10000000a11466f/content.htm?no_cache=true

### Yard Management

- Interface: `dea:integration-interface-warehouse-management-system-wms-warehouse-operations-yard-management`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Warehouse Operations sub-system of a Warehouse Management System (WMS): Manages trailers and dock appointments in the yard.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common yard management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. MA-WHO-002 retains 5 T6 memberships; BYJ-WHO-002 retains 5 T6 memberships; S4-WHO-002 retains 5 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Manhattan Associates / MA-WHO-002**: `partial`. The Manhattan Active Yard Management capability brief describes digital yard visibility, optimized trailer selection, synchronized door and trailer assignments, Facility Pass access during appointment times, and check-in that auto-populates transportation details.
    - Limit: The named Manhattan yard-management brief supports product-specific trailer and dock-appointment coordination, but not the generic declared system internal-application REST request-response yard resource, payloads, provider-consumer direction or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Manhattan Active Yard Management Capability Brief: https://www.manh.com/siteassets/content-with-media-row/yard-management_capability-brief-v7.pdf

  - **Blue Yonder / BYJ-WHO-002**: `unavailable`. No yard-trailer or dock-appointment claim is made from the complete Blue Yonder Transportation Procurement read; it addresses carrier procurement, tendering, awards and rates rather than the scoped warehouse operations capability.
    - Limit: No complete first-party Blue Yonder WMS read was saved for this scope; current WMS captures were truncated, redirect-only, loading-only or unavailable and are excluded. The reused complete Transportation Procurement read documents source scope only and supports no WMS capability claim or absence inference for the generic declared system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Transportation Procurement: https://de.blueyonder.com/solutions/transportation-management/transportation-procurement

  - **SAP / S4-WHO-002**: `partial`. SAP Dock Appointment documentation defines planned and executed time slots for a door in a warehouse or yard, tracks transportation-unit docking and undocking, and documents Create Dock Appointment and Cancel Dock Appointment operations with Yard Management service-operation configuration.
    - Limit: The named SAP ESM EWM 7.02 business-object evidence supports product-specific yard dock appointments, but not the generic declared system internal-application REST request-response resource, payloads, provider-consumer direction or idempotency. Current-release behavior and suite-wide or cross-vendor proof is not inferred.
    - Source: Dock Appointment - SAP Documentation: https://help.sap.com/doc/saphelp_ewm900/9.0/en-US/17/b4982fbef411da2b24000f20dac9ef/content.htm?no_cache=true

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://blueyonder.com/customers/penske | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://success.blueyonder.com/s/article/Not-able-to-release-a-wave-in-WMS-even-when-shows-as-released?language=en_US | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |
| https://help.sap.com/saphelp_ewm900/helpdata/en/5a/6602416225f023e10000000a155106/content.htm?no_cache=true | not_selected | The complete first-party candidate was captured during discovery but was not needed for the selected scoped claims; this unused read supports no additional claim or absence inference. |
| https://help.sap.com/docs/SAP_YARD_LOGISTICS/6b743a3f2b1a4cf3a2b8941d22a4b5c2/85234eb85d2a48c7b4c364d14450193b.html | loading_only | The saved first-party candidate contains only a loading shell rather than a complete document body; it supports no claim or absence inference. |
| https://help.sap.com/doc/8e037010246e4fb3bf6eee143181b58a/2.0/en-US/MG_YL_200.pdf | truncated | The saved first-party candidate contains a Content truncated marker and supports no claim or absence inference. |

## Source appendix

- https://developer.manh.com/docs/reference/app/mawm/automation-and-robotics/locus-robotics/
- https://de.blueyonder.com/solutions/transportation-management/transportation-procurement
- https://help.sap.com/saphelp_ewm900/helpdata/en/43/0f66909f115737e10000000a11466f/content.htm?no_cache=true
- https://www.manh.com/siteassets/content-with-media-row/yard-management_capability-brief-v7.pdf
- https://help.sap.com/doc/saphelp_ewm900/9.0/en-US/17/b4982fbef411da2b24000f20dac9ef/content.htm?no_cache=true

## Coverage and handoff

Coverage becomes 348 reviewed / 279 unreviewed / 1044 vendor-source rows. T6 is 56/56 reviewed. Authorized T6 scope is complete. Do not start batch 57 or T7. 3 shared identifiers retain their exact preflight memberships (membership sizes [5]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
