# CR-024 Tranche 5 batch 32 findings: ERP reporting, assets, journals, intercompany, invoice workflow and currency boundaries

Review date: 2026-12-30. Scope: ERP Tranche 5 batch 32: financial statement reporting, fixed asset accounting, general ledger posting, intercompany accounting, invoice to pay workflow, and ledger balancing currency.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 18 partial / 0 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- No target identifier is shared beyond its own record in the pinned T5 population. SAP banking-scope, community-source and Advanced Valuation qualifications remain explicit, Oracle 25D evidence is release-qualified, and no excluded read implies capability absence.
- 40 unavailable, truncated, navigation-only, out-of-scope or otherwise excluded reads do not support claim text. The 29 selected complete first-party reads passed 95 normalized exact-phrase checks. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Financial Statement Reporting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-financial-statement-reporting`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal ERP financial-accounting provider to internal analyst consumer; located statement generators, composite reports, scope-item test procedures and report designers do not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Generate custom report definitions; Generate financial reports in Reporting Center; Generate financial statement and balance sheet.
- Protocol and contract: Workday describes standard financial reports, download and print formats, a financial statement generator and composite income-statement construction. SAP Best Practices describes displaying Balance Sheet/Income Statement and exporting PDF in a banking scope item. Microsoft describes financial report creation, default balance sheets, row definitions and reporting trees. No common file-transfer batch contract is established. No common legal-entity, ledger, statement-version and report identifiers, report-definition schema, statement file, batch manifest, delivery protocol or common error contract is established.
- Boundary identity: All three publishers locate financial-statement capability, but course material, a banking scope-item procedure and product report designers do not verify one generic declared statement-file boundary identity.
- Corroboration: All three publishers are partial. SAP evidence is specific to Accounting Enhancements for Banking. No exact common contract is established.
- Material gaps: Report-definition semantics, statement-version correlation, output schemas, batch scheduling, internal-analyst delivery and common errors remain unverified. WDF-006 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-WDF-006**: `partial`. Workday describes standard financial accounting reports, tabular or graphical display, download and print, a financial statement generator that defines rows and time periods, and composite-report construction of an income statement with columns, rows, subreports and hierarchies.
    - Limit: Named Workday Financial Reporting Administrator Guide and Education course material evidence is qualified against the generic declared system. Course and administrator evidence does not establish current-release behavior, the declared statement-file schema, internal-analyst batch delivery or transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday financial statement generator and composite reporting course: https://doc.workday.com/admin-guide/en-us/financial-management/financial-accounting/financial-reporting/dan1370797220616.html?toc=2.19.2; https://doc.workday.com/workday-education/en-us/course-manuals/advanced-workday-reporting-for-financials/building-a-basic-financial-statement-using-composi.html

  - **SAP / S4-WDF-006**: `partial`. SAP Best Practices describes displaying the financial statement in Balance Sheet/Income Statement (F0708), displaying results for selected and multiple company codes, and exporting the financial statement to PDF.
    - Limit: Named SAP S/4HANA Cloud Public Edition Accounting Enhancements for Banking scope-item material evidence is qualified against the generic declared system. The banking scope-item test procedure does not establish generic cross-scope behavior, custom report-definition payloads or the declared internal-analyst file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Best Practices Balance Sheet / Income Statement: https://help.sap.com/docs/s4hana-cloud-best-practices/accounting-enhancements-for-banking-5nu-gb/balance-sheet-income-statement

  - **Microsoft / D3-WDF-006**: `partial`. Microsoft describes creating, maintaining, deploying and viewing financial statements, 22 default reports, new and modified reports, default balance-sheet reports, row and column definitions, and reporting-tree definitions.
    - Limit: Named Microsoft Dynamics 365 Finance Financial reporting material evidence is qualified against the generic declared system. Report-designer evidence does not establish the declared statement-file schema, internal-analyst batch delivery, common report-definition payload or transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Financial reporting overview and balance sheet reports: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-reporting-getting-started; https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/balance-sheet-financial-reports

### Fixed Asset Accounting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-fixed-asset-accounting`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal application consumer; located asset-category defaults, acquisition and retirement postings, journal transactions and depreciation conventions do not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Manage asset additions, transfers and retirements; Manage fixed asset acquisition and depreciation; Post asset acquisition; Run depreciation calculation and posting.
- Protocol and contract: Oracle describes asset-category depreciation defaults and journal entries for additions, retirements, transfers and other asset transactions. SAP describes Asset Accounting as a subsidiary ledger and lists acquisition, retirement, transfer and depreciation posting apps. Microsoft describes fixed-asset journal transactions, acquisition posting, disposal and depreciation conventions. No common file-transfer batch contract is established. No common asset, book, depreciation-area and transaction identifiers, asset-transaction schema, depreciation file, batch manifest, transfer protocol or common error contract is established.
- Boundary identity: All three publishers locate fixed-asset capability, but category configuration, SAP community configuration guidance and Microsoft journal evidence do not verify one generic declared asset-batch boundary identity.
- Corroboration: All three publishers are partial. SAP evidence is a first-party community configuration guide rather than a common interface specification. No exact common contract is established.
- Material gaps: Asset-transaction and depreciation semantics, book and depreciation-area correlation, file schemas, batch scheduling, posting responses and common errors remain unverified. FIN-007 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-FIN-007**: `partial`. Oracle 26D describes asset categories with depreciation methods and prorate conventions, default depreciation rules, and Asset Cost journal entries for additions, retirements, cost changes, transfers, reclassifications and capitalizations.
    - Limit: Named Oracle Fusion Cloud Financials 26D Implementing Assets material evidence is qualified against the generic declared system. Category and default-rule evidence does not establish the declared asset-transaction file schema, internal-application batch direction or common posting contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 26D Overview of Asset Categories: https://docs.oracle.com/en/cloud/saas/financials/26d/faias/overview-of-asset-categories.html

  - **SAP / S4-FIN-007**: `partial`. SAP describes Asset Accounting as managing and monitoring fixed assets and serving as a subsidiary ledger to the general ledger. Its configuration guide lists Post Asset Acquisition, Post Asset Retirement, Post Transfer and Post Depreciation Manually apps.
    - Limit: Named SAP first-party community Asset Accounting configuration guide for Public Cloud Edition evidence is qualified against the generic declared system. Community configuration guidance does not establish current-release behavior for every deployment, the declared asset batch schema or common file-transfer posting contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Asset Accounting - Configuration Guide for Public Cloud Edition: https://community.sap.com/t5/technology-blog-posts-by-sap/asset-accounting-configuration-guide-for-sap-s-4hana-public-cloud-edition/ba-p/14134075

  - **Microsoft / D3-FIN-007**: `partial`. Microsoft describes fixed-asset transactions through journals and other modules, acquisition posting, disposal transactions, depreciation posting controls, and conventions that determine when and how depreciation is calculated for acquisition and disposal years.
    - Limit: Named Microsoft Dynamics 365 Finance Fixed assets material evidence is qualified against the generic declared system. Journal and convention evidence does not establish the declared internal-application file-transfer batch schema, transfer protocol or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Fixed asset transaction options and depreciation conventions: https://learn.microsoft.com/en-us/dynamics365/finance/fixed-assets/enter-fixed-asset-transactions; https://learn.microsoft.com/en-us/dynamics365/finance/fixed-assets/fixed-asset-depreciation-conventions

### General Ledger Posting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-general-ledger-posting`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal application consumer; located file-based journal import, batch posting, mass journal upload, data entities and journal processing do not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Import and post journal batches; Post accrued expenses and deferrals; Post general ledger voucher; Post manual journal entry.
- Protocol and contract: Oracle 25D describes Journal Import file-based data import and manual or automatic batch posting. SAP describes manual journals, mass upload with an Excel template, verification and approval. Microsoft describes the General journal entity for high-volume import, voucher and batch fields, accrual journal names, automatic reversal and recurring journals. No common REST request-response contract is established. No common ledger, journal-batch, journal-line and voucher identifiers, journal schema, import request, posting response, REST resource, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate journal-import and posting capability, but file-based import, community journal guidance and data-entity evidence do not verify one generic declared REST boundary identity.
- Corroboration: All three publishers are partial. Oracle evidence is release-qualified to 25D and SAP evidence includes release-specific community guidance. No exact common contract is established.
- Material gaps: Journal and voucher correlation, accrual and deferral payloads, posting responses, REST resources, idempotency, import-error semantics and common errors remain unverified. FIN-001 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-FIN-001**: `partial`. Oracle 25D describes uploading external journal data through Journal Import file-based data import and a spreadsheet template. It describes manual and scheduled automatic posting of batches, Import and Post, and the rule that posted journal batches cannot be modified.
    - Limit: Named Oracle Fusion Cloud Financials 25D Using General Ledger material evidence is qualified against the generic declared system. Release-25D file-import and posting evidence does not establish current-release behavior or the declared REST resources, request and response schemas, idempotency or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 25D Journal Import and Journal Posting: https://docs.oracle.com/en/cloud/saas/financials/25d/faugl/how-journal-import-data-is-processed.html; https://docs.oracle.com/en/cloud/saas/financials/25d/faugl/overview-of-journal-posting.html

  - **SAP / S4-FIN-001**: `partial`. SAP describes simpler manual journal entry, Upload General Journal Entries for mass processing of multiple and multi-line journals with an Excel-based template, and journal verification with submission, approval and rejection workflows.
    - Limit: Named SAP first-party community Journal Management material with release-specific references evidence is qualified against the generic declared system. Community and release-specific journal evidence does not establish current-release behavior for every deployment, accrual and deferral payloads or the declared REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Journal Management in SAP S/4HANA: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/journal-management-in-sap-s-4hana/ba-p/13438229

  - **Microsoft / D3-FIN-001**: `partial`. Microsoft describes the General journal entity for creating and updating headers and lines and for high-volume import, journal-batch and voucher fields, accrual-adjustment journal names, automatic reversal, recurring journals and posting simulation.
    - Limit: Named Microsoft Dynamics 365 Finance and Finance & Operations data-entity material evidence is qualified against the generic declared system. Data-entity and interactive journal evidence does not establish the declared REST resources, common journal schema, posting response, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft General journal entity and General journal processing: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/entity-general-journal; https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-journal-processing

### Intercompany Accounting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-intercompany-accounting`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal application consumer; located legal-entity pairs, multi-company journals, matching and reconciliation reports do not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute intercompany accounting postings; Execute intercompany reconciliation; Execute intercompany transaction capture and approval.
- Protocol and contract: Microsoft describes intercompany journals, legal-entity pairs and a single entry posting to multiple companies. SAP describes ICMR matching without ETL, real-time reconciliation, flexible rules and workflow. Oracle describes intercompany receivables and payables reconciliation reports and provider/receiver differences. No common file-transfer batch contract is established. No common legal-entity pair, intercompany transaction, matching-case and reconciliation identifiers, transaction schema, matching file, batch manifest, transfer protocol or common error contract is established.
- Boundary identity: All three publishers locate intercompany capability, but journal setup, cloud matching and reconciliation-report evidence does not verify one generic declared intercompany batch boundary identity.
- Corroboration: All three publishers are partial. Oracle evidence located reconciliation rather than the full posting, capture and approval offering. No exact common contract is established.
- Material gaps: Intercompany posting and approval payloads, transaction capture, matching semantics, provider and receiver correlation, file schemas, batch scheduling and common errors remain unverified. FOL-013 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-FOL-013**: `partial`. Microsoft describes intercompany journals for daily journals, vendor invoices, ledger allocations and centralized payments, pairs of legal entities that can transact, and a single entry that posts to multiple companies with transaction tracing.
    - Limit: Named Microsoft Dynamics 365 Finance intercompany material evidence is qualified against the generic declared system. Setup and training evidence does not establish the declared transaction-capture and approval payloads, internal-application file schema or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Intercompany accounting setup and training: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/intercompany-accounting-setup; https://learn.microsoft.com/en-us/training/modules/intercompany-accounting-dyn365-finance/

  - **SAP / S4-FOL-013**: `partial`. SAP describes ICMR as speeding reconciliation from company close to corporate close, matching transactions without ETL, reconciling financial data in real time, and using flexible matching and reconciliation rules with communication and workflow features.
    - Limit: Named SAP S/4HANA Cloud Intercompany Matching and Reconciliation material evidence is qualified against the generic declared system. Matching and reconciliation evidence does not establish the full intercompany posting and transaction-capture offering, declared file schema or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Intercompany Matching and Reconciliation: https://help.sap.com/docs/SAP_S4HANA_CLOUD/90c07e91c7a64f328be3fd6b48955b13/a8172f85383947bd8538bf778e771874.html

  - **Oracle / OFU-FOL-013**: `partial`. Oracle 26D describes reports that reconcile intercompany receivables and payables, identify receiver or provider sides and differences, and start with the Prepare Intercompany Reconciliation Reporting Information process.
    - Limit: Named Oracle Fusion Cloud Financials 26D Using General Ledger material evidence is qualified against the generic declared system. Reconciliation-report evidence does not verify intercompany posting, transaction capture and approval operations or the declared internal-application file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 26D Intercompany Reconciliation: https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/intercompany-reconciliation.html

### Invoice-to-Pay Workflow

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-invoice-to-pay-workflow`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal application consumer; located invoice-approval rules, supplier-invoice workflows, vendor-invoice review and automated posting do not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Manage invoice-to-pay workflow approvals; Process supplier invoice and payment.
- Protocol and contract: Oracle describes spreadsheet-based invoice approval rules, approval routing, holds, resubmission and force approval. SAP describes supplier-invoice flexible workflow approvers and error handling. Microsoft describes vendor-invoice review workflows, batch posting and automatic submission of imported invoices. No common REST request-response contract is established. No common supplier, invoice, workflow-instance, approval-step and payment identifiers, invoice schema, approval request, decision response, REST resource, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate invoice-workflow capability, but approval-rule, community workflow and vendor-invoice automation evidence does not verify one generic declared invoice-to-pay REST boundary identity.
- Corroboration: All three publishers are partial. Located evidence emphasizes invoice approval and posting rather than proving the complete invoice-to-pay payment boundary. No exact common contract is established.
- Material gaps: End-to-end payment correlation, invoice and approval payloads, workflow transitions, payment responses, REST resources, idempotency and common errors remain unverified. FIN-003 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-FIN-003**: `partial`. Oracle 26D describes creating invoice approval rules with spreadsheets, Payables Invoice Approval workflow templates, routing invoices to approvers, holds, resubmission and force approval, and states that a held invoice still requires approval before payment.
    - Limit: Named Oracle Fusion Cloud Financials 26D Using Payables Invoice to Pay material evidence is qualified against the generic declared system. Approval-rule and action evidence does not establish the complete supplier-invoice and payment schema, declared REST resources, idempotency or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 26D Invoice approval rules and actions: https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-you-create-invoice-approval-rules-using-a-spreadsheet.html; https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/considerations-for-approval-actions.html

  - **SAP / S4-FIN-003**: `partial`. SAP describes Manage Workflows for Supplier Invoices, authorization requirements for approvers, flexible workflows for blocked and parked invoices, and administration of workflow errors in Create Supplier Invoices and Supplier Invoices List.
    - Limit: Named SAP first-party community Supplier Invoice Flexible Workflow material evidence is qualified against the generic declared system. Community approver and error guidance does not establish the complete invoice-to-pay payment operation, current-release behavior for every deployment or the declared REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Supplier Invoice Flexible Workflow approver and error guidance: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/supplier-invoice-flexible-workflow-which-users-are-possible-approvers/ba-p/12839786; https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/supplier-invoice-flexible-workflow-how-to-deal-with-workflow-errors/ba-p/12840053

  - **Microsoft / D3-FIN-003**: `partial`. Microsoft describes vendor invoices as requests for payment, header and line workflow review, submission, automated batch posting, vendor invoice workflows, and automatic submission of imported invoices with approval metrics.
    - Limit: Named Microsoft Dynamics 365 Finance Accounts payable material evidence is qualified against the generic declared system. Vendor-invoice workflow and automation evidence does not establish the complete payment boundary, declared REST resources, common payloads, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Vendor invoices overview and automation workspace: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoices-overview; https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoices-workspace

### Ledger Balancing & Currency

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-ledger-balancing-currency`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal application consumer; located revaluation, foreign-currency valuation, balancing-segment support and currency translation do not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute ledger balancing and currency translation; Perform foreign currency valuation.
- Protocol and contract: Oracle 25D describes foreign-currency revaluation journals, predefined rules and multiple balancing segments. SAP describes balance-sheet and open-item valuation, advanced valuation job templates, parallel currency posting and a material activation limitation. Microsoft describes general-ledger revaluation and consolidation currency translation. No common file-transfer batch contract is established. No common ledger, balancing-segment, currency, valuation-run and translation identifiers, valuation schema, translation file, batch manifest, transfer protocol or common error contract is established.
- Boundary identity: All three publishers locate currency capability, but revaluation, community valuation guidance and consolidation translation evidence does not verify one generic declared ledger-balancing file boundary identity.
- Corroboration: All three publishers are partial. SAP states that Advanced Valuation cannot be deactivated for a ledger and company code after postings exist. Oracle evidence is release-qualified to 25D. No exact common contract is established.
- Material gaps: Ledger-balancing semantics, valuation and translation correlation, balancing-segment payloads, file schemas, batch scheduling, posting responses and common errors remain unverified. FIN-002 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-FIN-002**: `partial`. Oracle 25D describes adjusting foreign-currency account balances through revaluation journal entries, predefined revaluation rules, FAS 52 and IAS 21 references, multiple balancing segments, and automatic generation and scheduling of revaluations.
    - Limit: Named Oracle Fusion Cloud Financials 25D Using General Ledger material evidence is qualified against the generic declared system. Release-25D revaluation evidence does not establish current-release behavior, the complete ledger-balancing and translation offering or the declared file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 25D Revaluation Process: https://docs.oracle.com/en/cloud/saas/financials/25d/faugl/revaluation-process.html

  - **SAP / S4-FIN-002**: `partial`. SAP describes foreign-currency valuation of balance-sheet accounts and open items, posting valuation differences, Advanced Foreign Currency Valuation job templates, parallel accounting and valuation posting into all currency types, and document-currency valuation into functional currency. It states that Advanced Valuation cannot be deactivated for a ledger and company code after postings exist.
    - Limit: Named SAP first-party community Foreign Currency Valuation material evidence is qualified against the generic declared system. Community valuation evidence does not establish current-release behavior for every deployment, common ledger-balancing semantics or the declared file-transfer batch contract; the activation limitation requires explicit treatment. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Advanced Foreign Currency Valuation and related apps: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/advanced-foreign-currency-valuation-in-s-4hana-cloud-cloud-erp/ba-p/13562579; https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/foreign-currency-valuation-and-related-apps/ba-p/12821693

  - **Microsoft / D3-FIN-002**: `partial`. Microsoft describes revaluing general-ledger balances with different exchange-rate types, generating unrealized gain or loss transactions, running revaluation in real time or batch, and translating source-company accounting currency to consolidation-company currency.
    - Limit: Named Microsoft Dynamics 365 Finance General ledger and Consolidations material evidence is qualified against the generic declared system. Revaluation and consolidation-translation evidence does not establish common ledger-balancing semantics, the declared internal-application file schema or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Foreign currency revaluation and currency translation: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/foreign-currency-revaluation-general-ledger; https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://doc.workday.com/workday-education/en-us/course-manuals/financial-management-for-administrators/workday-reporting.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/workday-education/en-us/course-manuals/advanced-workday-reporting-for-financials/advanced-workday-reporting-for-financials-course-m.html | generic_navigation | The saved read is course or generic navigation rather than sufficient document-body evidence for the final claim. No capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/c064c2531bb9b44ce10000000a174cb4.html | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/20b/faalm/asset-transactions.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/3e5fcf2c768746049b5627bd5a42f720/0d357657a11a0522e10000000a44147b.html | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/3e5fcf2c768746049b5627bd5a42f720/9736dd51e2193946e10000000a44538d.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/automatic-or-manual-journal-posting.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/49d0f15801b640639e801c36e2936597.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/b2e83a37201b43c89f67d0a0c31c4a16.html | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/651d8af3ea974ad1a4d74449122c620e/6b5a7c525ae17154e10000000a44176d.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/b594f56a14c14e8e9f4e18abbd5d3c29.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/using-payables-invoice-to-pay.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/73fe476d42454f5a95b1ee0ae7498d5e.html | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/25d/faiac/overview-of-revaluations.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/8450d7531a4d424de10000000a174cb4.html | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/workday-education/en-us/course-manuals/advanced-workday-reporting-for-financials/workday-reporting-for-finance.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/workday-education/en-us/course-manuals/advanced-workday-reporting-for-financials/composite-reporting-for-financials-overview.html | not_selected | The saved full read was redundant or unnecessary for the final claim set and supports no claim in this batch. No capability absence is inferred. |
| https://doc.workday.com/admin-guide/en-us/reporting-and-analytics/workday-reporting-concepts/reference--reporting-tools-in-workday.html | not_selected | The saved full read was redundant or unnecessary for the final claim set and supports no claim in this batch. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/single-or-multiple-journal-batches.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/how-you-create-journals-in-workbooks.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/account-reconciliation-and-subledgers.html | out_of_scope | The saved full read is adjacent or more specific than the final claim scope and was not selected. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-payment-approval-is-processed.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/b7d38154f9a7033de10000000a441470.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/d8d608a19a5449f9916fc5a2ff8fb12f.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learning.sap.com/courses/exploring-end-to-end-business-processes-in-sap-business-suite/managing-asset-accounting_cc7a08b6-0689-452e-892b-4b74e4566194 | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learning.sap.com/courses/asset-accounting-processes/posting-acquisitions-for-fixed-assets_f46e3701-cae3-4f11-b63c-deb74d1dd2f5 | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/accounting-and-financial-close-j58-pe/upload-general-journal-entries?version=2608 | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/sap_s4hana_cloud/0fa84c9d9c634132b7c4abb9ffdd8f06/950f8054747b053de10000000a441470.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://learning.sap.com/courses/configuring-the-financial-closing-in-sap-s-4hana/intercompany-matching-and-reconciliation-overview | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learning.sap.com/courses/detailing-process-automation-in-accounts-payable/explaining-flexible-workflow-scenarios-for-supplier-invoice-management | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/procurement-for-service-management-3ni-de/configure-flexible-workflow-for-supplier-invoice | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learning.sap.com/courses/configuring-the-financial-closing-in-sap-s-4hana/managing-the-foreign-currency-valuation | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/accounting-and-financial-close-j58-it/perform-foreign-currency-valuation?version=2608 | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26c/faugl/overview-of-journal-entry-and-actions.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26c/faugl/single-or-multiple-journal-batches.html | not_selected | The saved full read was redundant or unnecessary for the final claim set and supports no claim in this batch. No capability absence is inferred. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/asset-investment-support-process/ba-p/13398298 | out_of_scope | The saved full read is adjacent or more specific than the final claim scope and was not selected. No capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/project-control-research-and-development-projects-35e-il/post-general-journal-entries | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/651d8af3ea974ad1a4d74449122c620e/950f8054747b053de10000000a441470.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0e602d466b99490187fcbb30d1dc897c/f25bbe08e3374885a96b485b30251bf0.html | unavailable_or_unusable | The saved read is loading-only, empty or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/651d8af3ea974ad1a4d74449122c620e/6b50d7531a4d424de10000000a174cb4.html | unavailable_or_unusable | The saved read is blocked, empty or otherwise unusable. It supports no claim and no capability absence is inferred. |

## Source appendix

- https://doc.workday.com/admin-guide/en-us/financial-management/financial-accounting/financial-reporting/dan1370797220616.html?toc=2.19.2
- https://doc.workday.com/workday-education/en-us/course-manuals/advanced-workday-reporting-for-financials/building-a-basic-financial-statement-using-composi.html
- https://help.sap.com/docs/s4hana-cloud-best-practices/accounting-enhancements-for-banking-5nu-gb/balance-sheet-income-statement
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-reporting-getting-started
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/balance-sheet-financial-reports
- https://docs.oracle.com/en/cloud/saas/financials/26d/faias/overview-of-asset-categories.html
- https://community.sap.com/t5/technology-blog-posts-by-sap/asset-accounting-configuration-guide-for-sap-s-4hana-public-cloud-edition/ba-p/14134075
- https://learn.microsoft.com/en-us/dynamics365/finance/fixed-assets/enter-fixed-asset-transactions
- https://learn.microsoft.com/en-us/dynamics365/finance/fixed-assets/fixed-asset-depreciation-conventions
- https://docs.oracle.com/en/cloud/saas/financials/25d/faugl/how-journal-import-data-is-processed.html
- https://docs.oracle.com/en/cloud/saas/financials/25d/faugl/overview-of-journal-posting.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/journal-management-in-sap-s-4hana/ba-p/13438229
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/data-entities/entity-general-journal
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-journal-processing
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/intercompany-accounting-setup
- https://learn.microsoft.com/en-us/training/modules/intercompany-accounting-dyn365-finance/
- https://help.sap.com/docs/SAP_S4HANA_CLOUD/90c07e91c7a64f328be3fd6b48955b13/a8172f85383947bd8538bf778e771874.html
- https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/intercompany-reconciliation.html
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-you-create-invoice-approval-rules-using-a-spreadsheet.html
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/considerations-for-approval-actions.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/supplier-invoice-flexible-workflow-which-users-are-possible-approvers/ba-p/12839786
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/supplier-invoice-flexible-workflow-how-to-deal-with-workflow-errors/ba-p/12840053
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoices-overview
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoices-workspace
- https://docs.oracle.com/en/cloud/saas/financials/25d/faugl/revaluation-process.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/advanced-foreign-currency-valuation-in-s-4hana-cloud-cloud-erp/ba-p/13562579
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/foreign-currency-valuation-and-related-apps/ba-p/12821693
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/foreign-currency-revaluation-general-ledger
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation

## Coverage and handoff

Coverage becomes 212 reviewed / 415 unreviewed / 636 vendor-source rows. T5 is 18/98 reviewed; enterprise-resource-planning-erp-system 18/98. Batch 33 should review the next 6 T5 records (outbound payment file, payment approval and release, payment run, period end close, profit center accounting, project accounting and billing) after updated main and green CI are confirmed. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
