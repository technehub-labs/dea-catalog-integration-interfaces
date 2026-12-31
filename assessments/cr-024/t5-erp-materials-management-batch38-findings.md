# CR-024 Tranche 5 batch 38 findings: ERP purchase order, requisition, analytics, RFQ, source determination and subcontracting boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 38: purchase order, purchase requisition, purchasing analytics, RFQ and sourcing, source determination, and subcontracting and consignment.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 17 partial / 1 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Seventeen rows are partial and one is capability_only. SAP RFQ evidence is limited to an adjacent purchase-order quotation field; no exact_boundary claim is verified.
- S4-MM-002, OFU-MM-002 and D3-MM-002 each have exact four-record membership across purchase order, purchase requisition, RFQ and sourcing, and supplier evaluation. Identifiers were not rewritten and maintainer/owner review remains required. The other nine target identifiers are unique.
- 23 excluded reads do not support claim text. The 16 selected complete first-party reads passed 53 normalized exact-phrase checks. No missing operation, schema or capability is inferred from exclusions.

## Record assessments

### Purchase Order

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-purchase-order`.
- Declared boundary: `rest-api` / `external-partner` / `request-response`; Internal ERP materials-management provider to external-partner consumer; located purchase-order API, suite and application evidence does not verify one declared REST request-response direction..
- Pinned offering: Service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Converts purchase requisitions to purchase orders.
- Protocol and contract: SAP describes an on-premise purchase-order API exposed through API Management. Oracle describes purchase-order creation and management, including automation from approved requisitions. Microsoft describes manual header and line creation. No common purchase-order REST contract is established. No common requisition, purchase-order, supplier, material, sourcing, quota, subcontracting, consignment and correlation identifiers, REST resources or batch files, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped purchase-order capability. None verifies one generic declared external-partner REST request-response boundary identity.
- Corroboration: All three rows are partial with named product, API, suite or UI qualifications.
- Material gaps: Common boundary identifiers, REST resources or batch-file manifest, payload schemas, delivery responses, idempotency and common errors remain unverified. S4-MM-002, OFU-MM-002 and D3-MM-002 each have exact four-record membership across purchase order, purchase requisition, RFQ and sourcing, and supplier evaluation; identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-002**: `partial`. SAP describes exposing an S/4HANA on-premise API through SAP API Management and Cloud Connector to create purchase orders, with a POST payload and supplier, material and purchasing-organization fields.
    - Limit: The named on-premise API Management tutorial does not establish the declared external-partner direction or a common purchase-order schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create Purchase Orders in S/4HANA by enabling a public API from a S/4HANA On-Premise System using SAP API Management and Cloud Connector: https://community.sap.com/t5/technology-blog-posts-by-sap/create-purchase-orders-in-s-4hana-by-enabling-a-public-api-from-a-s-4hana/ba-p/13546578

  - **Oracle / OFU-MM-002**: `partial`. Oracle Fusion Cloud Procurement describes purchase-order creation and management, automation from approved requisitions, negotiated agreement pricing and audit trails for order changes.
    - Limit: The suite-level purchasing evidence does not establish the declared external-partner REST resources or common purchase-order payload. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

  - **Microsoft / D3-MM-002**: `partial`. Microsoft describes manual purchase-order creation with header and line data, supplier and vendor-reference fields, and order creation when the header dialog is confirmed.
    - Limit: The Dynamics 365 UI procedure does not establish the declared external-partner REST direction or common purchase-order schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create purchase orders - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-creation

### Purchase Requisition

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-purchase-requisition`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP materials-management provider to internal-application consumer; located requisition API, quote-to-requisition and workflow evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Convert purchase requisition to purchase order; Create purchase requisition.
- Protocol and contract: SAP describes purchase-requisition OData create and read operations. Oracle describes quote-to-requisition conversion and purchase-order automation from approved requisitions. Microsoft describes requisition creation, approval workflow and purchase-order generation. No common requisition REST contract is established. No common requisition, purchase-order, supplier, material, sourcing, quota, subcontracting, consignment and correlation identifiers, REST resources or batch files, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped purchase-requisition capability. None verifies one generic declared internal-application REST request-response boundary identity.
- Corroboration: All three rows are partial with named product, API, suite or workflow qualifications.
- Material gaps: Common boundary identifiers, REST resources or batch-file manifest, payload schemas, delivery responses, idempotency and common errors remain unverified. S4-MM-002, OFU-MM-002 and D3-MM-002 each have exact four-record membership across purchase order, purchase requisition, RFQ and sourcing, and supplier evaluation; identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-002**: `partial`. SAP describes a Purchase Requisition OData API for integration scenarios, including create and read operations for headers, items and associated entities, plus bulk item creation.
    - Limit: The named OData article does not establish the declared internal-application direction or a common requisition payload and error contract. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Purchase Requisition ODATA API - Episode 1: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/purchase-requisition-odata-api-episode-1/ba-p/12839010

  - **Oracle / OFU-MM-002**: `partial`. Oracle describes converting supplier quotes into requisitions and automating purchase-order creation from approved requisitions within Fusion Cloud Procurement.
    - Limit: The suite and AI-assisted process evidence does not establish the declared internal-application REST requisition resources or common schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

  - **Microsoft / D3-MM-002**: `partial`. Microsoft describes purchase requisitions as internal purchasing authorization documents, with creation, draft-to-approved workflow and purchase-order generation after approval.
    - Limit: The Dynamics 365 workflow evidence does not establish the declared internal-application REST direction or common requisition payload. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Purchase requisition overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-requisitions-overview

### Purchasing Analytics

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-purchasing-analytics`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal ERP materials-management provider to internal-analyst consumer; located embedded analytics, procurement metrics and Power BI evidence does not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Evaluate purchasing spend analytics.
- Protocol and contract: SAP describes embedded supplier-evaluation analytics. Oracle describes procurement KPIs and spend analysis. Microsoft describes Purchase spend analysis Power BI content and aggregate measurements staged in Entity store. No common analytics batch-file contract is established. No common requisition, purchase-order, supplier, material, sourcing, quota, subcontracting, consignment and correlation identifiers, REST resources or batch files, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped purchasing-analytics capability. None verifies one generic declared internal-analyst file-transfer batch boundary identity.
- Corroboration: All three rows are partial with named product, visualization, suite or data-platform qualifications.
- Material gaps: Common boundary identifiers, REST resources or batch-file manifest, payload schemas, delivery responses, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-015**: `partial`. SAP describes S/4HANA embedded analytical apps for supplier evaluation, real-time evaluation, quantity variance and price variance analysis.
    - Limit: The embedded visualization evidence does not establish the declared internal-analyst file-transfer batch direction or common analytics file schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP S/4HANA - Purchasing Analytics for Supplier Evaluation: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-purchasing-analytics-for-supplier-evaluation/ba-p/13453881

  - **Oracle / OFU-MM-015**: `partial`. Oracle Procurement Analytics describes procurement KPIs, purchase-order and requisition metrics, and spend analysis by business unit, geography, cost center, category and supplier.
    - Limit: The product-tour analytics evidence does not establish the declared internal-analyst batch-file direction, extract manifest or common file schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Procurement Analytics demo: https://www.oracle.com/fusion-data-intelligence/erp-analytics/procurement-product-tour/

  - **Microsoft / D3-MM-015**: `partial`. Microsoft describes Purchase spend analysis Power BI content using purchase transactional data, with vendor and product breakdowns and aggregate measurements staged in Entity store.
    - Limit: The Power BI and Entity store evidence does not establish the declared internal-analyst batch-file direction, delivery response or common file schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Purchase spend analysis Power BI content - Finance & Operations | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi

### RFQ & Sourcing

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-rfq-sourcing`.
- Declared boundary: `rest-api` / `external-partner` / `request-response`; Internal ERP materials-management provider to external-partner consumer; located adjacent quotation-field, sourcing-suite and RFQ workflow evidence does not verify one declared REST request-response direction..
- Pinned offering: Service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Runs request-for-quotation events and award decisions.
- Protocol and contract: SAP evidence locates only a supplier-quotation field in a purchase-order payload. Oracle describes sourcing and negotiation workflows. Microsoft describes RFQ creation, vendor replies, bid comparison and award. No common RFQ REST contract is established. No common requisition, purchase-order, supplier, material, sourcing, quota, subcontracting, consignment and correlation identifiers, REST resources or batch files, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: Oracle and Microsoft locate scoped sourcing capability. SAP locates only an adjacent purchase-order quotation field. None verifies one generic declared external-partner REST request-response boundary identity.
- Corroboration: Oracle and Microsoft are partial; SAP is capability_only because the complete read addresses a purchase-order quotation field rather than the declared RFQ event and award boundary.
- Material gaps: Common boundary identifiers, REST resources or batch-file manifest, payload schemas, delivery responses, idempotency and common errors remain unverified. S4-MM-002, OFU-MM-002 and D3-MM-002 each have exact four-record membership across purchase order, purchase requisition, RFQ and sourcing, and supplier evaluation; identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-002**: `capability_only`. SAP purchase-order payload material includes a SupplierQuotationExternalID field, which is adjacent quotation reference evidence rather than an RFQ event, bid comparison or award contract.
    - Limit: The complete read concerns purchase-order creation and only an adjacent quotation field, not the declared RFQ sourcing and award boundary. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create Purchase Orders in S/4HANA by enabling a public API from a S/4HANA On-Premise System using SAP API Management and Cloud Connector: https://community.sap.com/t5/technology-blog-posts-by-sap/create-purchase-orders-in-s-4hana-by-enabling-a-public-api-from-a-s-4hana/ba-p/13546578

  - **Oracle / OFU-MM-002**: `partial`. Oracle Fusion Cloud Procurement describes sourcing, AI-driven supplier recommendations, faster negotiation workflows, and monitoring and evaluation of negotiations.
    - Limit: The suite-level sourcing evidence does not establish the declared external-partner REST RFQ resources, bid schema or award response contract. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

  - **Microsoft / D3-MM-002**: `partial`. Microsoft describes RFQ creation and sending to vendors, automatic vendor addition, reply entry, bid scoring and comparison, contract award, and purchase-order generation from accepted lines.
    - Limit: The Dynamics 365 task and vendor-collaboration evidence does not establish the declared external-partner REST direction or common RFQ and award schemas. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create a request for quotation - Supply Chain Management | Dynamics 365; Enter and compare RFQ bids and award contracts - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/create-request-quotation; https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts

### Source Determination

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-source-determination`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP materials-management provider to internal-application consumer; located quota-arrangement, preferred-supplier and approved-vendor evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Manage quota arrangements among sources; Perform source determination and assignment.
- Protocol and contract: SAP describes quota arrangements and requirement splitting across sources. Oracle describes preferred and approved suppliers. Microsoft describes supplier identification and approved vendor lists. No common source-determination REST contract is established. No common requisition, purchase-order, supplier, material, sourcing, quota, subcontracting, consignment and correlation identifiers, REST resources or batch files, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped source-selection capability. None verifies one generic declared internal-application REST request-response boundary identity.
- Corroboration: All three rows are partial with named product, configuration, suite or policy qualifications.
- Material gaps: Common boundary identifiers, REST resources or batch-file manifest, payload schemas, delivery responses, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-009**: `partial`. SAP describes Manage Quota Arrangements for allocating requirements across sources of supply over a period and splitting requirements according to the quota.
    - Limit: The Fiori quota-configuration evidence does not establish the declared internal-application REST direction or common source-determination payload. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Quota Arrangement in SAP S/4HANA Cloud: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/quota-arrangement-in-sap-s-4hana-cloud/ba-p/13506671

  - **Oracle / OFU-MM-009**: `partial`. Oracle describes directing spend to preferred suppliers and guiding purchases to approved suppliers and negotiated pricing.
    - Limit: The suite-level preferred-supplier evidence does not establish quota arrangements, the declared internal-application REST direction or a common assignment payload. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

  - **Microsoft / D3-MM-009**: `partial`. Microsoft describes supplier identification through RFQs and approved vendor lists that guide vendor selection when new purchase orders are opened.
    - Limit: The procurement policy and approved-vendor-list evidence does not establish quota arrangements, the declared internal-application REST direction or a common assignment payload. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Procurement and sourcing overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/procurement-sourcing-overview

### Subcontracting & Consignment

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-materials-management-subcontracting-consignment`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP materials-management provider to internal-application consumer; located subcontracting, contract-manufacturing and consignment evidence does not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Materials Management sub-system of a Enterprise Resource Planning (ERP) System: Monitor subcontracting stock and orders; Settle consignment stock with vendor.
- Protocol and contract: SAP describes component provision and subcontracting order processing. Oracle describes contract-manufacturing collaboration and production reports. Microsoft describes vendor-owned consignment inventory, ownership change and invoicing. No common subcontracting or consignment batch-file contract is established. No common requisition, purchase-order, supplier, material, sourcing, quota, subcontracting, consignment and correlation identifiers, REST resources or batch files, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped subcontracting or consignment capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: All three rows are partial with named process, collaboration, UI and ownership qualifications; none establishes the combined declared batch boundary.
- Material gaps: Common boundary identifiers, REST resources or batch-file manifest, payload schemas, delivery responses, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-MM-011**: `partial`. SAP describes providing components to subcontractors, stock transfer, conversion of subcontracting requisitions to purchase orders, and goods receipt against the subcontract order.
    - Limit: The named subcontracting process evidence does not establish consignment settlement, the declared internal-application file-transfer batch direction or a common file schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: S/4HANA Planning for Components to be Provided in Subcontracting Process: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/s-4hana-planning-for-components-to-be-provided-in-subcontracting-process/ba-p/13577129

  - **Oracle / OFU-MM-011**: `partial`. Oracle describes contract-manufacturing collaboration, supplier production-report upload, supply-order monitoring and updated manufacturing progress in Fusion Cloud Manufacturing.
    - Limit: The contract-manufacturing collaboration evidence does not establish consignment settlement, the declared internal-application file-transfer batch direction or a common file schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Using Supply Chain Collaboration: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faucc/contract-manufacturing-collaboration-flow.html

  - **Microsoft / D3-MM-011**: `partial`. Microsoft describes vendor-owned consignment inventory, ownership-change journals, autogenerated consignment purchase orders, invoice processing and vendor-collaboration visibility.
    - Limit: The consignment UI and collaboration evidence does not establish subcontracting, the declared internal-application file-transfer batch direction or a common settlement file schema. The declared direction, common payload or file schema, idempotency and common error contract remain unverified. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Set up consignment - Supply Chain Management | Dynamics 365; Vendor collaboration with external vendors - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/consignment; https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/c89eec80ec2043d980cb7b8c89e0a00a.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/25d/fapra/api-purchase-orders.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/9fcd8bf3ff7644faa16c92a010e53fa1.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/26a/fapra/api-purchase-requisitions.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/c6429756c5708251e10000000a4450e5.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/analytics/26r2/fascm/reference-fusion-scm-analytics.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/25b/fapra/use-case_create-requisitions_with_description_based_lines.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/24a/faopb/Procurement--Spend-Real-Time-SA-8.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/25b/oaprc/how-you-procure-goods-from-preferred-supply-sources-during-catalog-shopping.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/24a/oaprc/create-two-stage-rfqs.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/famml/consigned-inventory.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/bd80e56448a2404080ae5d6a179dfab0/1.0/en-US/com/sap/cloud/sdk/s4hana/datamodel/odata/namespaces/requestsforquotation/RequestForQuotation.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/request-for-quotation-process-in-sap-s-4-hana/bc-p/13529049 | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/25c/oaprc/considerations-for-purchase-order-creation.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/25d/oeswp/purchaseorderserviceversion2-d20295e1357.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/procurement/26d/fapra/use_case_create_supplier_negotiations_from_template.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/fafdc/supplier-consigned-receipt-flow.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/financial-management-blog-posts-by-sap/sap-s-4-hana-odata-v4-apis-available-quick-reference-and-available-in-sap/ba-p/14328827 | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://www.sap.com/products/spend-management/ariba-sourcing/features.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learning.sap.com/courses/sourcing-in-sap-s4hana/working-with-requests-for-quotation | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://blogs.sap.com/2021/12/13/request-for-quotation-process-in-sap-s-4-hana/ | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/20b/famml/consigned-inventory-from-supplier.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/readiness/scm/25a/inv25a/25A-inventory-wn-f35543.htm | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |

## Source appendix

- https://community.sap.com/t5/technology-blog-posts-by-sap/create-purchase-orders-in-s-4hana-by-enabling-a-public-api-from-a-s-4hana/ba-p/13546578
- https://www.oracle.com/scm/procurement/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-order-creation
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/purchase-requisition-odata-api-episode-1/ba-p/12839010
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/purchase-requisitions-overview
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-purchasing-analytics-for-supplier-evaluation/ba-p/13453881
- https://www.oracle.com/fusion-data-intelligence/erp-analytics/procurement-product-tour/
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/purchase-content-pack-for-power-bi
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/create-request-quotation
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/enter-compare-rfq-bids-award-contracts
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/quota-arrangement-in-sap-s-4hana-cloud/ba-p/13506671
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/procurement-sourcing-overview
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/s-4hana-planning-for-components-to-be-provided-in-subcontracting-process/ba-p/13577129
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faucc/contract-manufacturing-collaboration-flow.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/inventory/consignment
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

## Coverage and handoff

Coverage becomes 248 reviewed / 379 unreviewed / 744 vendor-source rows. T5 is 54/98 reviewed; enterprise-resource-planning-erp-system 54/98. Batch 39 should review the next 6 T5 records (supplier evaluation, vendor master data, batch and serial determination, bom management, capacity planning, demand planning) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [4]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
