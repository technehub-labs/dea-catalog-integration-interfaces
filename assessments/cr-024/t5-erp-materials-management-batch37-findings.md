# CR-024 Tranche 5 batch 37 findings: ERP goods receipt, invoice verification, material master, MRP, physical inventory and pricing boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 37: goods receipt, invoice verification, material master data, MRP run, physical inventory, and pricing conditions.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 16 partial / 2 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Sixteen rows are partial with explicit product, API, UI or process qualifications. Oracle and Microsoft pricing are capability_only for sales-pricing evidence outside the declared purchasing-condition boundary. No exact_boundary claim is verified.
- All 18 target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten and no collision review is required for this batch.
- 60 unavailable, truncated, loading-only, secondary or otherwise excluded reads do not support claim text. The 22 selected complete first-party reads passed 66 normalized exact-phrase checks. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Goods Receipt

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-goods-receipt`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP materials-management provider to internal-application consumer; located material-document, receipt-accounting and product-receipt evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Perform goods receipt against purchase order; Post goods issue to reservation.
- Protocol and contract: SAP describes material-document retrieve and create operations. Oracle describes receiving-to-receipt-accounting transfers and receipt accruals. Microsoft describes product-receipt registration, posting and batch processing. No common goods-receipt REST contract is established. No common Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped goods receipt capability. None verifies one generic declared internal-application REST request-response boundary identity.
- Corroboration: All three rows are partial with named product, API, UI or process qualifications.
- Material gaps: Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-005**: `partial`. SAP Help Portal describes a Material Documents - Read, Create service for retrieving, creating and cancelling material documents, with header and item entities and OData-filtered read operations.
    - Limit: Named SAP S/4HANA Cloud API material evidence is qualified against the generic declared system. The service-level evidence does not establish the declared internal-application direction, common purchase-order and receipt payload, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Material Documents - Read, Create | SAP Help Portal: https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html

  - **Oracle / OFU-MM-005**: `partial`. Oracle describes transferring receiving transactions to Receipt Accounting, creating accruals for purchase-order receipts, creating receipt accounting distributions, and matching receipt accruals with payables invoices.
    - Limit: Named Oracle Receipt Accounting material evidence is qualified against the generic declared system. The accounting and scheduled-process evidence does not establish the declared REST goods-receipt creation direction, common receipt payload or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Using Supply Chain Cost Management: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fapma/receipt-accounting-tasks-and-accounting-events.html

  - **Microsoft / D3-MM-005**: `partial`. Microsoft describes product receipt against purchase orders, registration and receipt statuses, product-receipt identifiers, correction and cancellation, and automatic batch posting for multiple purchase orders.
    - Limit: Named Microsoft Dynamics 365 product-receipt material evidence is qualified against the generic declared system. The UI and batch-process evidence does not establish the declared REST request-response direction, common receipt schema, idempotency or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Product receipt against purchase orders - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders

### Invoice Verification

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-invoice-verification`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP materials-management provider to internal-application consumer; located supplier-invoice API, payables-matching and invoice-matching evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Execute invoice verification and block/release.
- Protocol and contract: SAP describes supplier-invoice create, read, release and reverse operations. Oracle describes payables matching and validation with tolerances and holds. Microsoft describes two-way, three-way, totals and charges matching. No common invoice-verification REST contract is established. No common Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped invoice verification capability. None verifies one generic declared internal-application REST request-response boundary identity.
- Corroboration: All three rows are partial with named product, API, UI or process qualifications.
- Material gaps: Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-006**: `partial`. SAP describes a Supplier Invoice - Create, Read, Release, Reverse API with purchase-order deep create, complete invoice deep read, release, reverse and batch-request operations.
    - Limit: Named SAP S/4HANA Cloud supplier-invoice API material evidence is qualified against the generic declared system. The named API operations do not establish the declared internal-application direction, common invoice and purchase-order schemas, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Operations for Supplier Invoice | SAP Help Portal: https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/d8b16ace9227447c8c66086bc045a937.html

  - **Oracle / OFU-MM-006**: `partial`. Oracle Payables describes matching invoices to purchase orders, receipts or consumption advice and validating tax, matching tolerances and exception holds, including a recurring Validate Payables Invoices process.
    - Limit: Named Oracle Payables process material evidence is qualified against the generic declared system. The matching and validation processes do not establish the declared REST direction, common invoice-verification payload, block and release semantics or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Using Payables Invoice to Pay; Using Payables Invoice to Pay: https://docs.oracle.com/en/cloud/saas/financials/25d/fappp/matching-invoice-lines.html; https://docs.oracle.com/en/cloud/saas/financials/25d/fappp/how-invoices-are-validated.html

  - **Microsoft / D3-MM-006**: `partial`. Microsoft describes matching vendor invoices, purchase orders and product receipts through invoice-totals, two-way, three-way and charges matching, with tolerances and automatic or on-demand calculations.
    - Limit: Named Microsoft Dynamics 365 invoice-matching material evidence is qualified against the generic declared system. The application matching process does not establish the declared REST resources, common request and response schemas, idempotency or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Accounts payable invoice matching overview - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching

### Material Master Data

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-material-master-data`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP materials-management provider to internal-application consumer; located product-master creation, product-record governance and released-product entity evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Maintain material master records.
- Protocol and contract: SAP describes material-master creation and Product Master APIs. Oracle describes governed product records and master-data publishing. Microsoft describes the Released products V2 data entity. No common material-master REST contract is established. No common Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped material master data capability. None verifies one generic declared internal-application REST request-response boundary identity.
- Corroboration: All three rows are partial with named product, API, UI or process qualifications.
- Material gaps: Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-003**: `partial`. SAP best-practices material describes creating material and product master data with MRP and plant data; SAP community material describes Product Master APIs in the Product Integration scenario using OData v2 and v4 with API Management.
    - Limit: Named SAP best-practices and community API material evidence is qualified against the generic declared system. The procedure and community implementation example do not establish a generic declared REST resource, common material-master schema, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create Material (Product) Master Data - MRP/Planning Data (Plant Data) | SAP Help Portal; S/4HANA Cloud APIs for Product Master: https://help.sap.com/docs/s4hana-cloud-best-practices/create-product-master-of-type-trading-good-mds-bnf/create-material-product-master-data-mrp-planning-data-plant-data; https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/s-4hana-cloud-apis-for-product-master/ba-p/13512546

  - **Oracle / OFU-MM-003**: `partial`. Oracle describes a single governed product record, harmonized item data, structures and change history, centralized product master data, and publishing trusted product data to internal and external applications.
    - Limit: Named Oracle PLM and master-data management material evidence is qualified against the generic declared system. The product and conceptual evidence does not establish the declared REST direction, common item payload, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Product Lifecycle Management software | Oracle; What is Master Data Management (MDM)?: https://www.oracle.com/scm/product-lifecycle-management/; https://www.oracle.com/scm/product-lifecycle-management/master-data-management/

  - **Microsoft / D3-MM-003**: `partial`. Microsoft describes the Released products V2 entity for importing, creating and updating released distinct products and product masters in a legal entity, with OData entity ReleasedProductV2 and collection ReleasedProductsV2.
    - Limit: Named Microsoft Dynamics 365 data-entity material evidence is qualified against the generic declared system. The entity-specific evidence does not establish the declared internal-application direction, common material-master schema, idempotency or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Released products V2 entity - Finance & Operations | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/entity-released-products-v2-releasedproductv2

### MRP Run

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-mrp-run`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP materials-management provider to internal-application consumer; located single-plant MRP, supply-planning and master-planning evidence does not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Run materials requirements planning (MRP).
- Protocol and contract: SAP describes starting a single-plant MRP run and reviewing purchase requisitions. Oracle describes supply planning and demand-supply balancing. Microsoft describes net-requirements calculation and planned orders. No common MRP batch-file contract is established. No common MRP-run, material, plant, requirements, planned-order, physical-inventory, count, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. 
- Boundary identity: All three publishers locate scoped mrp run capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: All three rows are partial with named product, API, UI or process qualifications.
- Material gaps: MRP-run, material, plant, requirements, planned-order, physical-inventory, count, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-004**: `partial`. SAP best-practices material describes starting an MRP run for material at a base plant, receiving run-completion notifications, and verifying purchase requisitions shown as MRP results.
    - Limit: Named SAP S/4HANA Cloud best-practices material evidence is qualified against the generic declared system. The UI-driven single-plant procedure does not establish the declared file-transfer batch direction, file schema, manifest, delivery response or common errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Run Material Requirements Planning (MRP) at Single Plant - Purchase Requisition Creation | SAP Help Portal: https://help.sap.com/docs/s4hana-cloud-best-practices/field-logistics-planning-and-execution-40g-de/run-material-requirements-planning-mrp-at-single-plant-purchase-requisition-creation

  - **Oracle / OFU-MM-004**: `partial`. Oracle Supply Planning describes creating supply plans, scheduling production, balancing global demand and supply, detecting shortage risks, and using constraint-based planning.
    - Limit: Named Oracle Supply Planning product material evidence is qualified against the generic declared system. Product-level planning evidence does not establish an MRP-run file-transfer batch interface, common requirements file, manifest or delivery and error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Supply Chain Planning software | Oracle: https://www.oracle.com/scm/supply-chain-planning/supply-planning/

  - **Microsoft / D3-MM-004**: `partial`. Microsoft describes master planning that calculates requirements and generates planned orders, including net-requirements, forecast and intercompany planning and regenerative planning behavior.
    - Limit: Named Microsoft Dynamics 365 master-planning material evidence is qualified against the generic declared system. The planning-process evidence does not establish the declared file-transfer batch direction, common MRP input and output files, manifest or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Master planning home page - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-planning-home-page

### Physical Inventory

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-physical-inventory`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP materials-management provider to internal-application consumer; located inventory-document, inventory-tag and counting-journal evidence does not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Execute physical inventory count and posting.
- Protocol and contract: SAP describes physical-inventory documents, counts, differences and posting. Oracle describes physical-inventory tag generation. Microsoft describes creating and posting an inventory counting journal. No common physical-inventory batch-file contract is established. No common MRP-run, material, plant, requirements, planned-order, physical-inventory, count, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. 
- Boundary identity: All three publishers locate scoped physical inventory capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: All three rows are partial with named product, API, UI or process qualifications.
- Material gaps: MRP-run, material, plant, requirements, planned-order, physical-inventory, count, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-010**: `partial`. SAP describes generating physical-inventory documents, entering counts, listing count differences, optional recounting, and posting inventory count differences.
    - Limit: Named SAP S/4HANA Cloud physical-inventory process material evidence is qualified against the generic declared system. The application workflow does not establish the declared file-transfer batch direction, common count file, manifest, posting response or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Overview Table | SAP Help Portal: https://help.sap.com/docs/s4hana-cloud-best-practices/physical-inventory-inventory-count-and-adjustment-bml-sg/overview-table

  - **Oracle / OFU-MM-010**: `partial`. Oracle Inventory Management describes generating and printing physical-inventory tags, electronic tag records for item and storage combinations, and a prerequisite physical-inventory snapshot scheduled process.
    - Limit: Named Oracle Inventory Management material evidence is qualified against the generic declared system. Tag generation and snapshot evidence does not establish the complete declared count-and-posting file-transfer batch contract, common file schema or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Using Inventory Management: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/famml/physical-inventory-tags.html

  - **Microsoft / D3-MM-010**: `partial`. Microsoft describes creating and posting an inventory counting journal for an item at a warehouse location, posting receipt or issue discrepancies, and updating inventory value and ledger transactions.
    - Limit: Named Microsoft Dynamics 365 inventory-counting material evidence is qualified against the generic declared system. The non-WMS UI procedure does not establish the declared file-transfer batch direction, common count-and-posting file, manifest or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Count inventory in a warehouse - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/tasks/count-inventory-warehouse

### Pricing Conditions

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-pricing-conditions`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP materials-management provider to internal-application consumer; located condition-record API and sales-order pricing evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Maintain purchasing pricing conditions.
- Protocol and contract: SAP describes condition-record OData and public APIs for sales and purchase. Oracle and Microsoft describe sales-order pricing and external price calculation. No common purchasing-pricing-condition REST contract is established. No common Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped pricing conditions capability. None verifies one generic declared internal-application REST request-response boundary identity.
- Corroboration: SAP is partial with sales and purchase API qualifications. Oracle and Microsoft are capability_only because their complete reads concern sales or order pricing rather than the declared purchasing-condition boundary.
- Material gaps: Purchase-order, receipt, invoice, material, pricing-condition and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-013**: `partial`. SAP community material describes a synchronous condition-record OData service and a public API for creating, reading, updating and deleting pricing condition records, with validity, scales and supplements; the public API material explicitly addresses sales and purchase.
    - Limit: Named SAP community API material evidence is qualified against the generic declared system. The OData example is sales-specific and the community implementation evidence does not establish a generic declared purchasing-condition REST schema, idempotency or common errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: How to use Condition Record OData Service for Sales; How to Use Public API Service for Condition Records - Part 1: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-use-condition-record-odata-service-for-sales/ba-p/13456273; https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-use-public-api-service-for-condition-records-part-1/ba-p/12855754

  - **Oracle / OFU-MM-013**: `capability_only`. Oracle Order Management describes centralized pricing policies, segment-specific prices, dynamic sales-order pricing using customer, demand and product attributes, discounting rules and tiered pricing.
    - Limit: Named Oracle Order Management product material evidence is qualified against the generic declared system. The evidence concerns sales-order pricing rather than the declared materials-management purchasing-condition boundary and does not establish the declared REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Order Management software | Oracle: https://www.oracle.com/scm/order-management/

  - **Microsoft / D3-MM-013**: `capability_only`. Microsoft describes a pricing calculation API for external applications to retrieve real-time prices and discounts, using an HTTP POST endpoint and returning JSON item-level pricing results without creating sales orders.
    - Limit: Named Microsoft Dynamics 365 pricing API material evidence is qualified against the generic declared system. The external sales-pricing calculation evidence does not establish the declared purchasing-condition boundary, common condition-maintenance schema, idempotency or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Calculate prices for external systems through the pricing calculation API - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-pricing-calculation-api

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/7bc52558ef790a02e10000000a44147b.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/3c916ef10fc240c9afc594b346ffaf77/ccf66cce781c4a9a988d2553da64ffa5.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/58361658745b1f60e10000000a44147b.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/7916962329ee49b293156fffddfb7dd8.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/fasrp/op-receivingreceipttransactionrequests-post.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fasrp/api-inventory-management-invoice-matching-receipt-quantity-transactions.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/fasrp/op-itemslov-get.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faupc/run-a-supply-plan-or-an-integrated-plan.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fasrp/op-pricingstrategies-pricingstrategyid-child-associatedsegmentpricelists-pricingstrategydetailid-child-pricelists-get.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/06e99968320e4fe3906716e6ceec6c6d.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/474a13c5e9964c849c3a14d6c04339b5/100/en-US/959ba84123d44491b2b1c7ad3a038c21.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/18fe3fab96864826bfa0be0de4f65b85/a8661dda13ef407abc16902e4da68361.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/f68f51a4dc2e46779877a10a301d9138.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/e296651f454c4284ade361292c633d69/1af95104924f422bafc83918d12ea75e.html?locale=en-US&state=PRODUCTION&version=2022.000 | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/eb2a39dd0c124fed8252f684002d55e1/58361658745b1f60e10000000a44147b.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/6ae0cc82b1b5420da2f40f39ebaaba9a.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/c46da892efa14cea8347e9b872199d6f/8066af3fff9a448da84262d427edb30b.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/5606ae2b5d11461e9046dde58d157af5/1.0/en-US/com/sap/cloud/sdk/s4hana/datamodel/odata/services/PhysicalInventoryDocumentService.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/5e49b753128eb44ce10000000a174cb4.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/474a13c5e9964c849c3a14d6c04339b5/100/en-US/6da8ad5cc37445dbbc3b7c93e0f1ca04.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f5d3e1005efd4e86acf9a65abf428082/5a8cf55a2d824d33a2dd083dfd553409.html?locale=en-US&version=2023.004 | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f296651f454c4284ade361292c633d69/3e4ff59130434746a4addd5165edab44.html?version=2023.000 | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fasrp/op-receivingreceipttransactionrequests-post.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/fasrp/op-receivingreceipttransactionrequests-post.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fasrp/op-receivingreceiptrequests-get.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/24b/fasrp/api-inventory-management-invoice-matching-receipt-quantity-transactions.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/24c/fasrp/op-invoicematchingreceiptquantitytransactions-transactionid-get.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/23d/fasrp/op-invoicematchingreceiptquantitytransactions-get.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fasrp/op-costingitemslov-itemid-get.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25b/fasrp/op-itemsv2-get.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fausp/business-flows-for-supply-planning.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/fapim/item-planning-attributes.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/oedsc/qppricelistcharges-21506.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/oedsc/qppricelistitems-15298.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/oedsc/qppricelistsallb-12825.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/20b/faupr/toc.htm | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/physical-inventory-inventory-count-and-adjustment-bml-id/purpose | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/automotive-supply-to-customer-inventory-management-55f-it/create-pricing-condition | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/supplier-consignment-for-retail-71p-gb/create-sales-conditions | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/famli/create-a-self-service-receipt.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/famli/receipt-creation.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faspf/run-a-supply-plan-or-an-integrated-plan.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/19d/faupc/manage-supply-plans.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/faupr/manage-price-lists.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faupr/manage-pricing-strategy.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/create-condition-records-by-quot-manage-prices-sales-quot-app/ba-p/12856095 | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/scm/supply-chain-planning/ | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fausp/run-a-supply-plan-or-an-integrated-plan.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/22a/faupc/run-a-supply-plan-or-an-integrated-plan.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/20b/faspf/supply-plans.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faupr/index.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/faspf/calculate-financial-metrics-using-price-lists.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fabsm/bo_oraScmCorePricing_PriceListTranslation.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/scm/ | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/24b/fasrp/op-invoicematchingreceiptquantitytransactions-get.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/24a/fasrp/op-itemsv2-get.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/fasrp/api-order-management-price-lists-price-list-items-price-list-charges-pricing-matrixes-matrix-rules.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/fasrp/use_case_integrate_receipt_advice_receipt_confirmation_processes_external_systems_integration.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fasrp/op-receivingreceiptrequests-headerinterfaceid-child-lines-post.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://oracle.com/scm/procurement | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |

## Source appendix

- https://help.sap.com/docs/SAP_S4HANA_CLOUD/3f57e7df4a114edabffe8b2d581a59ed/d4c919581bc30a02e10000000a44147b.html
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fapma/receipt-accounting-tasks-and-accounting-events.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/product-receipt-against-purchase-orders
- https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/d8b16ace9227447c8c66086bc045a937.html
- https://docs.oracle.com/en/cloud/saas/financials/25d/fappp/matching-invoice-lines.html
- https://docs.oracle.com/en/cloud/saas/financials/25d/fappp/how-invoices-are-validated.html
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching
- https://help.sap.com/docs/s4hana-cloud-best-practices/create-product-master-of-type-trading-good-mds-bnf/create-material-product-master-data-mrp-planning-data-plant-data
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/s-4hana-cloud-apis-for-product-master/ba-p/13512546
- https://www.oracle.com/scm/product-lifecycle-management/
- https://www.oracle.com/scm/product-lifecycle-management/master-data-management/
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/entity-released-products-v2-releasedproductv2
- https://help.sap.com/docs/s4hana-cloud-best-practices/field-logistics-planning-and-execution-40g-de/run-material-requirements-planning-mrp-at-single-plant-purchase-requisition-creation
- https://www.oracle.com/scm/supply-chain-planning/supply-planning/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-planning-home-page
- https://help.sap.com/docs/s4hana-cloud-best-practices/physical-inventory-inventory-count-and-adjustment-bml-sg/overview-table
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/famml/physical-inventory-tags.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/tasks/count-inventory-warehouse
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-use-condition-record-odata-service-for-sales/ba-p/13456273
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-use-public-api-service-for-condition-records-part-1/ba-p/12855754
- https://www.oracle.com/scm/order-management/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-pricing-calculation-api

## Coverage and handoff

Coverage becomes 242 reviewed / 385 unreviewed / 726 vendor-source rows. T5 is 48/98 reviewed; enterprise-resource-planning-erp-system 48/98. Batch 38 should review the next 6 T5 records (purchase order, purchase requisition, purchasing analytics, rfq and sourcing, source determination, subcontracting and consignment) after updated main and green CI are confirmed. All 18 batch identifiers are unique in the T5 preflight; no identifier was rewritten. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
