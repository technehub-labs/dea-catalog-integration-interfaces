# CR-024 Tranche 5 batch 40 findings: ERP MRP, production order, scheduling and shop-floor boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 40: MRP finished goods, order confirmation, process and production orders, production scheduling, and shop-floor data collection.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 16 partial / 2 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Production Scheduling Board and Shop Floor Data Collection preserve the exact three-record membership of S4-PP-012, OFU-PP-012 and D3-PP-012 across those two boundaries and WIP Variance Calculation. WIP Variance Calculation remains in batch 41; no identifier was rewritten and maintainer/owner review remains required.
- Oracle general supply planning is capability_only for MRP Finished Goods because the complete read does not address an MRP run for finished goods and assemblies. Oracle integrated work-order management is capability_only for Production Order because the complete read does not address the declared create-and-release operations. No absence is inferred from excluded reads.
- The SAP confirmation read also supports the shop-floor time-ticket row, and the Microsoft production-process overview supports both Process Order and Production Order. Each reused claim is separately qualified and the source phrases are validated. A repeated network-failure retry had the same URL as an excluded read and was archived without double-counting it.

## Record assessments

### MRP Finished Goods

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-mrp-finished-goods`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located mrp finished goods evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Run MRP for finished goods and assemblies.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped mrp finished goods capability through named product, API, suite or application evidence. No common file-transfer batch contract is established. Common mrp finished goods identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped mrp finished goods capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-005**: `partial`. SAP describes MRP execution parameters, regenerative planning of MRP-relevant materials, and internal creation of planned orders.
    - Limit: The MRP parameter article does not establish a finished-goods and assembly-specific run scope, the declared internal-application file-transfer batch direction, or a common file manifest. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: MRP execution parameters: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/mrp-execution-parameters/ba-p/13147977

  - **Oracle / OFU-PP-005**: `capability_only`. Oracle describes supply planning, production scheduling, backlog management, and constrained planning across its Supply Chain Planning application areas.
    - Limit: The complete suite-level read addresses general supply and production planning rather than an MRP run for finished goods and assemblies, so it does not verify the declared boundary capability. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Supply Chain Planning software | Oracle: https://www.oracle.com/scm/supply-chain-planning/supply-planning/

  - **Microsoft / D3-PP-005**: `partial`. Microsoft describes master planning that creates planned production orders and explodes active BOM levels to determine and cover material requirements.
    - Limit: The Planning Optimization documentation does not establish the declared internal-application file-transfer batch direction or a common MRP file and error contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production planning - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/production-planning

### Order Confirmation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-order-confirmation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located order confirmation evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Perform material backflush on confirmation; Record production order confirmations.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped order confirmation capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common order confirmation identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped order confirmation capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-003**: `partial`. SAP describes production and process-order confirmation, including processing status, machine and labour time tickets, and automatic backflush posting.
    - Limit: The named Best Practices confirmation procedure does not establish the declared internal-application REST request-response direction or a common confirmation payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Confirm Production incl. Component Backflush | SAP Help Portal: https://help.sap.com/docs/s4hana-cloud-best-practices/batch-derivation-consumer-products-77g-my/confirm-production-incl-component-backflush

  - **Oracle / OFU-PP-003**: `partial`. Oracle describes operation-completion reporting and automatic material backflush through work-order operation transaction REST APIs and FBDI.
    - Limit: The 24D demo addresses named REST and file-based mechanisms but does not establish one declared internal-application REST direction or common confirmation schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Readiness Demos Transcripts: https://docs.oracle.com/en/cloud/saas/readiness/common/rrdem/backflush-lot-and-serial-controlled-materials-during-operation-completion-using-a-rest-api-and-file-based-data-import.html

  - **Microsoft / D3-PP-003**: `partial`. Microsoft describes reporting production orders as finished, updating inventory, and optionally back-flushing raw-material and time consumption.
    - Limit: The Dynamics 365 reporting documentation does not establish the declared internal-application REST request-response direction or common confirmation resources. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Report production orders as finished - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/report-production-orders-as-finished

### Process Order

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-process-order`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located process order evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Process manufacturing orders for process industries.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped process order capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common process order identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped process order capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-010**: `partial`. SAP describes creating and automatically releasing process orders and converting planned orders to process orders in process manufacturing.
    - Limit: The named S/4HANA Best Practices procedure does not establish the declared internal-application REST direction or common process-order payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create Process Order | SAP Help Portal: https://help.sap.com/docs/s4hana-cloud-best-practices/make-to-stock-with-co-and-by-products-process-manufacturing-3l7-br/create-process-order

  - **Oracle / OFU-PP-010**: `partial`. Oracle describes process-manufacturing work-order execution, operation actions, progress tracking, material issues, and output reporting at workstations.
    - Limit: The 25B workstation evidence does not establish the declared internal-application REST request-response resources or a common process-order contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Manufacturing 25B What's New: https://docs.oracle.com/en/cloud/saas/readiness/scm/25b/mfg25b/25B-mfg-wn-f36796.htm

  - **Microsoft / D3-PP-010**: `partial`. Microsoft describes batch orders for process industries, formula-based conversion, co-products and by-products, and their production life cycle.
    - Limit: The Dynamics 365 production-process overview does not establish the declared internal-application REST direction or common process-order schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production process overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview

### Production Order

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-production-order`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located production order evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Create production order; Release production order for execution.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped production order capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common production order identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped production order capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-001**: `partial`. SAP describes creating production orders, converting planned orders, and automatically releasing the order so production can start.
    - Limit: The named Best Practices procedure does not establish the declared internal-application REST request-response direction or common production-order resources. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create and Release Production Order | SAP Help Portal: https://help.sap.com/docs/s4hana-cloud-best-practices/quality-management-in-discrete-manufacturing-consumer-products-5hk-ch/create-and-release-production-order

  - **Oracle / OFU-PP-001**: `capability_only`. Oracle describes integrated work orders and resource management across discrete, process, mixed-mode, and other production modes.
    - Limit: The complete product read addresses integrated work-order execution generally, not the declared create-and-release operations, so it does not verify that specific boundary capability. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacturing | Oracle Corporation: https://www.oracle.com/scm/manufacturing/

  - **Microsoft / D3-PP-001**: `partial`. Microsoft describes manual or planning-driven creation of production orders and their release after scheduling and material-availability checks.
    - Limit: The production-life-cycle overview does not establish the declared internal-application REST direction or common create-and-release payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production process overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview

### Production Scheduling Board

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-production-scheduling-board`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located production scheduling board evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Visualizes and dispatches production schedules to the floor.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped production scheduling board capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common production scheduling board identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped production scheduling board capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation); OFU-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation); D3-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-012**: `partial`. SAP describes the Capacity Scheduling Table for assigning orders and operations to available capacity timeslots and dispatching selected orders.
    - Limit: The named Fiori procedure does not establish the declared internal-application REST request-response direction or a common scheduling-board contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Production Scheduling | SAP Help Portal: https://help.sap.com/docs/s4hana-cloud-best-practices/produce-and-sell-standard-products-inventory-management-54u-it/production-scheduling

  - **Oracle / OFU-PP-012**: `partial`. Oracle describes a production-scheduling Dispatch List, schedule refinement, release to the production floor, and REST services for schedule setup.
    - Limit: The 2022 solution brief identifies named capabilities and REST setup services but does not establish the declared internal-application direction or common board payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Supply Planning - Production Scheduling: https://www.oracle.com/a/ocom/docs/applications/scm/scm-sp-prod-scheduling-solution-brief.pdf

  - **Microsoft / D3-PP-012**: `partial`. Microsoft describes a graphical Kanban schedule board for viewing, scheduling, rescheduling, and optimizing lean-manufacturing jobs.
    - Limit: The lean Kanban board evidence does not establish a generic production-dispatch boundary or the declared internal-application REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Visual scheduling for lean manufacturing - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/visual-scheduling-lean-manufacturing

### Shop Floor Data Collection

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-shop-floor-data-collection`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located shop floor data collection evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Collects machine and terminal events from the shop floor.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped shop floor data collection capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common shop floor data collection identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped shop floor data collection capability. None verifies one generic declared internal-machine rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation); OFU-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation); D3-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-012**: `partial`. SAP describes time-ticket confirmation that records default or actual machine and labour usage and documents order, operation, phase, and capacity status.
    - Limit: The human confirmation procedure does not establish automatic internal-machine event collection, the declared REST direction, or a common shop-floor payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Confirm Production incl. Component Backflush | SAP Help Portal: https://help.sap.com/docs/s4hana-cloud-best-practices/batch-derivation-consumer-products-77g-my/confirm-production-incl-component-backflush

  - **Oracle / OFU-PP-012**: `partial`. Oracle describes automated data collection from connected-equipment sensors and industrial-protocol equipment events for production inspection results.
    - Limit: The 25B inspection-specific evidence is limited to named sensor and Quantity Report scenarios and does not establish the declared generic internal-machine REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Manufacturing 25B What's New: https://docs.oracle.com/en/cloud/saas/readiness/scm/25b/mfg25b/25B-mfg-wn-f36797.htm

  - **Microsoft / D3-PP-012**: `partial`. Microsoft describes shop-floor devices where workers and machine operators register job starts, completions, feedback, breaks, and indirect activities.
    - Limit: The production-floor execution interface evidence is operator-driven and does not establish the declared internal-machine REST direction or common event schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Configure the production floor execution interface - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-floor-execution-configure

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/s4hana-cloud-best-practices/from-planning-to-fulfillment-consumer-products-6aa-fi/confirm-production-order-and-post-goods-receipt | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://docs.oracle.com/en/cloud/saas/readiness/scm/25d/mfg25d/25D-mfg-wn-f39704.htm | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/d35113ee62644d3abee1aaec148291d9/0a4262096d2e43258df27c594bdd1468.html | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fasrp/op-workorders-post.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tasks/create-production-order | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fasrp/api-manufacturing-process-work-orders.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fapsu/using-production-scheduling.pdf | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/faumm/manage-work-orders.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/readiness/scm/25c/mfg25c/25C-mfg-wn-f38026.htm | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/9c4986bda35f4840ae438960ffbef64d/a5857a4bbf864b5a99d69a767eb91540.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/readiness/scm/26c/mfg26c/26C-mfg-wn-f44513.htm | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/quality-management-in-discrete-and-process-manufacturing-1e1-pt/confirm-production-operations | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://docs.oracle.com/en/cloud/saas/readiness/common/rrdem/collect-operational-data-when-executing-production-at-a-workstation.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/readiness/common/rrdem/redwood-create-and-edit-work-orders-using-a-new-user-experience.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/readiness/common/rrdem/execute-process-manufacturing-work-orders-at-workstations.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-only-record-production-times/ba-p/13339530 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/engineer-products-and-systems-project-with-production-6gd-br/confirm-assembly-activities?locale=en-US&state=PRODUCTION&version=2608 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fammi/execute-work-orders.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/readiness/scm/25c/mfg25c/25C-mfg-wn-f38029.htm | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/planning-and-production-in-other-plant-consumer-products-7dn-jp/confirm-production-order-incl-component-backflush | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/make-to-stock-production-discrete-manufacturing-bj5-sa/final-confirmation-of-production-operations-for-final-assembly | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faumm/manage-work-orders.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/how-you-manage-work-orders.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |

## Source appendix

- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/mrp-execution-parameters/ba-p/13147977
- https://www.oracle.com/scm/supply-chain-planning/supply-planning/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/production-planning
- https://help.sap.com/docs/s4hana-cloud-best-practices/batch-derivation-consumer-products-77g-my/confirm-production-incl-component-backflush
- https://docs.oracle.com/en/cloud/saas/readiness/common/rrdem/backflush-lot-and-serial-controlled-materials-during-operation-completion-using-a-rest-api-and-file-based-data-import.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/report-production-orders-as-finished
- https://help.sap.com/docs/s4hana-cloud-best-practices/make-to-stock-with-co-and-by-products-process-manufacturing-3l7-br/create-process-order
- https://docs.oracle.com/en/cloud/saas/readiness/scm/25b/mfg25b/25B-mfg-wn-f36796.htm
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview
- https://help.sap.com/docs/s4hana-cloud-best-practices/quality-management-in-discrete-manufacturing-consumer-products-5hk-ch/create-and-release-production-order
- https://www.oracle.com/scm/manufacturing/
- https://help.sap.com/docs/s4hana-cloud-best-practices/produce-and-sell-standard-products-inventory-management-54u-it/production-scheduling
- https://www.oracle.com/a/ocom/docs/applications/scm/scm-sp-prod-scheduling-solution-brief.pdf
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/visual-scheduling-lean-manufacturing
- https://docs.oracle.com/en/cloud/saas/readiness/scm/25b/mfg25b/25B-mfg-wn-f36797.htm
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-floor-execution-configure

## Coverage and handoff

Coverage becomes 260 reviewed / 367 unreviewed / 780 vendor-source rows. T5 is 66/98 reviewed; enterprise-resource-planning-erp-system 66/98. Batch 41 should review the next 6 T5 records (wip and variance calculation, milestone billing, project collaboration, project cost planning, project definition, project portfolio reporting) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [3]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
