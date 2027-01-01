# CR-024 Tranche 6 batch 49 findings: T6 supply chain and manufacturing batch 49

Review date: 2026-12-31. Scope: Tranche 6 batch 49: bom handover, compliance label printing, dispatch scheduling, downtime tracking, genealogy and traceability, nonconformance and capa.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 12 partial / 5 capability_only / 0 contradictory / 0 unsupported / 1 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- OC-MEX-008, RKT-MEX-008 and DSL-MEX-008 retain three T6 memberships across Downtime Tracking, OEE Metrics and Operator Instruction. Batch 49 reviews only Downtime Tracking; collision review remains open for batch 50. No identifier was rewritten and maintainer/owner review remains required.
- First-party evidence is product- and page-specific. Siemens Opcenter Specification and OEE, Rockwell FactoryTalk Metrics and the dated 2015 Quality Management announcement, and DELMIA product pages or customer examples do not establish suite-wide, current-release or generic declared-system contracts.
- The review date remains 2026-12-31; the new saved first-party reads were retrieved in full on 2027-01-01. The unused DELMIA documentation index and duplicate Production capture support no additional claim, and exclusions imply no capability absence.

## Record assessments

### BOM Handover

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-bom-handover`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Hand over engineering BOM to production BOM.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common bom handover resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 2 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-006**: `capability_only`. Opcenter Execution Discrete describes extensive and variable bills of materials and bills of process, numerous work orders and dependencies, and change-order interconnections.
    - Limit: The named Opcenter Execution Discrete evidence describes BOM complexity and change management, not an engineering-BOM to production-BOM handover resource, payload or REST request-response contract for the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Discrete: https://www.siemens.com/en-us/products/opcenter/execution/discrete/

  - **Rockwell Automation / RKT-MEX-006**: `capability_only`. FactoryTalk ProductionCentre describes ERP-integrated production orders, raw-material inventory comparison, and material tracking from receipt through WIP to finished goods.
    - Limit: The named Rockwell evidence supports adjacent order and material management only; it does not verify an engineering-BOM to production-BOM handover or the generic declared system REST request-response boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacture at full throttle: https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf

  - **Dassault Systemes / DSL-MEX-006**: `partial`. DELMIA Apriso describes closed-loop PLM synchronization that translates product design intent into manufacturing execution, and a Thales example synchronizing BOMs and routing logic across global operations.
    - Limit: The named DELMIA evidence includes a customer example and design-to-execution synchronization, but does not verify a general engineering-BOM handover schema, REST resources or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Apriso: https://www.3ds.com/products/delmia/apriso

### Compliance Label Printing

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-compliance-label-printing`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Print compliance labels for units.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common compliance label printing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-010**: `partial`. Opcenter Specification automatically generates compliant labels and documentation by rolling up BOM and specification data for ingredients, allergens, claims and other required details.
    - Limit: The named Opcenter Specification evidence supports compliant label generation, not unit-level compliance label printing, printer responses or the generic declared system REST request-response contract; product-scope differences remain. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Specification: https://www.siemens.com/en-us/products/opcenter/research-development-laboratory/specification/

  - **Rockwell Automation / RKT-MEX-010**: `unavailable`. No compliance-label printing claim is made from the complete FactoryTalk ProductionCentre read; it describes work-order management, ERP integration and quality management without a scoped label-printing contract.
    - Limit: The complete named Rockwell read does not establish compliance label generation, unit printing, printer responses or the generic declared system REST request-response boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: FactoryTalk ProductionCentre | FactoryTalk | US: https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/mes/productioncentre.html

  - **Dassault Systemes / DSL-MEX-010**: `capability_only`. DELMIA Apriso Report Builder describes user-created labels and layouts, with immediate PDF access or printed documentation.
    - Limit: The named DELMIA evidence supports generic report labels and printing, not compliance-specific unit labels, printer responses or the generic declared system REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Analytics & Reporting: https://www.3ds.com/products/delmia/apriso/analytics-reporting

### Dispatch Scheduling

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-dispatch-scheduling`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Execute dispatch scheduling to work centers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common dispatch scheduling resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-002**: `capability_only`. Opcenter Execution tracks production and material movement, including transfers between and within work centers.
    - Limit: The named Siemens evidence supports production tracking and material transfers only; it does not verify dispatch scheduling resources, work-center assignment responses or the generic declared system REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution: https://www.siemens.com/en-us/products/opcenter/execution/

  - **Rockwell Automation / RKT-MEX-002**: `partial`. FactoryTalk ProductionCentre integrates with ERP to schedule and execute production orders, compares orders with raw-material inventory and raises alerts for schedule disruptions.
    - Limit: The named Rockwell evidence supports production-order scheduling and execution, but not dispatch-to-work-center resources, assignment payloads or the generic declared system REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacture at full throttle: https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf

  - **Dassault Systemes / DSL-MEX-002**: `partial`. DELMIA Apriso Production describes executing production orders, managing shop-floor resources and schedules, and adjusting sequences and timelines in real time.
    - Limit: The named DELMIA evidence supports production-order execution and schedule adjustment, not a dispatch-scheduling REST resource, work-center response schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production: https://www.3ds.com/products/delmia/apriso/production

### Downtime Tracking

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-downtime-tracking`.
- Declared boundary: `event-stream` / `internal-analyst` / `streaming`; Declared consumer class internal-analyst; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Tracks asset downtime and reasons for loss.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common downtime tracking resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 partial, 1 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. OC-MEX-008 retains 3 T6 memberships; RKT-MEX-008 retains 3 T6 memberships; DSL-MEX-008 retains 3 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-008**: `partial`. Opcenter Execution Foundation OEE describes machine-status monitoring, reason trees, process-data archiving, messaging, alarms and downtime management.
    - Limit: The named Siemens OEE evidence supports downtime analysis and management, but not a streaming downtime-event schema, reason-code payload or the generic declared system event-stream boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Foundation OEE: https://plm.sw.siemens.com/en-US/opcenter/execution/foundation-oee/

  - **Rockwell Automation / RKT-MEX-008**: `partial`. FactoryTalk Metrics describes plant-equipment data collection and analysis that uncovers and quantifies actual causes of downtime and loss.
    - Limit: The named FactoryTalk Metrics evidence is product-specific and supports downtime and loss analysis, not ProductionCentre event delivery, a streaming reason schema or the generic declared system event-stream boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: FactoryTalk Metrics  | FactoryTalk | US: https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/metrics.html

  - **Dassault Systemes / DSL-MEX-008**: `capability_only`. DELMIA Apriso Maintenance describes decreasing downtime, responding to unplanned down-time and tracking actual time and labor per maintenance work order.
    - Limit: The named DELMIA evidence supports maintenance response and work-order time tracking, not asset downtime-reason streaming, event payloads or the generic declared system event-stream boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Maintenance: https://www.3ds.com/products/delmia/apriso/maintenance

### Genealogy & Traceability

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-genealogy-traceability`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Record genealogy and traceability data.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common genealogy and traceability resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-007**: `partial`. Opcenter Execution enables forward and backward traceability of components and their use within each end product, alongside production and disposition tracking.
    - Limit: The named Siemens evidence supports genealogy and traceability capability, but not genealogy-record REST resources, payload schemas or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution: https://www.siemens.com/en-us/products/opcenter/execution/

  - **Rockwell Automation / RKT-MEX-007**: `partial`. Rockwell Automation describes FactoryTalk MES capabilities from product tracking and genealogy through maintenance management and document control.
    - Limit: The named Rockwell overview supports product genealogy only at capability level; it does not verify genealogy-record REST resources, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: How to Get Started with MES  | FactoryTalk | US: https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/mes/mes-get-started.html

  - **Dassault Systemes / DSL-MEX-007**: `partial`. DELMIA Apriso Production describes component traceability and track-and-trace genealogy of people, equipment, processes and materials throughout the production cycle.
    - Limit: The named DELMIA evidence supports genealogy capability, but not genealogy-record REST resources, payload schemas or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production: https://www.3ds.com/products/delmia/apriso/production

### Nonconformance & CAPA

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-nonconformance-capa`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Process nonconformance and CAPA records.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common nonconformance and capa resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-005**: `partial`. Opcenter Execution Discrete describes non-conformance and exception management, root-cause analysis and protocols for corrective action after inspection deviations.
    - Limit: The named Siemens evidence supports non-conformance workflow capability, but not a combined nonconformance/CAPA REST resource, record schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Discrete: https://www.siemens.com/en-us/products/opcenter/execution/discrete/

  - **Rockwell Automation / RKT-MEX-005**: `partial`. The FactoryTalk ProductionCentre Quality Management app describes exchanging quality data to identify nonconformance and configurable escalation into corrective action plans.
    - Limit: The named Rockwell evidence is a dated 2015 announcement for a specific Quality Management app; it does not verify current-release behavior, a combined nonconformance/CAPA REST resource or the generic declared system request-response contract. Suite-wide and cross-vendor proof is not inferred.
    - Source: Rockwell Automation Releases Out-of-Box Quality-Management Application Connecting Plant-Floor and Business Quality Systems | Rockwell Automation | IL: https://www.rockwellautomation.com/en-il/company/news/press-releases/Rockwell-Automation-Releases-Out-of-Box-Quality-Management-Application-Connecting-Plant-Floor-and-Business-Quality-Systems.html

  - **Dassault Systemes / DSL-MEX-005**: `partial`. DELMIA Apriso Quality Control describes configurable formal issue management such as 8D or CAPA, including corrective-action steps, personnel involvement, approvals and root-cause identification.
    - Limit: The named DELMIA evidence supports issue-management and CAPA workflow capability, but not a combined nonconformance/CAPA REST resource, record schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Quality Control: https://www.3ds.com/products/delmia/apriso/quality-control

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.3ds.com/support/documentation/delmia-apriso-2026-documentation | out_of_scope | The complete official DELMIA Apriso 2026 documentation index was captured during discovery and lists guide titles, but it is not needed for the selected scoped claims and supports no additional claim or absence inference. |
| https://www.3ds.com/products-services/delmia/products/delmia-apriso/production/dispatching-board/ | duplicate | The saved dispatching-board URL returned the same complete Production page body as dassault_production; it is a duplicate capture and supports no separate claim or absence inference. |

## Source appendix

- https://www.siemens.com/en-us/products/opcenter/execution/discrete/
- https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf
- https://www.3ds.com/products/delmia/apriso
- https://www.siemens.com/en-us/products/opcenter/research-development-laboratory/specification/
- https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/mes/productioncentre.html
- https://www.3ds.com/products/delmia/apriso/analytics-reporting
- https://www.siemens.com/en-us/products/opcenter/execution/
- https://www.3ds.com/products/delmia/apriso/production
- https://plm.sw.siemens.com/en-US/opcenter/execution/foundation-oee/
- https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/metrics.html
- https://www.3ds.com/products/delmia/apriso/maintenance
- https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/mes/mes-get-started.html
- https://www.rockwellautomation.com/en-il/company/news/press-releases/Rockwell-Automation-Releases-Out-of-Box-Quality-Management-Application-Connecting-Plant-Floor-and-Business-Quality-Systems.html
- https://www.3ds.com/products/delmia/apriso/quality-control

## Coverage and handoff

Coverage becomes 310 reviewed / 317 unreviewed / 930 vendor-source rows. T6 is 18/56 reviewed. Batch 50 should review the next 6 T6 records (oee metrics, operator instruction, process order recipe, quality inspection, spc control chart, work order release) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [3]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
