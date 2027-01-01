# CR-024 Tranche 6 batch 50 findings: T6 supply chain and manufacturing batch 50

Review date: 2026-12-31. Scope: Tranche 6 batch 50: oee metrics, operator instruction, process order recipe, quality inspection, spc control chart, work order release.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 56 pinned T6 interfaces, 168 external-reference rows and 123 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 9 partial / 8 capability_only / 0 contradictory / 0 unsupported / 1 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- OC-MEX-008, RKT-MEX-008 and DSL-MEX-008 retain three T6 memberships across Downtime Tracking, OEE Metrics and Operator Instruction. Batch 50 reviews the remaining two records and completes the batch-level collision review; no identifier was rewritten and maintainer/owner review remains required.
- First-party evidence is product- and page-specific. The saved Rockwell FactoryTalk Metrics page states that the product will be discontinued and unavailable after September 2028 and recommends migration to PLEX MES; no current-release or generic declared-system contract is inferred.
- The review date remains 2026-12-31. This batch reuses complete saved first-party reads retrieved in full on 2027-01-01 and adds exact phrase checks for the new scoped claims. No excluded or duplicate capture supports a claim, and evidence limitations imply no capability absence.

## Record assessments

### OEE Metrics

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-oee-metrics`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Calculate OEE metrics.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common oee metrics resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. OC-MEX-008 retains 3 T6 memberships; RKT-MEX-008 retains 3 T6 memberships; DSL-MEX-008 retains 3 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-008**: `partial`. Opcenter Execution Foundation OEE monitors machine availability, performance and rejection rate, calculates OEE, and makes the information visible to stakeholders.
    - Limit: The named Siemens OEE evidence supports OEE calculation and visibility, but not an OEE-metrics REST resource, response schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Foundation OEE: https://plm.sw.siemens.com/en-US/opcenter/execution/foundation-oee/

  - **Rockwell Automation / RKT-MEX-008**: `partial`. FactoryTalk Metrics reports on OEE using real plant-floor activity and also analyzes causes of downtime and loss.
    - Limit: The named FactoryTalk Metrics evidence is product-specific and states that it will be discontinued and unavailable after September 2028, with migration to PLEX MES recommended. It does not verify a current-release OEE REST resource, response schema or the generic declared system request-response contract. Suite-wide and cross-vendor proof is not inferred.
    - Source: FactoryTalk Metrics  | FactoryTalk | US: https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/metrics.html

  - **Dassault Systemes / DSL-MEX-008**: `partial`. DELMIA Apriso Machine Intelligence Pack describes pre-configured equipment analytics, reports, dashboards and more than 70 indicators including OEE and cycle-time performance.
    - Limit: The named DELMIA evidence supports OEE reporting and analytics capability, but not an OEE-metrics REST resource, payload schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Analytics & Reporting: https://www.3ds.com/products/delmia/apriso/analytics-reporting

### Operator Instruction

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-operator-instruction`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Delivers work instructions to operators at stations.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common operator instruction resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 2 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. OC-MEX-008 retains 3 T6 memberships; RKT-MEX-008 retains 3 T6 memberships; DSL-MEX-008 retains 3 T6 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-008**: `capability_only`. Opcenter Execution Discrete describes manual workflow, skilled-labor management, human-machine collaborative processes, and augmented-reality and virtual-reality tools.
    - Limit: The named Siemens evidence supports adjacent operator-support capabilities only; it does not verify station-specific work-instruction delivery, an instruction REST resource, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Discrete: https://www.siemens.com/en-us/products/opcenter/execution/discrete/

  - **Rockwell Automation / RKT-MEX-008**: `capability_only`. FactoryTalk ProductionCentre Resource Management describes guiding operators and tracking their current and completed tasks.
    - Limit: The named Rockwell evidence supports operator guidance and task tracking only; it does not verify station-specific work-instruction delivery, an instruction REST resource, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacture at full throttle: https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf

  - **Dassault Systemes / DSL-MEX-008**: `partial`. DELMIA Apriso Production gives operators immediate access from manufacturing jobs to up-to-date work instructions, tooling, equipment, MBOM components and quality-data specifications in one console.
    - Limit: The named DELMIA evidence supports work-instruction access in a specific Complex Assembly operator role, but not station-delivery REST resources, instruction payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production: https://www.3ds.com/products/delmia/apriso/production

### Process Order Recipe

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-process-order-recipe`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Manage process order recipes and parameters.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common process order recipe resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 2 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-009**: `capability_only`. Opcenter Specification describes a central repository for materials, formulas and research data, and automatic creation of internal process instructions.
    - Limit: The named Siemens evidence supports formula and process-instruction management only; it does not verify process-order recipe and parameter resources, payloads or the generic declared system request-response contract. Product-scope differences remain, and suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Specification: https://www.siemens.com/en-us/products/opcenter/research-development-laboratory/specification/

  - **Rockwell Automation / RKT-MEX-009**: `partial`. FactoryTalk ProductionCentre Recipe Management describes recipe creation and download, golden-copy generation, machine and parameter mapping, processing reports, and analysis of contextualized process parameters.
    - Limit: The named Rockwell evidence supports recipe and parameter management capability, but not process-order recipe REST resources, request or response schemas or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacture at full throttle: https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf

  - **Dassault Systemes / DSL-MEX-009**: `capability_only`. DELMIA Apriso Production describes defining manufacturing processes and managing production-order execution with available shop-floor resources.
    - Limit: The named DELMIA evidence supports adjacent process definition and production-order execution only; it does not verify process-order recipe and parameter management, REST resources, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production: https://www.3ds.com/products/delmia/apriso/production

### Quality Inspection

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-quality-inspection`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Record quality inspection results.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common quality inspection resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 partial; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-003**: `partial`. Opcenter Execution Discrete describes capturing and addressing deviations detected during inspections, with exception management, root-cause analysis and corrective-action protocols.
    - Limit: The named Siemens evidence supports inspection-deviation handling, but not a quality-inspection result REST resource, result schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Discrete: https://www.siemens.com/en-us/products/opcenter/execution/discrete/

  - **Rockwell Automation / RKT-MEX-003**: `partial`. FactoryTalk ProductionCentre Quality Management describes raw-material, inline and visual quality-inspection processes, test definitions, sampling, live data integration and nonconformance capture.
    - Limit: The named Rockwell evidence supports quality-inspection capability, but not an inspection-result REST resource, result payload schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacture at full throttle: https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf

  - **Dassault Systemes / DSL-MEX-003**: `partial`. DELMIA Apriso Quality Control describes planning inspections, executing tests, managing defects and tracking product quality in real time.
    - Limit: The named DELMIA evidence supports inspection execution and quality tracking, but not an inspection-result REST resource, result payload schema or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Quality Control: https://www.3ds.com/products/delmia/apriso/quality-control

### SPC Control Chart

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-spc-control-chart`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Evaluate SPC control charts and signals.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common spc control chart resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 partial, 1 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-004**: `unavailable`. No SPC control-chart claim is made from the complete Opcenter Execution Foundation OEE read; it describes OEE data, machine monitoring, KPI calculation and downtime analysis without a scoped SPC chart-and-signal contract.
    - Limit: The complete named Siemens read does not establish SPC control-chart evaluation, signal payloads or the generic declared system request-response boundary. This is an evidence limitation, not capability absence; suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Foundation OEE: https://plm.sw.siemens.com/en-US/opcenter/execution/foundation-oee/

  - **Rockwell Automation / RKT-MEX-004**: `capability_only`. FactoryTalk ProductionCentre Quality Management includes process-control rule definition and live data integration alongside inspection and nonconformance processes.
    - Limit: The named Rockwell evidence supports adjacent process-control rules only; it does not verify Statistical Process Control charts, signal evaluation, REST resources, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacture at full throttle: https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf

  - **Dassault Systemes / DSL-MEX-004**: `partial`. DELMIA Apriso Quality Control provides Statistical Process Control and describes control charts, capability analysis and sampling plans for monitoring process stability and variation.
    - Limit: The named DELMIA evidence supports SPC and control-chart capability, but not chart-evaluation REST resources, signal schemas or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Quality Control: https://www.3ds.com/products/delmia/apriso/quality-control

### Work Order Release

- Interface: `dea:integration-interface-manufacturing-execution-system-mes-manufacturing-execution-work-order-release`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Manufacturing Execution sub-system of a Manufacturing Execution System (MES): Create and release work orders to floor.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common work order release resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 capability_only; 3 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique in the 56-record T6 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Siemens / OC-MEX-001**: `capability_only`. Opcenter Execution Discrete describes numerous work orders and dependencies, production tracking, and change management across engineering or production change orders and affected work orders.
    - Limit: The named Siemens evidence supports work-order and change management only; it does not verify work-order creation and release to the floor, release REST resources, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Opcenter Execution Discrete: https://www.siemens.com/en-us/products/opcenter/execution/discrete/

  - **Rockwell Automation / RKT-MEX-001**: `capability_only`. FactoryTalk ProductionCentre describes work-order management and ERP integration.
    - Limit: The named Rockwell evidence supports work-order management only; it does not verify creation and release to the floor, release REST resources, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: FactoryTalk ProductionCentre | FactoryTalk | US: https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/mes/productioncentre.html

  - **Dassault Systemes / DSL-MEX-001**: `capability_only`. DELMIA Apriso Production describes executing production orders and monitoring and managing production orders and operations executed by available shop-floor resources.
    - Limit: The named DELMIA evidence supports production-order execution only; it does not verify work-order creation and release to the floor, release REST resources, payloads or the generic declared system request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production: https://www.3ds.com/products/delmia/apriso/production

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://plm.sw.siemens.com/en-US/opcenter/execution/foundation-oee/
- https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/metrics.html
- https://www.3ds.com/products/delmia/apriso/analytics-reporting
- https://www.siemens.com/en-us/products/opcenter/execution/discrete/
- https://literature.rockwellautomation.com/idc/groups/literature/documents/sp/auto-sp068_-en-p.pdf
- https://www.3ds.com/products/delmia/apriso/production
- https://www.siemens.com/en-us/products/opcenter/research-development-laboratory/specification/
- https://www.3ds.com/products/delmia/apriso/quality-control
- https://www.rockwellautomation.com/en-us/products/software/factorytalk/operationsuite/mes/productioncentre.html

## Coverage and handoff

Coverage becomes 316 reviewed / 311 unreviewed / 948 vendor-source rows. T6 is 24/56 reviewed. Batch 51 should review the next 6 T6 records (bill of lading automation, carrier data normalization, customs status, eta sharing, exception alerting, shipment delay prediction) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [3]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
