# CR-024 Tranche 5 batch 34 findings: ERP revenue, integration, statutory reporting, invoice capture, tax and matching boundaries

Review date: 2026-12-30. Scope: ERP Tranche 5 batch 34: revenue recognition, standards-based integration, statutory reporting, supplier invoice capture, tax determination and reporting, and three-way matching.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 15 partial / 3 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Microsoft Revenue recognition is capability_only because the source explicitly announces deprecation. SAP WDF-007 and Oracle FI-025 are capability_only for product-master and general-reporting scope respectively. The Ariba-only GR KBA and the older SAP tax-service blog are out_of_scope for their rows. Unavailable, truncated, loading-only and redundant reads are excluded and imply no capability absence.
- 31 unavailable, truncated, loading-only, out-of-scope or otherwise excluded reads do not support claim text. The 33 selected complete first-party reads passed 104 normalized exact-phrase checks. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Revenue Recognition

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-revenue-recognition`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal-application consumer; located project-contract and sales-order revenue procedures do not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Perform revenue recognition on contracts.
- Protocol and contract: Oracle describes project-contract billing and Revenue Management calculations. SAP describes contract assets, contract liabilities and sales-order performance obligations. Microsoft describes revenue schedules and journals but explicitly deprecates the feature. No common file-transfer batch contract is established. No common revenue-contract, performance-obligation, recognition-schedule, journal and posting identifiers, revenue file schema, batch manifest, transfer protocol, acknowledgement or common error contract is established.
- Boundary identity: Oracle and SAP locate scoped revenue-recognition capability. Microsoft locates a deprecated feature only. None verifies one generic declared internal-application revenue file boundary identity.
- Corroboration: Oracle and SAP are partial with project and sales-order qualifications. Microsoft is capability_only because the source states that the feature was deprecated in January 2024 and new users should use subscription billing.
- Material gaps: Revenue-contract correlation, recognition semantics, schedule payloads, file schemas, batch scheduling, internal-application delivery, posting responses and common errors remain unverified. FIN-008 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-FIN-008**: `partial`. Oracle Billing and Revenue describes project contract billing, milestone-driven invoicing and revenue recognition, automatic project contract revenue generation, and work with Oracle Fusion Cloud Financials Revenue Management to automate IFRS 15/ASC 606 revenue recognition calculations. Project invoices flow into Receivables.
    - Limit: Named Oracle Billing and Revenue datasheet and Oracle Fusion Cloud Project Management material evidence is qualified against the generic declared system. The evidence is project-contract specific and does not establish a generic revenue-contract file schema, internal-application batch manifest, transfer protocol, posting response or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Billing and Revenue project contract revenue recognition: https://www.oracle.com/a/ocom/docs/applications/erp/billing-and-revenue-ds.pdf

  - **SAP / S4-FIN-008**: `partial`. SAP describes contract-based revenue recognition at revenue-contract level, IFRS 15 contract liabilities and assets calculated at performance-obligation level, sales orders identified as revenue recognition contracts, line items as distinct performance obligations, and contract liability recording at billing. The calculation job cannot run in a future period in the productive system.
    - Limit: Named SAP S/4HANA Cloud Contract-Based Revenue Recognition and first-party community material evidence is qualified against the generic declared system. The community example is sell-from-stock specific and the calculation job has a current-period restriction. Neither establishes the declared internal-application file-transfer batch schema or common contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP contract-based revenue recognition and IFRS 15 contract balances: https://help.sap.com/docs/SAP_S4HANA_CLOUD/89d896ca9cd64318b1667df5ec00e4b2/e1e621577ffcdd7ae10000000a4450e5.html; https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/revenue-recognition-in-context-of-ifrs-15-asc-606-with-sap-s-4hana-cloud/ba-p/13370755

  - **Microsoft / D3-FIN-008**: `capability_only`. Microsoft describes revenue price allocation, deferred revenue schedules, sales-order revenue recognition and revenue recognition journals. It explicitly states that this functionality was deprecated in January 2024 and that new users should use subscription billing; the revenue journal is not posted immediately.
    - Limit: Named Microsoft Dynamics 365 Finance Revenue recognition material evidence is qualified against the generic declared system. The deprecation is material, so this is capability_only rather than evidence of a current generic declared-system capability. The sources do not establish the declared internal-application file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Revenue recognition overview and setup: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/revenue-recognition-overview; https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/revenue-recognition-setup

### Standards-Based Integration

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-standards-based-integration`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal ERP financial-accounting provider to internal-machine consumer; located generic outbound integrations, product-master IDocs and finance-operations integration patterns do not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute standards-based outbound integrations.
- Protocol and contract: Workday describes outbound data delivery and standards-based SOAP APIs. SAP describes product-master IDoc replication to Order Management foundation. Microsoft describes OData, asynchronous export and batch-job APIs. No common financial-accounting REST contract is established. No common integration-run, business-document, message, endpoint and correlation identifiers, outbound request schema, REST resource, response payload, idempotency rule or common error contract is established.
- Boundary identity: Workday and Microsoft locate direct but generic integration capability. SAP locates product-master and order-management capability only. None verifies one generic declared financial-accounting internal-machine boundary identity.
- Corroboration: Workday and Microsoft are partial with cross-product and job-api qualifications. SAP is capability_only because its complete read addresses product-master replication to SAP Order Management foundation rather than the declared financial-accounting boundary.
- Material gaps: Outbound business semantics, financial-document correlation, REST resources, payloads, idempotency, delivery acknowledgements and common errors remain unverified. WDF-007 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-WDF-007**: `partial`. Workday describes two-way integrations, outbound data provision and transformation, delivery of employee, payroll or budget data to external systems, large-volume export, standardized web services, an open standards-based SOAP API with WSDL and XML schemas, and synchronous request-response SOAP transport.
    - Limit: Named Workday Education integration and Workday Studio material evidence is qualified against the generic declared system. The examples are cross-product and include payroll rather than a financial-accounting contract. They do not establish the declared internal-machine REST resource model, common payload or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday integrations overview and Workday Web Services: https://doc.workday.com/workday-education/en-us/course-manuals/creating-and-securing-integrations/workday-integrations-overview.html; https://doc.workday.com/workday-education/en-us/course-manuals/creating-integrations-using-workday-studio/using-workday-web-services.html

  - **SAP / S4-WDF-007**: `capability_only`. SAP describes product master data replication from an SAP back-end system to SAP Order Management foundation using SAP Cloud Integration, IDoc configuration, RFC target iFlow determination, and outbound MATMAS and ARTMAS parameters.
    - Limit: Named SAP S/4HANA Settings for IDocs and SAP Order Management foundation integration material evidence is qualified against the generic declared system. This is product-master and order-management evidence, not financial-accounting standards-based outbound integration. It supports capability_only and does not establish the declared internal-machine REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP S/4HANA Settings for IDocs product master replication: https://help.sap.com/docs/SAP_Order_Management_Foundation/95fb0d8e21b9460b8e4690ebbc667d92/541f3527f5a44d68bc9c63c916b84016.html

  - **Microsoft / D3-WDF-007**: `partial`. Microsoft describes OData and custom synchronous services, asynchronous batch data APIs for large-volume imports and exports, caller polling for import or export status, a version-10.0.22 batch OData API for requeuing jobs, and business-event notifications for batch job states.
    - Limit: Named Microsoft Dynamics 365 finance and operations integration and Batch OData API material evidence is qualified against the generic declared system. The batch OData example addresses job requeuing rather than a financial-accounting outbound business document. The evidence does not establish one declared internal-machine REST request-response contract or common schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft finance and operations integration patterns and Batch OData API: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/integration-overview; https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-odata-api

### Statutory Reporting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-statutory-reporting`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal ERP financial-accounting provider to internal-analyst consumer; located statutory report submission, configurable electronic formats and general financial reporting do not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Extract statutory financial reporting dataset; Run regulatory electronic reporting configurations; Validate electronic invoice output (EDI/IDoc).
- Protocol and contract: SAP describes creation, generation and submission of statutory reports. Microsoft describes regulatory electronic formats and configuration packages. Oracle describes general financial reports and SOX controls. No common statutory dataset or file-transfer batch contract is established. No common legal-entity, reporting-period, statutory-report, regulatory-format, electronic-invoice and submission identifiers, dataset schema, batch manifest, internal-analyst delivery protocol, acknowledgement or common error contract is established.
- Boundary identity: SAP and Microsoft locate direct but scoped statutory-reporting capability. Oracle locates general reporting and compliance-control capability only. None verifies one generic declared internal-analyst statutory file boundary identity.
- Corroboration: SAP and Microsoft are partial with deployment, country and configurable-format qualifications. Oracle is capability_only because the saved reads address general financial reporting and SOX controls rather than the declared statutory dataset and electronic-invoice output.
- Material gaps: Statutory dataset semantics, jurisdiction and period correlation, electronic-invoice output, file schemas, batch scheduling, internal-analyst delivery, submission acknowledgements and common errors remain unverified. FI-025 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-025**: `partial`. SAP describes statutory reporting as a global compliance solution to create, generate and submit statutory reports to authorities on time and in the correct format, supporting complex and changing legal requirements.
    - Limit: Named SAP S/4HANA on-premise Statutory Reporting material evidence is qualified against the generic declared system. Deployment and country-report scope are not a common statutory dataset or electronic-invoice schema. The evidence does not establish the declared internal-analyst file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP S/4HANA Statutory Reporting: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cc1da1e1e364fadb9b1af653a9597d2/4975ec570b01f032e10000000a441470.html

  - **Microsoft / D3-FI-025**: `partial`. Microsoft describes configurable regulatory electronic reporting and payments, incoming and outgoing electronic documents for country and regional legal requirements, TEXT, XML, JSON, PDF, Word, Excel and OPENXML formats, statutory country-specific documents, and export of ER configurations as XML packages.
    - Limit: Named Microsoft Dynamics 365 Electronic reporting overview and configuration-lifecycle material evidence is qualified against the generic declared system. Configurable formats and configuration packages do not establish a common statutory reporting dataset, EDI or IDoc invoice-output schema, internal-analyst batch manifest or transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Electronic reporting overview and configuration lifecycle: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/general-electronic-reporting; https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/general-electronic-reporting-manage-configuration-lifecycle

  - **Oracle / OFU-FI-025**: `capability_only`. Oracle describes Financial Reporting Center report types, General Ledger balances-based financial reports, scheduled Analytics Publisher reports, and Financial Reporting Compliance for internal assessments and SOX control certifications.
    - Limit: Named Oracle Fusion Cloud Financials 26C Financial Reporting Center and Oracle Financial Reporting Compliance datasheet evidence is qualified against the generic declared system. These are general reporting and SOX-control capabilities, not the declared statutory dataset, regulatory electronic reporting configuration or EDI invoice output. Oracle is capability_only, and no internal-analyst batch file contract is established. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Financial Reporting Center and Financial Reporting Compliance: https://docs.oracle.com/en/cloud/saas/financials/26c/faiah/overview-of-financial-reporting-center.html; https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financial-reporting-compliance-cloud-ds.pdf

### Supplier Invoice Capture

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-supplier-invoice-capture`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal-application consumer; located supplier-invoice API error guidance, OCR capture, data packages, invoice imaging and file import do not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Capture and post supplier invoice; Create purchase requisition and sourcing request; Register vendor invoice in invoice register.
- Protocol and contract: SAP documents a supplier-invoice REST API through an error case. Microsoft describes digital-image capture and a standard metadata interface. Oracle describes invoice imaging and FBDI file import. No common capture-and-post REST contract is established. No common supplier-invoice, purchase-order, requisition, sourcing-request, attachment and posting identifiers, capture request schema, REST resource, posting response, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate supplier-invoice capture capability, but error-specific API guidance, OCR and data packages, and email imaging and file import do not verify one generic declared internal-application REST boundary identity.
- Corroboration: All three publishers are partial. SAP evidence is error-specific, Microsoft has header-only attachment limits, and Oracle evidence uses image, email and file-import channels rather than the declared REST direction.
- Material gaps: Capture-and-post semantics, purchase-requisition and sourcing-request coverage, invoice and attachment correlation, REST resources, idempotency, posting responses and common errors remain unverified. FI-001 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-001**: `partial`. SAP S/4HANA Cloud Public Edition documents posting a supplier invoice through the REST API API_SUPPLIERINVOICE_PROCESS_SRV with purchase-order-referenced line items and a POST request. The saved KBA explains that a missing or mismatched PurchaseOrderQuantityUnit prevents invoice creation and must match the purchase-order unit.
    - Limit: Named SAP Knowledge Base Article 3754833 for SAP S/4HANA Cloud Public Edition evidence is qualified against the generic declared system. This is an error-specific API read, not a complete capture-and-post contract. It does not establish common invoice-capture semantics, purchase-requisition or sourcing-request coverage, idempotency or common errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP KBA 3754833 supplier invoice REST API posting: https://userapps.support.sap.com/sap/support/knowledge/en/3754833

  - **Microsoft / D3-FI-001**: `partial`. Microsoft Invoice capture automatically creates vendor invoices from digital invoice images and supports review, correction, validation and transfer to Dynamics 365 Finance. A separate standard interface accepts invoice header, line and attachment metadata in data packages, with exception processing; attachments are header-only.
    - Limit: Named Microsoft Dynamics 365 Finance Invoice capture and invoice automation material evidence is qualified against the generic declared system. OCR capture and data-package import do not establish one declared REST request-response resource, common capture-and-post schema, purchase-requisition or sourcing-request semantics, idempotency or error contract. Header-only attachment support is material. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Invoice capture and vendor invoice automation: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/invoice-capture-overview; https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoice-automation

  - **Oracle / OFU-FI-001**: `partial`. Oracle describes integrated invoice imaging with scanned-image import, intelligent character recognition, automatic invoice creation and exception routing. It also describes FBDI import from Payables open interface tables using predefined templates and the Load Interface File for Import process, followed by validation and error correction.
    - Limit: Named Oracle Fusion Cloud Financials 26D integrated invoice imaging and Payables Standard Invoice Import material evidence is qualified against the generic declared system. Email image processing and file-based import do not verify the declared REST request-response direction or a common internal-application capture schema. Purchase-requisition and sourcing-request coverage, idempotency and common errors remain unverified. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle integrated invoice imaging and Payables Standard Invoice Import: https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-payables-standard-invoice-import-data-is-processed.html; https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-integrated-invoice-imaging-works-for-oracle-cloud.html

### Tax Determination & Reporting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-tax-determination-reporting`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal-application consumer; located sales-tax settlement, request-response tax services, country and partner-specific calculation, and rules-engine determination do not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute sales tax calculation and reporting; Execute tax determination via tax rules engine; Post sales tax and run tax reporting.
- Protocol and contract: Microsoft describes sales-tax reporting and a request-response Tax Calculation service. SAP describes country reports, purchase-order tax-code determination and U.S. external partner calculation. Oracle describes rules-based tax determination and reporting registration. No common batch file contract is established. No common tax-code, jurisdiction, tax-registration, transaction, reporting-period and posting identifiers, tax dataset schema, batch manifest, file-transfer protocol, posting response or common error contract is established.
- Boundary identity: All three publishers locate tax determination or reporting capability, but request-response services, country and partner scopes, and rules-engine procedures do not verify one generic declared internal-application batch boundary identity.
- Corroboration: All three publishers are partial. Microsoft evidence is request-response rather than batch, SAP evidence is country, purchase-order and U.S.-partner specific, and Oracle evidence is release-specific rules material.
- Material gaps: Tax determination and reporting correlation, jurisdiction and period semantics, file schemas, batch scheduling, internal-application delivery, posting responses and common errors remain unverified. FOL-007 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-FOL-007**: `partial`. Microsoft describes indirect-tax calculation and documentation during purchase and sales transactions, sales tax codes with rates and calculation rules, regulated-interval reporting and settlement, and a configurable Tax Calculation engine that determines tax groups and codes. The tax calculation client sends a request and the service returns the tax result.
    - Limit: Named Microsoft Dynamics 365 Finance Sales tax overview and Tax Calculation material evidence is qualified against the generic declared system. The tax service evidence is request-response, while the declared boundary is file-transfer batch. No common batch file schema, report dataset, posting response or error contract is established. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Sales tax overview and Tax Calculation: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/indirect-taxes-overview; https://learn.microsoft.com/en-us/dynamics365/finance/localizations/global/global-tax-calcuation-service-overview

  - **SAP / S4-FOL-007**: `partial`. SAP describes country-specific FI-CA tax reports, purchase-order tax-code determination by reference item, contract, quotation, info record or manual entry, and U.S. external sales and use tax calculation through a standard interface with external tax partners. Tax liabilities posting is customer-configuration dependent.
    - Limit: Named SAP S/4HANA Tax Reporting, KBA 3790614 and first-party community external U.S. tax calculation material evidence is qualified against the generic declared system. The reports are country-specific, the KBA is purchase-order specific, and the external calculation evidence is U.S. and partner specific. None establishes the declared internal-application file-transfer batch tax dataset or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP tax reporting, purchase-order determination and external U.S. tax calculation: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/b2d44c1091094b5a810c2a879ee95522/820bf954bd3cb36ce10000000a44176d.html; https://userapps.support.sap.com/sap/support/knowledge/en/3790614; https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/automating-u-s-sales-amp-use-tax-calculation-with-external-partner/ba-p/12827322

  - **Oracle / OFU-FOL-007**: `partial`. Oracle describes tax determination from transaction header and line information, candidate-tax applicability using direct rate, place-of-supply and jurisdiction rules, tax calculation from derived rates and taxable bases, and determination of a valid tax registration used for reporting.
    - Limit: Named Oracle Fusion Cloud Financials 26D Implementing Tax and 26C Using Tax material evidence is qualified against the generic declared system. Rules-engine evidence does not establish the declared file-transfer batch direction, common tax-report file schema, batch manifest, posting response or error contract. Release-specific material is not current-release proof. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle tax determination process and tax calculation rules: https://docs.oracle.com/en/cloud/saas/financials/26d/faitx/tax-determination-process.html; https://docs.oracle.com/en/cloud/saas/financials/26c/fautx/tax-calculation-on-transactions.html

### Three-Way Matching

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-three-way-matching`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal-application consumer; located GR-based invoice verification, invoice-matching policies and tolerance holds do not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Perform three-way invoice-to-PO matching.
- Protocol and contract: SAP describes goods-receipt-based invoice verification and an Ariba error case. Microsoft describes invoice, purchase-order and product-receipt matching policies. Oracle describes matching tolerances, validation and holds. No common REST matching contract is established. No common invoice, purchase-order, receipt, match-run, tolerance and hold identifiers, matching request schema, REST resource, decision response, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate three-way matching capability, but procurement blog and error evidence, UI policies, and tolerance procedures do not verify one generic declared internal-application REST boundary identity.
- Corroboration: All three publishers are partial. SAP evidence is procurement and Ariba-error specific, Microsoft evidence is UI and policy based, and Oracle evidence addresses tolerances and holds rather than a common matching API.
- Material gaps: Matching request and decision semantics, invoice-PO-receipt correlation, REST resources, payloads, idempotency, posting responses and common errors remain unverified. FI-002 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-002**: `partial`. SAP describes GR-based invoice verification in which goods receipt determines invoice-proposal quantities and amounts, invoice items link to goods receipts, and the flag triggers tolerance checks. An S/4HANA Cloud Public Edition KBA records an Ariba invoice exceeding delivered quantity and a failed 3-way match.
    - Limit: Named SAP first-party community GR-based IV material and KBA 3845589 evidence is qualified against the generic declared system. The blog is procurement-specific and the KBA is an Ariba integration error case with separate duplicate-invoice behavior. They do not establish a generic REST request-response matching contract, common payload, idempotency or error semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP GR-based invoice verification and S/4HANA 3-way match KBA: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/gr-based-iv-why-is-that-so-important-on-procurement-invoices/ba-p/13561350; https://userapps.support.sap.com/sap/support/knowledge/en/3845589

  - **Microsoft / D3-FI-002**: `partial`. Microsoft defines accounts payable invoice matching across vendor invoice, purchase order and product receipt information. Three-way matching compares invoice and purchase-order prices and invoice and product-receipt quantities within tolerances, and a passed matching line can be posted.
    - Limit: Named Microsoft Dynamics 365 Finance Accounts payable invoice matching overview and Three-way matching policies evidence is qualified against the generic declared system. UI and policy evidence does not establish the declared REST resources, common matching request and response schema, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Accounts payable invoice matching and Three-way matching policies: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching; https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/three-way-matching-policies

  - **Oracle / OFU-FI-002**: `partial`. Oracle describes invoice tolerances for variances against purchase orders, validation of matched invoices within defined tolerances, received-quantity checks, matching holds, and the requirement to validate an invoice before payment or accounting entries.
    - Limit: Named Oracle Fusion Cloud Financials 26D Using Payables Invoice to Pay invoice-tolerance and validation material evidence is qualified against the generic declared system. Tolerance and hold evidence does not establish the full declared REST request-response matching operation, common invoice-PO-receipt identifiers, payload schema, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Payables invoice tolerances and validation: https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/invoice-tolerances.html; https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-invoices-are-validated.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.oracle.com/en/cloud/saas/financials/26d/fafrm/overview-of-revenue-management.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/fafrm/customer-contracts.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/89d896ca9cd64318b1667df5ec00e4b2/ca26127df13545f98f38f2b108dfcefa.html | loading_only | The saved read is loading-only or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.workday.com/pdf/datasheets/datasheet-workday-cloud-connect-platform.pdf | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-best-practices/s4cld-api/integration-scenarios | loading_only | The saved read is loading-only or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/r/95fb0d8e21b9460b8e4690ebbc667d92/Cloud/en-US/541f3527f5a44d68bc9c63c916b84016.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/workday-education/en-us/course-manuals/creating-integrations-using-workday-orchestrate/web-services-and-api-integrations.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/output-management-in-sap-s-4hana/ba-p/13492419 | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/sap_s4hana_on-premise/af9ef57f504840d2b81be8667206d485/4f3b902bd8ed1616e10000000a42189b.html | loading_only | The saved read is loading-only or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-best-practices/administration-guide-to-implementation-of-sap-s-4hana-cloud-private-edition-2023-with-sap-best-practices/configuring-setup-of-idoc-communication-with-setup-reports | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/3854b753128eb44ce10000000a174cb4.html | loading_only | The saved read is loading-only or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8308e6d301d54584a33cd04a9861bc52/d736578415a340cba84b944798a699b5.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/4de200b26d5d42bbacae69c6bf6b9923/fb15635742dced74e10000000a4450e5.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/ocuar/financial-reporting-solutions.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26c/faugf/turnover-reporting.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26c/faugf/prerequisites-for-ereporting.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/sap_s4hana_on-premise/83fb257602634259bf40b22d80c1f563/f9a3be415cac429b8689038f69452faa.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/bb9f1469daf04bd894ab2167f8132a1a/7bc52558ef790a02e10000000a44147b.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/invoice-verification-for-retail-5fn-ar/create-supplier-invoice-with-reference-to-purchase-order-using-api | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/farfa/api-payables-interface-invoices.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/considerations-for-creating-invoices-in-a-spreadsheet.html | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/60a09f68f2444ceca31dcac2e7017945/63b1cc99d7ce43a8b77f7ece3c323cc0.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/fautx/tax-reconciliation-and-audit-reports.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/sap_s4hana_cloud/32da8359c8ee4e8b8e8c5e15cacba5aa/8caab6abea424921b35d9c44906faee5.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/sap_s4hana_cloud/0fa84c9d9c634132b7c4abb9ffdd8f06/914fd7531a4d424de10000000a174cb4.html | loading_only | The saved read is loading-only or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26c/fautx/tax-determination-in-tax-simulator.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/tax-service-calculate-indirect-taxes-in-sap-s-4hana-cloud-and-on-premise/ba-p/13428372 | out_of_scope | The saved full read explicitly says it concerns an older product version and points to newer integration material. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/CENTRAL_INVOICE_MANAGEMENT/2d22ad0ea68d496fb12869ecf4761972/01a6fdbb9d90465090bb15c3deb6628c.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/af9ef57f504840d2b81be8667206d485/ab6fb6531de6b64ce10000000a174cb4.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3182255 | out_of_scope | The saved full read concerns SAP Ariba Buying and Invoicing rather than the declared SAP S/4HANA system. It supports no claim for this row and no capability absence is inferred. |
| https://help.sap.com/docs/sap_s4hana_on-premise/e72f747389b340229f7fa343975bfa57/cea9b953495bb44ce10000000a174cb4.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |

## Source appendix

- https://www.oracle.com/a/ocom/docs/applications/erp/billing-and-revenue-ds.pdf
- https://help.sap.com/docs/SAP_S4HANA_CLOUD/89d896ca9cd64318b1667df5ec00e4b2/e1e621577ffcdd7ae10000000a4450e5.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/revenue-recognition-in-context-of-ifrs-15-asc-606-with-sap-s-4hana-cloud/ba-p/13370755
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/revenue-recognition-overview
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/revenue-recognition-setup
- https://doc.workday.com/workday-education/en-us/course-manuals/creating-and-securing-integrations/workday-integrations-overview.html
- https://doc.workday.com/workday-education/en-us/course-manuals/creating-integrations-using-workday-studio/using-workday-web-services.html
- https://help.sap.com/docs/SAP_Order_Management_Foundation/95fb0d8e21b9460b8e4690ebbc667d92/541f3527f5a44d68bc9c63c916b84016.html
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/integration-overview
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/batch-odata-api
- https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/3cc1da1e1e364fadb9b1af653a9597d2/4975ec570b01f032e10000000a441470.html
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/general-electronic-reporting
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/analytics/general-electronic-reporting-manage-configuration-lifecycle
- https://docs.oracle.com/en/cloud/saas/financials/26c/faiah/overview-of-financial-reporting-center.html
- https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financial-reporting-compliance-cloud-ds.pdf
- https://userapps.support.sap.com/sap/support/knowledge/en/3754833
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/invoice-capture-overview
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoice-automation
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-payables-standard-invoice-import-data-is-processed.html
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-integrated-invoice-imaging-works-for-oracle-cloud.html
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/indirect-taxes-overview
- https://learn.microsoft.com/en-us/dynamics365/finance/localizations/global/global-tax-calcuation-service-overview
- https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/b2d44c1091094b5a810c2a879ee95522/820bf954bd3cb36ce10000000a44176d.html
- https://userapps.support.sap.com/sap/support/knowledge/en/3790614
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/automating-u-s-sales-amp-use-tax-calculation-with-external-partner/ba-p/12827322
- https://docs.oracle.com/en/cloud/saas/financials/26d/faitx/tax-determination-process.html
- https://docs.oracle.com/en/cloud/saas/financials/26c/fautx/tax-calculation-on-transactions.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/gr-based-iv-why-is-that-so-important-on-procurement-invoices/ba-p/13561350
- https://userapps.support.sap.com/sap/support/knowledge/en/3845589
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/accounts-payable-invoice-matching
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/three-way-matching-policies
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/invoice-tolerances.html
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-invoices-are-validated.html

## Coverage and handoff

Coverage becomes 224 reviewed / 403 unreviewed / 672 vendor-source rows. T5 is 30/98 reviewed; enterprise-resource-planning-erp-system 30/98. Batch 35 should review the next 6 T5 records (benefits enrollment, employee master data, employee self-service portal, leave and accrual administration, organization assignment, payroll accounting interface) after updated main and green CI are confirmed. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
