# CR-024 Tranche 5 batch 43 findings: ERP sales-order credit, customer, delivery, intercompany, output and pricing boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 43: credit limit check, customer master and pricing data, delivery and picking, intercompany sales, output determination, and pricing determination.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 16 partial / 2 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- All 18 batch identifiers have exactly one T5 membership in the saved preflight. No identifier was rewritten and no collision is treated as approval.
- Output Determination records Oracle and Microsoft as capability_only because their complete reads support document generation and email delivery rather than maintenance of determination rules. No absence is inferred from excluded reads.
- The Oracle Fusion Cloud Order Management datasheet supports three separately qualified rows for credit checks, customer and pricing defaulting, and pricing policies. Product and release mappings remain explicit against generic declared systems.
- SAP delivery evidence is release-specific and emphasizes SOAP APIs and events; SAP pricing evidence is specific to Sales Order OData V4. Neither is generalized into a cross-vendor or current-release contract.

## Record assessments

### Credit Limit Check

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-credit-limit-check`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located credit limit check evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Execute credit limit check on sales order.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped credit limit check capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common credit limit check identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped credit limit check capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-008**: `partial`. SAP describes static credit-limit checks in sales documents, configuration analysis, credit-exposure evaluation, and a sales order blocked when exposure exceeds the limit.
    - Limit: The troubleshooting article uses reports, transactions and logs and does not establish the declared internal-application REST request-response direction or a common credit-check payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Analyzing and Troubleshooting Credit Checks in Sales Documents: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/analyzing-and-troubleshooting-credit-checks-in-sales-documents/ba-p/13963211

  - **Oracle / OFU-SD-008**: `partial`. Oracle states that credit checks can be configured at multiple points in the Order Management order process.
    - Limit: The Order Management datasheet does not establish the detailed sales-order credit-limit algorithm, declared internal-application REST direction, or common request and response schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Order Management Cloud Data sheet: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-order-management-cloud-ds.pdf

  - **Microsoft / D3-SD-008**: `partial`. Microsoft describes sales-order blocking rules, credit-management checkpoints, credit-limit checks, and exclusion rules that can allow processing.
    - Limit: The credit-hold configuration evidence does not establish the declared internal-application REST request-response direction or a common credit-check contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Credit holds for sales orders - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/cm-sales-order-credit-holds

### Customer Master & Pricing Data

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-customer-master-pricing-data`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located customer master & pricing data evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Maintain customer master and pricing data.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped customer master & pricing data capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common customer master & pricing data identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped customer master & pricing data capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-007**: `partial`. SAP describes pricing condition tables with customer, material and sales-organization attributes, access sequences, and condition master records for pricing data.
    - Limit: The service-pricing article addresses pricing master data rather than full customer-master maintenance and does not establish one declared internal-application REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Pricing in SAP S/4HANA Cloud for Service: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/pricing-in-sap-s-4hana-cloud-for-service/ba-p/13552129

  - **Oracle / OFU-SD-007**: `partial`. Oracle describes configurable business rules that default customer bill-to and ship-to values and execute pricing policies during order capture.
    - Limit: The datasheet covers order-time defaulting and pricing rather than complete customer-master maintenance or the declared internal-application REST resources and schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Order Management Cloud Data sheet: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-order-management-cloud-ds.pdf

  - **Microsoft / D3-SD-007**: `partial`. Microsoft describes integrated customer master data across Dynamics 365 applications, including customer groups, addresses, contacts, payment and invoice profiles, and synchronization templates.
    - Limit: The integrated-customer-master evidence does not establish pricing-data maintenance or the declared internal-application REST request-response direction and common payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Integrated customer master - Finance & Operations | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/dual-write/customer-mapping

### Delivery & Picking

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-delivery-picking`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located delivery & picking evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Confirm picking and packing; Create outbound delivery; Post goods issue for delivery.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped delivery & picking capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common delivery & picking identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped delivery & picking capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-004**: `partial`. SAP describes delivery picking, packing and shipping, plus outbound-delivery events for picking-status, packing-status and goods-issue-status changes.
    - Limit: The release article emphasizes SOAP APIs and business events and does not establish the declared internal-application REST request-response direction or common delivery contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP® Logistics Execution in SAP S/4HANA Cloud 2111 Development Overview: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-logistics-execution-in-sap-s-4hana-cloud-2111-development-overview/ba-p/13491976

  - **Oracle / OFU-SD-004**: `partial`. Oracle describes warehouse pick, pack, load and ship activities, directed picking strategies, and packing into containers by weight, volume and packaging requirements.
    - Limit: The warehouse datasheet does not establish outbound-delivery creation, goods-issue posting, or the declared internal-application REST request-response contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Cloud Warehouse Management Data Sheet: https://www.oracle.com/a/ocom/docs/applications/scm/warehouse-management-cloud-ds.pdf

  - **Microsoft / D3-SD-004**: `partial`. Microsoft describes packing work with pick and put lines, confirmation of outbound shipments associated with containers, and an outbound sales-order partial-shipment flow.
    - Limit: The packing-work evidence does not establish the complete picking, outbound-delivery and goods-issue operation or the declared internal-application REST direction and schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Packing work for packing outbound containers and processing shipments - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/packing-work

### Intercompany Sales

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-intercompany-sales`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located intercompany sales evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Process intercompany sales postings.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped intercompany sales capability through named product, API, suite or application evidence. No common file-transfer batch contract is established. Common intercompany sales identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped intercompany sales capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-013**: `partial`. SAP describes advanced intercompany sales across sales, procurement, delivery and billing, with automated intercompany purchase orders, sales orders and two invoice types.
    - Limit: The process article does not establish the declared internal-application file-transfer batch direction, common batch file, manifest, or posting-response schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Introduction to SAP S/4HANA Advanced Intercompany Sales: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/introduction-to-sap-s-4hana-advanced-intercompany-sales/ba-p/14009123

  - **Oracle / OFU-SD-013**: `partial`. Oracle describes intercompany transaction flows, documentation and accounting rules, intercompany invoices, and transfer-pricing rules between seller and buyer.
    - Limit: The Financial Orchestration guide does not establish the declared internal-application file-transfer batch direction or a common intercompany-posting file and error contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: date_not_disclosed: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fauso/using-supply-chain-financial-orchestration.pdf

  - **Microsoft / D3-SD-013**: `partial`. Microsoft describes automatic intercompany purchase and sales order creation, linked invoicing, and automatic posting of customer and vendor invoices across legal entities.
    - Limit: The application workflow evidence does not establish the declared internal-application file-transfer batch direction or common batch payload and delivery responses. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create and invoice an intercompany sales order for an external customer - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/sales-marketing/intercompany-sales-order-for-external-customer

### Output Determination

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-output-determination`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located output determination evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Maintain output determination for documents.
- Protocol and contract: SAP locates BRF+ output-determination evidence; Oracle and Microsoft locate document generation and email-delivery evidence. No common file-transfer batch contract is established. Common output determination identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: SAP locates scoped output-determination capability, while Oracle and Microsoft provide adjacent document-output capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: The three rows comprise 1 partial and 2 capability_only, with named product, release and application qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-012**: `partial`. SAP describes S/4HANA Output Management based on BRF+ business rules for output determination, with output-type channels and form or email templates.
    - Limit: The output-management article does not establish the declared internal-application file-transfer batch direction, common batch manifest, or delivery-response schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: A little glance at S/4 Hana OUTPUT MANAGEMENT and compare its to our old friend NAST: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/a-little-glance-at-s-4-hana-output-management-and-compare-its-to-our-old/ba-p/14176742

  - **Oracle / OFU-SD-012**: `capability_only`. Oracle describes creating a sales-order document, emailing it as an attachment, selecting templates and languages, and downloading it as a PDF.
    - Limit: The selected read addresses document generation and delivery rather than maintenance of output-determination rules, so it does not verify the specific declared operation or file-transfer batch contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Order Management 25A What's New: https://docs.oracle.com/en/cloud/saas/readiness/scm/25a/order25a/25A-order-mgmt-wn-f35675.htm

  - **Microsoft / D3-SD-012**: `capability_only`. Microsoft describes electronic-reporting outbound documents and configurable email destinations that deliver generated documents as email attachments.
    - Limit: The email-destination evidence does not address maintenance of output-determination rules, so it supports adjacent output delivery only and not the declared file-transfer batch contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Email ER destination type - Finance & Operations | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-email

### Pricing Determination

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-pricing-determination`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located pricing determination evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Execute pricing condition determination.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped pricing determination capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common pricing determination identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped pricing determination capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-011**: `partial`. SAP describes OData V4 sales-order pricing-element entities, non-persisted subtotal elements, and RetriggerPricing to rerun pricing determination and return updated conditions.
    - Limit: The named Sales Order OData V4 evidence does not establish one generic internal-application REST direction or common pricing-condition request and response schemas across declared systems. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Sales Order APIs: OData V4 Capabilities - What Changed Compared to OData V2: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sales-order-apis-odata-v4-capabilities-what-changed-compared-to-odata-v2/ba-p/14527953

  - **Oracle / OFU-SD-011**: `partial`. Oracle describes executable pricing policies, discounting rules, targeted segmentation, tiered pricing, tax integration, recurrent pricing and manual price adjustments.
    - Limit: The Order Management datasheet does not establish the detailed pricing-condition determination algorithm or the declared internal-application REST resources and schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Order Management Cloud Data sheet: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-order-management-cloud-ds.pdf

  - **Microsoft / D3-SD-011**: `partial`. Microsoft describes sales-order base-price determination using trade-agreement or item base prices and sequenced margin-component adjustments.
    - Limit: The pricing-rule evidence does not establish the declared internal-application REST request-response direction or a common pricing-determination payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Sales order base price determination rules - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-base-price-determination-rules

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/22a/faiom/set-up-credit-check.html | out_of_scope | The complete read concerns a different page or topic and was not used for this boundary claim. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/74b0b157c81944ffaac6ebc07245b9dc/beccd7570afba073e10000000a441470.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fabsm/bo_oraScmCorePricing_CustomerPricingDefinition.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/aff0b3f5f46c42a2b2c0fabfc233bab2/7dbf39ca351e40f3a76ba854b5355c4c.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/19d/famlo/process-and-confirm-shipments.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/financials/26c/faugl/example-of-generating-intercompany-receivables-and-intercompany.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faiom/create-documents-for-sales-orders.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26d/faips/pri-about-oracle-pricing.html | out_of_scope | The complete read concerns a different page or topic and was not used for this boundary claim. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/20b/faupr/administration.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-inventory-management-cloud-ds.pdf | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://www.oracle.com/a/ocom/docs/oracle-credit-management-056898.pdf | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |

## Source appendix

- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/analyzing-and-troubleshooting-credit-checks-in-sales-documents/ba-p/13963211
- https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-order-management-cloud-ds.pdf
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/cm-sales-order-credit-holds
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/pricing-in-sap-s-4hana-cloud-for-service/ba-p/13552129
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/dual-write/customer-mapping
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-logistics-execution-in-sap-s-4hana-cloud-2111-development-overview/ba-p/13491976
- https://www.oracle.com/a/ocom/docs/applications/scm/warehouse-management-cloud-ds.pdf
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/packing-work
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/introduction-to-sap-s-4hana-advanced-intercompany-sales/ba-p/14009123
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fauso/using-supply-chain-financial-orchestration.pdf
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/sales-marketing/intercompany-sales-order-for-external-customer
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/a-little-glance-at-s-4-hana-output-management-and-compare-its-to-our-old/ba-p/14176742
- https://docs.oracle.com/en/cloud/saas/readiness/scm/25a/order25a/25A-order-mgmt-wn-f35675.htm
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/er-destination-type-email
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sales-order-apis-odata-v4-capabilities-what-changed-compared-to-odata-v2/ba-p/14527953
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-base-price-determination-rules

## Coverage and handoff

Coverage becomes 278 reviewed / 349 unreviewed / 834 vendor-source rows. T5 is 84/98 reviewed; enterprise-resource-planning-erp-system 84/98. Batch 44 should review the next 6 T5 records (product availability, sales analytics dashboard, sales information system, sales order creation, demand signal collaboration, inbound receiving) after updated main and green CI are confirmed. All 18 batch identifiers are unique in the T5 preflight; no identifier was rewritten. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
