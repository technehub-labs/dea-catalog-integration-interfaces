# CR-024 Tranche 5 batch 44 findings: ERP availability, sales analytics, order creation, demand collaboration and receiving boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 44: product availability, sales analytics dashboard, sales information system, sales order creation, demand signal collaboration, and inbound receiving.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 17 partial / 1 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- S4-SD-002, OFU-SD-002 and D3-SD-002 each have exactly two T5 memberships, Product Availability and Sales Analytics Dashboard. Both records are reviewed in this batch, completing their exact two-record membership review without identifier rewrites; maintainer/owner review remains required.
- S4-SCM-001, OFU-SCM-001 and D3-SCM-001 each have four T5 memberships: Demand Signal Collaboration, Order Orchestration, Supplier Collaboration Portal and Supply Chain Control Tower. Only Demand Signal Collaboration is in batch 44; the other three remain not_reviewed, so this collision review remains open and no membership is treated as approval.
- Microsoft Demand Signal Collaboration is capability_only because the complete read supports internal collaborative demand planning, external forecast signals and forecast export, rather than the declared supplier/partner event-subscription operation. Excluded reads support no claim and imply no absence.
- Product Availability and Sales Analytics Dashboard intentionally reuse the same three declared identifiers across two distinct boundaries. The 18 vendor rows therefore contain 15 unique identifiers; no identifier was rewritten or counted as an additional independent publisher.

## Record assessments

### Product Availability

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-product-availability`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located product availability evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Check product availability (ATP).
- Protocol and contract: SAP, Oracle and Microsoft locate scoped product availability capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common product availability identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped product availability capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-SD-002 has 2 T5 records (sales-order-management-product-availability, sales-order-management-sales-analytics-dashboard); OFU-SD-002 has 2 T5 records (sales-order-management-product-availability, sales-order-management-sales-analytics-dashboard); D3-SD-002 has 2 T5 records (sales-order-management-product-availability, sales-order-management-sales-analytics-dashboard). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-002**: `partial`. SAP describes background product-availability checks at sales-order and delivery level, requested-date evaluation, and quantity reservation after the check.
    - Limit: The release-specific SAP Community walkthrough does not establish the declared internal-application REST request-response direction, a common ATP payload, or current-release behavior. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Product Availability Check in SAP S/4HANA Cloud Sales: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/product-availability-check-in-sap-s-4hana-cloud-sales/ba-p/13516099

  - **Oracle / OFU-SD-002**: `partial`. Oracle Order Promising describes Check Availability, availability options, supply review, and scheduling before changes are committed.
    - Limit: The named Order Promising work-area procedure does not verify a generic declared REST resource, provider-consumer direction, or common availability contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Using Order Promising: https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fascp/check-availability.html

  - **Microsoft / D3-SD-002**: `partial`. Microsoft describes order promising and ATP quantities and dates using uncommitted inventory, lead times, planned receipts and issues.
    - Limit: The Supply Chain Management calculation guidance does not establish the declared mixed Dynamics 365 boundary or a cross-product REST request-response schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Order promising - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/sales-marketing/delivery-dates-available-promise-calculations

### Sales Analytics Dashboard

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-sales-analytics-dashboard`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located sales analytics dashboard evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Serves sales performance dashboards and KPIs.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped sales analytics dashboard capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common sales analytics dashboard identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped sales analytics dashboard capability. None verifies one generic declared internal-analyst rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-SD-002 has 2 T5 records (sales-order-management-product-availability, sales-order-management-sales-analytics-dashboard); OFU-SD-002 has 2 T5 records (sales-order-management-product-availability, sales-order-management-sales-analytics-dashboard); D3-SD-002 has 2 T5 records (sales-order-management-product-availability, sales-order-management-sales-analytics-dashboard). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-002**: `partial`. SAP My Sales Overview groups actionable sales-data cards in a dashboard and includes open quotations, open sales orders and incoming-order comparisons.
    - Limit: The SAP S/4HANA Cloud 2302.1 app walkthrough does not verify the declared internal-analyst REST request-response interface or a common dashboard API. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Sales in SAP S/4HANA Cloud, Public Edition 2302.1 - My Sales Overview app: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sales-in-sap-s-4hana-cloud-public-edition-2302-1-my-sales-overview-app/ba-p/13562051

  - **Oracle / OFU-SD-002**: `partial`. Oracle Sales Analytics describes sales-pipeline and sales-performance visibility, prebuilt data models and more than 150 metrics.
    - Limit: The named Oracle Sales Analytics and BI Applications datasheet is not proof of current Fusion Cloud behavior or the generic declared dashboard boundary. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Sales Analytics Data Sheet: https://www.oracle.com/a/ocom/docs/applications/siebel/ds-sales-analytics.pdf

  - **Microsoft / D3-SD-002**: `partial`. Microsoft Dynamics 365 Sales provides prebuilt dashboards, including Sales Performance Dashboard with pipeline and detailed performance metrics.
    - Limit: The Sales Hub and Sales Professional dashboard guidance does not establish one internal-analyst REST request-response contract across the declared Dynamics 365 products. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Gain insights with dashboards: https://learn.microsoft.com/en-us/dynamics365/sales/dashboards

### Sales Information System

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-sales-information-system`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located sales information system evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Run sales information system reporting.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped sales information system capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common sales information system identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped sales information system capability. None verifies one generic declared internal-analyst rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-014**: `partial`. SAP describes embedded real-time Sales Monitoring and Analytics across core sales processes, with performance analysis by product, customer and month.
    - Limit: The older embedded-analytics article does not verify the declared internal-analyst REST request-response boundary, current-release behavior, or a common reporting payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Embedded Predictive Analytics in SAP S/4HANA Sales: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/embedded-predictive-analytics-in-sap-s-4hana-sales/ba-p/13370171

  - **Oracle / OFU-SD-014**: `partial`. Oracle describes prebuilt transactional-BI subject areas for custom analytics, historical transactional reporting, and sales-team Reports and Analytics access.
    - Limit: The subject-area guide supports reporting capability but does not establish the declared REST interface, a sales-information-system resource, or response schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Subject Areas for Transactional Business Intelligence: https://docs.oracle.com/en/cloud/saas/sales/faoec/overview.html

  - **Microsoft / D3-SD-014**: `partial`. Microsoft Business Central provides built-in sales reports for print and Excel analysis, including customer/item sales trends and discount analysis.
    - Limit: The named Business Central reporting guidance does not verify the generic declared internal-analyst REST request-response interface or cross-product reporting contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Sales report overview - Business Central: https://learn.microsoft.com/en-us/dynamics365/business-central/sales-reports

### Sales Order Creation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-sales-order-creation`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located sales order creation evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Create sales order from customer request.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped sales order creation capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common sales order creation identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped sales order creation capability. None verifies one generic declared mixed rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-001**: `partial`. SAP demonstrates creating and updating sales orders from SAP BTP through the Sales Order (A2X) OData V2 API and reading the create response.
    - Limit: The named SAP BTP and OData V2 sample does not establish the declared mixed-consumer boundary, common customer-request payload, idempotency, or cross-vendor errors. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Calling the Sales Order (A2X) OData V2 API from BTP Using a Service Consumption Model: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/calling-the-sales-order-a2x-odata-v2-api-from-btp-using-a-service/ba-p/13973685

  - **Oracle / OFU-SD-001**: `partial`. Oracle Fusion Cloud Order Management supports direct order entry and orders received from external sources for modification and fulfillment.
    - Limit: The datasheet describes order capture and fulfillment capability but does not verify the declared REST resource, request-response schema, or common boundary identity. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Order Management Cloud Data sheet: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-order-management-cloud-ds.pdf

  - **Microsoft / D3-SD-001**: `partial`. Microsoft Dynamics 365 Sales describes creating orders from quotes or customer requests and saving the order record with products and addresses.
    - Limit: The UI procedure does not establish the declared mixed-consumer REST request-response interface or a common sales-order creation payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create Sales Orders from Quotes or Customer Requests: https://learn.microsoft.com/en-us/dynamics365/sales/create-edit-order-sales

### Demand Signal Collaboration

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-supply-chain-management-demand-signal-collaboration`.
- Declared boundary: `message-topic` / `external-partner` / `event-subscribe`; Declared consumer class external-partner; located demand signal collaboration evidence does not verify one declared message-topic event-subscribe provider-consumer direction..
- Pinned offering: Service contract of the Supply Chain Management sub-system of a Enterprise Resource Planning (ERP) System: Shares demand signals with suppliers and partners.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped demand signal collaboration capability through named product, API, suite or application evidence. No common message-topic event-subscribe contract is established. Common demand signal collaboration identifiers, message-topic resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped demand signal collaboration capability. None verifies one generic declared external-partner message-topic event-subscribe boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: OFU-SCM-001 has 4 T5 records (supply-chain-management-demand-signal-collaboration, supply-chain-management-order-orchestration, supply-chain-management-supplier-collaboration-portal, supply-chain-management-supply-chain-control-tower); S4-SCM-001 has 4 T5 records (supply-chain-management-demand-signal-collaboration, supply-chain-management-order-orchestration, supply-chain-management-supplier-collaboration-portal, supply-chain-management-supply-chain-control-tower); D3-SCM-001 has 4 T5 records (supply-chain-management-demand-signal-collaboration, supply-chain-management-order-orchestration, supply-chain-management-supplier-collaboration-portal, supply-chain-management-supply-chain-control-tower). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-SCM-001**: `partial`. Oracle Supply Chain Collaboration describes sharing order forecasts with suppliers and receiving commitments through spreadsheets, online entry, B2B messages or web services.
    - Limit: The named collaboration platform and multiple interaction channels do not establish one declared message-topic event-subscribe boundary or common demand-signal event. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Supply Chain Collaboration: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-supply-chain-collaboration-cloud-ds.pdf

  - **SAP / S4-SCM-001**: `partial`. SAP Business Network Planning Collaboration describes digital sharing of forecasts and demand plans with trading partners and real-time supplier forecast commitments.
    - Limit: The named SAP Business Network evidence does not verify the declared external-partner message-topic event-subscribe contract, event schema, or generic S/4HANA boundary. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: What is SAP Business Network Planning Collaboration ?: https://community.sap.com/t5/spend-management-blog-posts-by-sap/what-is-sap-business-network-planning-collaboration/ba-p/13556437

  - **Microsoft / D3-SCM-001**: `capability_only`. Microsoft describes collaborative demand planning, external forecast signals, Teams-based planning communication and forecast export to external systems.
    - Limit: The complete read addresses adjacent demand-planning and export capability, not supplier or partner demand-signal sharing through the declared external-partner event subscription; no absence is inferred. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Demand planning home page - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/demand-planning/demand-planning-home-page

### Inbound Receiving

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-supply-chain-management-inbound-receiving`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located inbound receiving evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Supply Chain Management sub-system of a Enterprise Resource Planning (ERP) System: Manage receiving and putaway of inbound shipments.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped inbound receiving capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common inbound receiving identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped inbound receiving capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-SCM-004**: `partial`. Oracle Cloud Inventory Management describes inbound receiving, inspection and putting goods away, with inbound-shipment visibility.
    - Limit: The named Inventory Management datasheet does not verify the declared REST resource, request-response schema, or generic cross-vendor receiving boundary. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Cloud Inventory Management Datasheet: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-inventory-management-cloud-ds.pdf

  - **SAP / S4-SCM-004**: `partial`. SAP describes the inbound delivery as the central object supporting putaway, packing, transportation and goods receipt.
    - Limit: The S/4HANA Delivery Management procedure does not establish the declared internal-application REST request-response direction or a common receiving payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Creating and Processing Inbound Deliveries | SAP Help Portal: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c7894a248ca14f74aca67f97528e5ad7/f176b6535fe6b74ce10000000a174cb4.html

  - **Microsoft / D3-SCM-004**: `partial`. Microsoft Business Central describes warehouse receipts for multiple inbound orders and put-away documents that direct received items to designated bins.
    - Limit: The named Business Central advanced-warehousing walkthrough does not establish the declared Dynamics 365 REST request-response interface or common receiving contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Receiving and Putting Away in Advanced Warehousing - Business Central: https://learn.microsoft.com/en-us/dynamics365/business-central/walkthrough-receiving-and-putting-away-in-advanced-warehousing

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/2bba750d1e124e1ea2a039bb1cd9b6c5/2c24bf53d25ab64ce10000000a174cb4.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/e43f9756c5708251e10000000a4450e5.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/e49cb853dcfcb44ce10000000a174cb4.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/03c04db2a7434731b7fe21dca77440da/641bd0dc16bf406684ca2c614322c15e.html | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://help.sap.com/docs/SAP_SUPPLY_CHAIN_MANAGEMENT/28dc43a3ff8c4238824f18ace3119792/198f4abed37011da2b24000f20dac9ef.html?version=7.0.2 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/inbound-load-handling | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/21d/fascp/order-promising-rules.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/analytics/24r2/fascm/chapter-prebuilt.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/sales/facaa/index.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/fasrp/op-salesordersfororderhub-post.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-management/21d/faucc/manage-supply-collaboration.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/famli/using-receiving.pdf | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sales-in-sap-s-4hana-cloud-public-edition-2402/ba-p/13592848 | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/analytics/21r3/fascm/chapter-prebuilt.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/analytics/26r3/fawug/overview-dashboards.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/sales/21c/facaa/subject-areas.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faiom/search-and-apply-actions-on-sales-orders.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25a/faspf/publish-order-forecasts-to-suppliers.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26b/faims/ingestion-setup-for-receive-goods-and-put-aways.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://www.oracle.com/a/ocom/docs/oracle-fusion-erp-analytics-datasheet-2020.pdf | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |

## Source appendix

- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/product-availability-check-in-sap-s-4hana-cloud-sales/ba-p/13516099
- https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25c/fascp/check-availability.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/sales-marketing/delivery-dates-available-promise-calculations
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sales-in-sap-s-4hana-cloud-public-edition-2302-1-my-sales-overview-app/ba-p/13562051
- https://www.oracle.com/a/ocom/docs/applications/siebel/ds-sales-analytics.pdf
- https://learn.microsoft.com/en-us/dynamics365/sales/dashboards
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/embedded-predictive-analytics-in-sap-s-4hana-sales/ba-p/13370171
- https://docs.oracle.com/en/cloud/saas/sales/faoec/overview.html
- https://learn.microsoft.com/en-us/dynamics365/business-central/sales-reports
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/calling-the-sales-order-a2x-odata-v2-api-from-btp-using-a-service/ba-p/13973685
- https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-order-management-cloud-ds.pdf
- https://learn.microsoft.com/en-us/dynamics365/sales/create-edit-order-sales
- https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-supply-chain-collaboration-cloud-ds.pdf
- https://community.sap.com/t5/spend-management-blog-posts-by-sap/what-is-sap-business-network-planning-collaboration/ba-p/13556437
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/demand-planning/demand-planning-home-page
- https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-inventory-management-cloud-ds.pdf
- https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/c7894a248ca14f74aca67f97528e5ad7/f176b6535fe6b74ce10000000a174cb4.html
- https://learn.microsoft.com/en-us/dynamics365/business-central/walkthrough-receiving-and-putting-away-in-advanced-warehousing

## Coverage and handoff

Coverage becomes 284 reviewed / 343 unreviewed / 852 vendor-source rows. T5 is 90/98 reviewed; enterprise-resource-planning-erp-system 90/98. Batch 45 should review the next 6 T5 records (inventory accounting, inventory replenishment planning, lot and serial genealogy, order orchestration, shipping and transportation planning, supplier collaboration portal) after updated main and green CI are confirmed. 6 shared identifiers retain their exact preflight memberships (membership sizes [2, 4]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
