# CR-024 Tranche 5 batch 39 findings: ERP supplier, vendor, batch, BOM, capacity and demand boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 39: supplier evaluation, vendor master data, batch and serial determination, BOM management, capacity planning, and demand planning.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 16 partial / 2 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Supplier Evaluation completes the exact four-record membership review for S4-MM-002, OFU-MM-002 and D3-MM-002 across Purchase Order, Purchase Requisition, RFQ & Sourcing and Supplier Evaluation. The identifiers were not rewritten; maintainer/owner review remains required.
- Oracle batch/serial genealogy and Oracle PLM BOM management are capability_only because the complete reads address tracing and management respectively, not the declared determination and explosion capabilities. No absence is inferred from excluded reads.

## Record assessments

### Supplier Evaluation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-supplier-evaluation`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located supplier evaluation evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Scores suppliers on delivery, quality and price performance.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped supplier evaluation capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common supplier evaluation identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped supplier evaluation capability. None verifies one generic declared internal-analyst rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-MM-002 has 4 T5 records (materials-management-purchase-order, materials-management-purchase-requisition, materials-management-rfq-sourcing, materials-management-supplier-evaluation); OFU-MM-002 has 4 T5 records (materials-management-purchase-order, materials-management-purchase-requisition, materials-management-rfq-sourcing, materials-management-supplier-evaluation); D3-MM-002 has 4 T5 records (materials-management-purchase-order, materials-management-purchase-requisition, materials-management-rfq-sourcing, materials-management-supplier-evaluation). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-002**: `partial`. SAP describes supplier evaluation by quantity and price, including delivered-quantity variance and supplier scores based on purchase-order and invoice amounts.
    - Limit: The named S/4HANA analytics apps do not establish the declared internal-analyst REST request-response direction or a common supplier-scoring schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP S/4HANA - Purchasing Analytics for Supplier Evaluation: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-purchasing-analytics-for-supplier-evaluation/ba-p/13453881

  - **Oracle / OFU-MM-002**: `partial`. Oracle describes tracking and improving supplier performance through scorecards, evaluations and incentives.
    - Limit: The suite-level supplier-performance evidence does not establish the declared internal-analyst REST resources, scoring inputs or response contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

  - **Microsoft / D3-MM-002**: `partial`. Microsoft describes supplier delivery-performance ranking and risk assessment, including on-time in-full ratings for vendors and product rankings.
    - Limit: The release-specific supply-risk workspace and Power BI evidence does not establish the declared internal-analyst REST direction or a common evaluation contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Supply risk assessment overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/supply-risk-assessment-overview

### Vendor Master Data

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-vendor-master-data`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located vendor master data evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Maintain vendor master records.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped vendor master data capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common vendor master data identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped vendor master data capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-007**: `partial`. SAP describes maintaining Business Partner, Customer and Supplier master data through the API_BUSINESS_PARTNER OData service.
    - Limit: The named OData article does not establish the declared internal-application direction or a common vendor-master payload and error contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Maintain BusinessPartner Master Data using OData APIs in a SAP S/4HANA Cloud system: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/maintain-businesspartner-master-data-using-odata-apis-in-a-sap-s-4hana/ba-p/13334824

  - **Oracle / OFU-MM-007**: `partial`. Oracle describes centralized supplier data, including certifications, financial metrics, qualification results, risk attributes and performance information.
    - Limit: The suite-level supplier-data evidence does not establish the declared internal-application REST resources or common vendor-master schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

  - **Microsoft / D3-MM-007**: `partial`. Microsoft describes creating a vendor account with a unique vendor identifier, name, address and contact information.
    - Limit: The Dynamics 365 UI procedure does not establish the declared internal-application REST direction or common vendor-master payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create a vendor account - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/create-vendor-account

### Batch & Serial Determination

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-batch-serial-determination`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located batch & serial determination evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Determine batch and serial numbers for production.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped batch & serial determination capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common batch & serial determination identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped batch & serial determination capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-011**: `partial`. SAP describes manual batch determination for batch-managed production-order components using selection criteria and stock available on the component requirements date.
    - Limit: The production-order documentation does not establish the declared internal-application REST direction, serial-number determination or a common response schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Batch Determination | SAP Help Portal: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4dd8cb7b1c484b4b93af84d00f60fdb8/5702b753128eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2023.latest

  - **Oracle / OFU-PP-011**: `capability_only`. Oracle describes product-genealogy tracing for lot-controlled and serialized products, including lot and serial details across inventory and work-order transactions.
    - Limit: The complete read addresses genealogy tracing rather than determining batch or serial numbers for production, so it does not verify the declared boundary capability. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Using Manufacturing: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-tracing-product-genealogy.html

  - **Microsoft / D3-PP-011**: `partial`. Microsoft describes registering batch and serial numbers for manufacturing components and associating them with the numbers of produced products.
    - Limit: The tracked-components and traceability evidence does not establish the declared internal-application REST direction or common determination contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Register and track batch/serial numbers for finished products and their components - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tracked-components

### BOM Management

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-bom-management`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located bom management evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Manage bill of material explosion.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped bom management capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common bom management identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped bom management capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-007**: `partial`. SAP describes level-by-level BOM determination in MRP and explosion of all BOM levels using a common explosion date.
    - Limit: The MRP selection article does not establish the declared internal-application REST resources or a common BOM-management payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: BOM selection logic in MRP: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/bom-selection-logic-in-mrp/ba-p/13158986

  - **Oracle / OFU-PP-007**: `capability_only`. Oracle describes managing product records, items, bills of material, product structures, variants, formulas and BOM component attributes in Fusion Cloud PLM.
    - Limit: The complete PLM read addresses BOM and product-structure management rather than the declared BOM-explosion boundary, so it does not verify that specific capability. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Product Lifecycle Management software | Oracle: https://www.oracle.com/scm/product-lifecycle-management/

  - **Microsoft / D3-PP-007**: `partial`. Microsoft defines BOM components and describes exploding lower-level BOM items through the Phantom line type.
    - Limit: The Dynamics 365 BOM documentation does not establish the declared internal-application REST direction or common BOM-explosion contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Bills of materials and formulas - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/bill-of-material-bom

### Capacity Planning

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-capacity-planning`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located capacity planning evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Execute capacity planning and scheduling.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped capacity planning capability through named product, API, suite or application evidence. No common file-transfer batch contract is established. Common capacity planning identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped capacity planning capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-004**: `partial`. SAP describes finite order scheduling and capacity levelling using available work-center capacity to smooth production schedules and avoid overload.
    - Limit: The Capacity Scheduling Table app evidence does not establish the declared internal-application file-transfer batch direction or common file manifest. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Capacity Levelling using Capacity Scheduling Table in SAP S/4HANA Cloud Public Edition: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/capacity-levelling-using-capacity-scheduling-table-in-sap-s-4hana-cloud/ba-p/13861267

  - **Oracle / OFU-PP-004**: `partial`. Oracle describes feasible manufacturing schedules using real-time resource availability, work orders, material, capacity and calendar constraints.
    - Limit: The suite-level manufacturing evidence does not establish the declared internal-application file-transfer batch interface or scheduling-file schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Manufacturing | Oracle Corporation: https://www.oracle.com/scm/manufacturing/

  - **Microsoft / D3-PP-004**: `partial`. Microsoft describes finite capacity planning that schedules production around resource limitations and moves delivery dates when capacity is insufficient.
    - Limit: The master-planning documentation does not establish the declared internal-application file-transfer batch direction or common capacity-file contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Finite capacity planning and scheduling - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity

### Demand Planning

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-demand-planning`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located demand planning evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Execute demand planning on planned independent requirements.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped demand planning capability through named product, API, suite or application evidence. No common file-transfer batch contract is established. Common demand planning identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped demand planning capability. None verifies one generic declared internal-analyst file-transfer batch boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-009**: `partial`. SAP describes mass maintenance and spreadsheet upload of Planned Independent Requirements, including CSV download and upload of changed PIR quantities.
    - Limit: The named Fiori spreadsheet procedure does not establish the declared internal-analyst batch consumers or a common demand-planning file manifest and error contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Creating Independent Requirements from a spreadsheet: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/creating-independent-requirements-from-a-spreadsheet/ba-p/13524530

  - **Oracle / OFU-PP-009**: `partial`. Oracle describes demand sensing, segmentation, machine-learning forecasting and collaborative demand planning aligned with supply and financial plans.
    - Limit: The suite-level planning evidence does not establish the declared internal-analyst file-transfer batch interface or common demand-file schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Supply Chain Planning software | Oracle: https://www.oracle.com/scm/supply-chain-planning/demand-management/

  - **Microsoft / D3-PP-009**: `partial`. Microsoft describes statistical demand forecasting for independent and dependent demand and authorization of adjusted forecasts for planning processes.
    - Limit: The demand-forecasting documentation does not establish the declared internal-analyst file-transfer batch direction or common planning-file contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Demand forecasting overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/introduction-demand-forecasting

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.oracle.com/en/cloud/saas/procurement/25a/oaprc/rank-suppliers-based-on-composite-score-of-pricing-and.html | out_of_scope | The complete read concerns a different page or topic and was not used for this boundary claim. |
| https://docs.oracle.com/en/cloud/saas/procurement/25c/fapra/op-suppliers-get.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/serialisation-batch-management-in-s-4-hana-simple-logistics/ba-p/13376676 | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/7489fa08cede494cbdf08fa3651598af/8a8b08aab6cd47f4a3e35e8bd8d86ca2.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/24b/oessc/itemstructureexplosion-d27915e214340.html | out_of_scope | The complete read concerns a different page or topic and was not used for this boundary claim. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faims/scheduling-work-orders-and-assigning-resources.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/from-planning-to-fulfillment-consumer-products-6aa-at/option-2-create-planned-independent-requirements-by-upload-file-b7d20346922948fd80f5a5f0924b2ce3 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/fasop/forecasting-profile-options-for-demand-plans.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/demand-forecast | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/what-s-new-in-sap-s-4hana-cloud-public-edition-2608-4-hfc7-manufacturing/ba-p/14531712 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fapim/view-structure-details.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fasrp/use_case_manage_production_schedule.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fapsu/why-you-use-production-scheduling.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/eedc1019283a438a8b73fdde490abc4f/6023bf53d25ab64ce10000000a174cb4.html | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/21c/faspf/demand-plans.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/generate-statistical-baseline-forecast | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/multilevel-bill-of-material-bom/ba-p/13515956 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-data-model-change-for-bom-and-routing-validity/ba-p/14357344 | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/s4hana-use-case-series-1b-next-generation-logistics-tech-view/ba-p/13155586 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |

## Source appendix

- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-purchasing-analytics-for-supplier-evaluation/ba-p/13453881
- https://www.oracle.com/scm/procurement/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/supply-risk-assessment-overview
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/maintain-businesspartner-master-data-using-odata-apis-in-a-sap-s-4hana/ba-p/13334824
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/create-vendor-account
- https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4dd8cb7b1c484b4b93af84d00f60fdb8/5702b753128eb44ce10000000a174cb4.html?locale=en-US&state=PRODUCTION&version=2023.latest
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faumf/overview-of-tracing-product-genealogy.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/tracked-components
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/bom-selection-logic-in-mrp/ba-p/13158986
- https://www.oracle.com/scm/product-lifecycle-management/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/bill-of-material-bom
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/capacity-levelling-using-capacity-scheduling-table-in-sap-s-4hana-cloud/ba-p/13861267
- https://www.oracle.com/scm/manufacturing/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/finite-capacity
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/creating-independent-requirements-from-a-spreadsheet/ba-p/13524530
- https://www.oracle.com/scm/supply-chain-planning/demand-management/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/introduction-demand-forecasting

## Coverage and handoff

Coverage becomes 254 reviewed / 373 unreviewed / 762 vendor-source rows. T5 is 60/98 reviewed; enterprise-resource-planning-erp-system 60/98. Batch 40 should review the next 6 T5 records (mrp finished goods, order confirmation, process order, production order, production scheduling board, shop floor data collection) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [4]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
