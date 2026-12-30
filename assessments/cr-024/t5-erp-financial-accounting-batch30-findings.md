# CR-024 Tranche 5 batch 30 findings: ERP financial-accounting audit, collections, archive, banking, budget and cash boundaries

Review date: 2026-12-30. Scope: ERP Tranche 5 batch 30: accounting document audit, accounts receivable collections, archive document, bank statement and reconciliation, budget control, and cash position and forecasting.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 17 partial / 0 capability_only / 1 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- D3-FI-022 across Accounting Document Audit, Cash Position & Forecasting, financial accounting payment approval release; OFU-FI-022 across Accounting Document Audit, Cash Position & Forecasting, financial accounting payment approval release; S4-FI-022 across Accounting Document Audit, Cash Position & Forecasting, financial accounting payment approval release. Shared identifiers require class-wide owner/maintainer remediation, not silent identifier rewriting. Payment Approval Release is outside batch 30 and remains unreviewed, so all three FI-022 collision reviews remain open.
- Microsoft database logging explicitly states that it is not designed for automated transactions that run in batch jobs. This directly conflicts with the declared Accounting Document Audit batch boundary and produces the sole contradictory row. It does not contradict the separate Cash Position Forecasting REST declaration.
- SAP archive evidence supports built-in ILM and FI_DOCUMNT archiving but explicitly excludes external customer-owned content-server integration in Public Cloud. This is recorded as a material limitation requiring boundary clarification, not silently treated as an exact match or as proof that all archiving is absent.
- The three FI-022 identifiers each have three population memberships across Accounting Document Audit, Cash Position Forecasting and Payment Approval Release. Only the first two records are reviewed in this batch. Payment Approval Release remains unreviewed, the collision review remains open, and identifiers are preserved.
- Sixty-four normalized exact-phrase checks passed against 19 saved full first-party reads. All 51 non-selected raw reads are classified as excluded. Search results were used only for discovery.
- 51 unavailable, truncated, preview-only, navigation-only, legacy-mismatch, out-of-scope or otherwise excluded reads do not support claim text. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Accounting Document Audit

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-accounting-document-audit`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal ERP financial-accounting provider to internal analyst consumer; located audit, read-only inquiry and extraction capabilities do not verify one declared accounting-document audit file-transfer batch direction..
- Pinned offering: Service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Provides audit trails on accounting documents and postings.
- Protocol and contract: SAP External Tax Audit describes read-only auditor access, correlation of open items with postings and G/L change audit trails. Microsoft describes database logging and an India-specific accounting audit trail, but explicitly excludes automated batch-job transactions from database logging design. Oracle Accounting Hub describes audit reports, inquiries, BICC journal and balance extracts, and source-to-balance audit retention. No common file-transfer batch contract is established. No common accounting-document and posting identifiers, audit-event schema, extraction file, batch manifest, transfer protocol, retention rule or common error contract is established.
- Boundary identity: All three publishers locate audit-related capability, but tax-specific, India-localized, database-logging and Accounting Hub evidence does not verify one generic declared audit-file boundary identity. Microsoft directly conflicts with the declared batch pattern for automated transactions.
- Corroboration: SAP and Oracle are partial. Microsoft is contradictory for the declared batch boundary. No exact common contract is established.
- Material gaps: Audit-event semantics, document correlation, file schemas, batch scheduling, retention and common errors remain unverified. S4-FI-022, D3-FI-022 and OFU-FI-022 are also used by Cash Position Forecasting and Payment Approval Release; Payment Approval Release is outside this batch and remains unreviewed, so the collision review stays open.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-022**: `partial`. SAP External Tax Audit says tax auditors can conduct detailed audits of company accounts, access data in read-only mode, correlate open line items with related postings, and use an audit trail created for G/L account changes.
    - Limit: Named SAP External Tax Audit material evidence is qualified against the generic declared system. Tax-audit-specific evidence does not establish the generic declared-system accounting-document audit file schema or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP External Tax Audit: https://help.sap.com/docs/SAP_S4HANA_CLOUD/fd849abf7f5441d9bcc148200b0d22fe/4d72a7ce5ab546d5a5822efb63d190d2.html

  - **Microsoft / D3-FI-022**: `contradictory`. Microsoft describes database logging for table and field changes and an India-specific audit trail for general-ledger accounting entries. The database-logging read explicitly says it is designed for individual transactions and is not designed for automated transactions that run in batch jobs.
    - Limit: Named Microsoft database-logging and India-localized audit-trail material evidence is qualified against the generic declared system. The explicit batch-job exclusion conflicts with the declared batch boundary. The India audit-trail evidence is localization-specific and does not resolve that conflict or establish a common audit-file contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft database logging; Microsoft India accounting audit trail: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/configure-manage-database-log; https://learn.microsoft.com/en-us/dynamics365/finance/localizations/india/apac-ind-audit-trail-edit-logs-accounting-software

  - **Oracle / OFU-FI-022**: `partial`. Oracle Accounting Hub describes reports and inquiries for audit, reconciliation and financial reporting, BICC extracts of journals and balances, and retention of a source-system transaction-line to general-ledger-balance audit.
    - Limit: Dated Oracle Accounting Hub blog material evidence is qualified against the generic declared system. The 2025 Accounting Hub evidence does not establish current-release behavior or the declared generic accounting-document audit file-transfer batch schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle What is the Fusion Accounting Hub?: https://blogs.oracle.com/erp-ace/what-is-the-fusion-accounting-hub

### Accounts Receivable Collections

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-accounts-receivable-collections`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal application consumer; located collections workflow, dunning and letter automation do not verify one declared collections file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute credit and collections scoring; Execute payment dunning run; Perform accounts receivable collections process.
- Protocol and contract: Microsoft describes centralized collections, customer risk scoring, credit-limit activities and per-customer automated collection letters. SAP describes collections and dispute management, overdue-receivable tools, dunning integration and automatic dispute-case creation. Oracle describes Collector Workspace and dated datasheet collection strategies driven by customer scoring. No common file-transfer batch contract is established. No common customer and invoice identifiers, collection-score schema, dunning run request, dispute-case payload, collection-letter file, batch manifest, transfer protocol or common error contract is established.
- Boundary identity: All three publishers provide direct collections capability evidence, but product, scope-item and dated datasheet material does not verify one generic declared collections-file boundary identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Collection scoring, customer correlation, dunning semantics, dispute and letter payloads, batch scheduling, file delivery and common errors remain unverified. FOL-016 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-FOL-016**: `partial`. Microsoft describes centralized accounts-receivable collections, customer risk scores and credit-limit activities. Its automation FAQ says collection letters are created per customer rather than per transaction and automation runs as of the current date.
    - Limit: Named Microsoft credit, collections and automation material evidence is qualified against the generic declared system. Product workflow and letter automation do not establish the declared collections file-transfer batch operations, payload or delivery contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Credit and collections overview; Collections process automation FAQ: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/cm-credit-and-collections-overview; https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/coll-process-auto-faq

  - **SAP / S4-FOL-016**: `partial`. SAP Collections and Dispute Management describes streamlined debt collection, customer-invoice dispute resolution and overdue-receivable management, including collections tools, dunning integration and automatic dispute-case creation.
    - Limit: Named SAP Collections and Dispute Management scope-item material evidence is qualified against the generic declared system. Scope-item capability evidence does not establish the generic declared-system collections file schema or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Collections and Dispute Management purpose: https://help.sap.com/docs/s4hana-cloud-best-practices/collections-and-dispute-management-bfc-pt/purpose

  - **Oracle / OFU-FOL-016**: `partial`. Oracle describes Collector Workspace for the collections lifecycle. Its 2024 Financials datasheet describes modifying collection strategies based on customer scoring to apply tasks automatically for timely collections from overdue customers.
    - Limit: Named Oracle Financial Management page and dated 2024 datasheet evidence is qualified against the generic declared system. Current product-page and dated datasheet evidence does not establish the declared collections file-transfer batch schema, scheduling or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Financial Management; Oracle Financials datasheet: https://www.oracle.com/erp/financial-management/; https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financials-cloud-ds.pdf

### Archive Document

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-archive-document`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal application consumer; located archiving jobs and archive-table processes do not verify one declared document file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Archive accounting documents.
- Protocol and contract: SAP describes built-in ILM and FI document archiving but explicitly says external customer-owned content-server integration is unsupported in Public Cloud. Microsoft describes scheduled Dataverse archival jobs and replication from live tables to long-term retention, while attachments are unsupported. Oracle Japanese documentation describes policy management, business-object enablement, validation, archiving from main tables to archive tables, and purging. No common file-transfer batch contract is established. No common document and archive-object identifiers, retention policy schema, archive-file manifest, source and target table mapping, transfer protocol, purge approval model or common error contract is established.
- Boundary identity: All three publishers locate archiving capability, but built-in, Dataverse and Japanese archive-table evidence does not verify one generic declared document-file boundary identity. SAP and Microsoft state material integration limitations.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Archive-object semantics, retention rules, document correlation, file manifests, content-server boundaries, purge controls and common errors remain unverified. FI-023 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-023**: `partial`. SAP KBA 3793293 supports built-in Information Lifecycle Management and data archiving for financial documents, including residence-time and clearing conditions. It explicitly states that external customer-owned content-server integration for data archiving is not supported in Public Cloud.
    - Limit: Named SAP Public Cloud archiving KBA evidence is qualified against the generic declared system. The unsupported external customer-owned content-server integration is a material limitation requiring boundary clarification; built-in archiving does not establish the declared file-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP KBA 3793293 - Archiving Options for Financial Documents: S/4HANA Cloud Public Edition: https://userapps.support.sap.com/sap/support/knowledge/en/3793293

  - **Microsoft / D3-FI-023**: `partial`. Microsoft Dataverse archiving lets administrators schedule jobs for supported functional scenarios and replicates data from live application tables to Dataverse long-term retention, including Finance general-ledger scenarios. Microsoft explicitly says finance and operations attachments are not currently supported.
    - Limit: Named Microsoft Dataverse archiving material evidence is qualified against the generic declared system. Attachment exclusion and product-specific long-term retention do not establish the declared generic document file-transfer batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Archive data with Dataverse: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/archive-data

  - **Oracle / OFU-FI-023**: `partial`. Oracle's Japanese first-party page describes accounting-data archive and purge for legal requirements and data growth. Its process manages policies, enables business objects, validates accounting data, archives and purges it, and moves data from main tables to archive tables during archiving.
    - Limit: Named Japanese-language Oracle Fusion Cloud ERP archive and purge material evidence is qualified against the generic declared system. The Japanese product-page evidence does not establish an English-common schema, declared document file-transfer operations or current-release cross-vendor contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud ERP accounting-data archive and purge overview, Japanese: https://docs.oracle.com/cd/G55130_01/trans/G51876-01/overview-of-accounting-data-archive-and-purge.html

### Bank Statement & Reconciliation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-bank-statement-reconciliation`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP financial-accounting provider to internal application consumer; located statement import, matching and reconciliation capabilities do not verify one common declared bank-statement file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Create and reconcile bank statements; Import bank statement and perform clearing; Perform bank reconciliation.
- Protocol and contract: Oracle describes automated bank-statement processing and reconciliation in Oracle Cloud ERP. SAP describes a UK-localized APACS bank-statement import that creates batch-input sessions for G/L and subledger postings and addresses bank clearing accounts. Microsoft describes electronic statement import, automatic reconciliation, ZIP uploads, SharePoint retrieval and batch processing. No common file-transfer batch contract is established. No common bank-account and statement identifiers, statement-line schema, matching-rule payload, clearing response, file manifest, transfer protocol, scheduling rule or common error contract is established.
- Boundary identity: All three publishers provide direct statement or reconciliation evidence, but localized, product-specific import and reconciliation material does not verify one generic declared bank-statement file boundary identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Statement formats, bank-account correlation, matching rules, clearing semantics, file delivery, scheduling and common errors remain unverified. FIN-011 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-FIN-011**: `partial`. Oracle Financial Management describes technology to automate bank-statement processing and reconciliation in Oracle Cloud ERP.
    - Limit: Named Oracle Financial Management product-page material evidence is qualified against the generic declared system. High-level product-page evidence does not establish statement formats, matching schemas or the declared file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Financial Management: https://www.oracle.com/erp/financial-management/

  - **SAP / S4-FIN-011**: `partial`. SAP describes a United Kingdom APACS statement-file import using RFEBGB00, creation of batch-input sessions for G/L and subledger postings, and bank-statement transactions requiring FI posting or posted to bank interim clearing accounts.
    - Limit: Named SAP on-premise UK-localized bank-reconciliation material evidence is qualified against the generic declared system. UK-localized on-premise evidence does not establish generic SAP S/4HANA Cloud behavior or a common declared statement-file and clearing contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Bank Reconciliation: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8e9cf99e948c469eb1e7c9a582e3b0c0/d5b5d153e8b34208e10000000a174cb4.html

  - **Microsoft / D3-FIN-011**: `partial`. Microsoft Advanced bank reconciliation imports electronic statements and automatically reconciles them with bank transactions. Microsoft also describes ZIP uploads, periodic SharePoint retrieval without manual intervention, and batch processing during statement import.
    - Limit: Named Microsoft Advanced bank reconciliation material evidence is qualified against the generic declared system. Product-specific import and reconciliation capabilities do not establish the generic declared-system file schema, common matching rules or delivery contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Advanced bank reconciliation: https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/reconcile-bank-statements-advanced-bank-reconciliation

### Budget Control

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-budget-control`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal application consumer; located transaction-time budget checks do not verify one declared budget-control REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute cost center budget allocation and control; Perform budgeting and budget control validation.
- Protocol and contract: Workday describes spend-plan control options and budget checking as a subprocess before spend approval. SAP KBA 3585549 describes budget availability control during supplier-invoice simulation and posting, with detected errors stopping posting. Microsoft describes budget-control configuration and checks on purchase orders, journals and other documents, with warnings or errors when funds are exceeded. No common REST contract is established. No common budget, cost-center and fiscal-period identifiers, validation request, available-funds response, reservation semantics, REST resource, version model or common error contract is established.
- Boundary identity: All three publishers provide direct budget-checking evidence, but spend-plan, supplier-invoice KBA and product-configuration material does not verify one generic declared REST boundary identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Budget dimensions, period semantics, reservation behavior, request and response schemas, REST operations, versioning and common errors remain unverified. WDF-003 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-WDF-003**: `partial`. Workday describes budgetary control options for spend plans and enabling budget check for financial transactions where the business process includes budget checking as a subprocess before approving the spend transaction.
    - Limit: Dated Workday spend-plan budget-checking administration material evidence is qualified against the generic declared system. The 2024 spend-plan subprocess evidence does not establish current-release behavior or the declared generic REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday Set Control Options for Spend Plans: https://doc.workday.com/admin-guide/en-us/financial-management/budgets/spend-control/spend-budget-checking/dan1370797226074.html

  - **SAP / S4-WDF-003**: `partial`. SAP KBA 3585549 for S/4HANA Cloud Public Edition 2502 describes budget availability control triggered during supplier-invoice posting and simulation, with detected errors shown and stopping posting.
    - Limit: Named SAP Public Edition 2502 supplier-invoice KBA evidence is qualified against the generic declared system. A release-specific supplier-invoice KBA does not establish generic budget-control REST operations, reservation semantics or a common response schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP KBA 3585549 - Budget Availability Control for Supplier Invoices: https://userapps.support.sap.com/sap/support/knowledge/en/3585549

  - **Microsoft / D3-WDF-003**: `partial`. Microsoft Budget control describes management of financial resources through the chart of accounts, workflows, user groups, source documents and journals. It checks purchase orders, journals and other configured documents, and exceeded funds trigger warnings or errors based on setup.
    - Limit: Named Microsoft Budget control configuration material evidence is qualified against the generic declared system. Product configuration and transaction-time checks do not establish the declared generic REST resources, request-response schema or common errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Budget control overview: https://learn.microsoft.com/en-us/dynamics365/finance/budgeting/budget-control-overview-configuration

### Cash Position & Forecasting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-cash-position-forecasting`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Internal ERP financial-accounting provider to internal analyst consumer; located cash-position dashboards, forecasting calculations and data streams do not verify one declared cash-position REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Analyze bank account cash position; Perform advanced cash flow forecasting; Run cash positioning across bank accounts.
- Protocol and contract: SAP describes cash-position and liquidity-forecast cards plus KPIs based on One Exposure from Operations. Microsoft describes cash-flow forecasting integrated with ledger, payables, receivables, budgeting and inventory, including batch recalculation. Oracle describes near-real-time cash positions, intraday shortfall analysis and predictive forecasts, supplemented by its dated 2024 datasheet. No common REST contract is established. No common bank-account and company identifiers, cash-position request, balance and currency schema, forecast horizon, prediction response, REST resource, refresh model or common error contract is established.
- Boundary identity: All three publishers provide direct cash-position or forecasting evidence, but dashboard, product-workflow and dated datasheet material does not verify one generic declared REST boundary identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Balance semantics, account correlation, currencies, forecast horizons, prediction versions, REST operations, refresh behavior and common errors remain unverified. S4-FI-022, D3-FI-022 and OFU-FI-022 are also used by Accounting Document Audit and Payment Approval Release; Payment Approval Release is outside this batch and remains unreviewed, so the collision review stays open.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-022**: `partial`. SAP Cash Management describes cash-position figures by dimensions including region, company code and bank, mid-term liquidity forecasts for the next 90 days, and cash-management KPIs based on One Exposure from Operations data.
    - Limit: Named SAP Cash Management material evidence is qualified against the generic declared system. Dashboard and KPI evidence does not establish the declared cash-position REST request-response operations, balance schema or forecast contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Cash Management: https://help.sap.com/docs/SAP_S4HANA_CLOUD/6b39bd1d0e5e4099a5b65d835c29c696/b54be33ef65c45a6be2dbb67487e432e.html

  - **Microsoft / D3-FI-022**: `partial`. Microsoft describes cash-flow forecasting for upcoming cash flow and currency requirements, integration with General ledger, Accounts payable, Accounts receivable, Budgeting and inventory management, and batch processing for forecast recalculation.
    - Limit: Named Microsoft Cash flow forecasting material evidence is qualified against the generic declared system. Product forecasting and batch recalculation do not establish the declared generic REST resources, common balance schema or prediction-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Cash flow forecasting: https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/cash-flow-forecasting

  - **Oracle / OFU-FI-022**: `partial`. Oracle describes near-real-time cash-position analysis, intraday shortfall investigation and predictive daily or weekly cash forecasts. Its 2024 datasheet describes predictive cash forecasting through configurable dashboards, work areas and reports using data streams from relevant sources.
    - Limit: Named Oracle Financial Management page and dated 2024 datasheet evidence is qualified against the generic declared system. Current product-page and dated datasheet evidence does not establish the declared REST request-response schema, forecast horizon or refresh contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Financial Management; Oracle Financials datasheet: https://www.oracle.com/erp/financial-management/; https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financials-cloud-ds.pdf

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8fbeed5f2046489696a50ac7fd76f9c6/68e4cf536db84408e10000000a174cb4.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8fbeed5f2046489696a50ac7fd76f9c6/84e8265313b9383ee10000000a423f68.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/c56f622a2edf491b9f1b596b55587009/30cb8deab95e4d8c9420aeabb2ae496f.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/186460fdc35a4b64a713da9bb00deb1e/892dd6570508c525e10000000a4450e5.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/25d/faugf/general-ledger-and-subledger-accounting-reports-for-emea.html#s20052652 | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/20b/fairp/define-advanced-collections-configuration.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26b/faigl/overview-of-accounting-data-archive-and-purge.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/20b/fappp/cash-management-and-banking.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/25d/faups/enable-budgetary-control.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/25d/farfa/api-budgetary-control-results.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/21b/faofc/manage-cash-management-and-banking.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/e2048712f0ab45e791e6d15ba5e20c68/2025/en-US/FSD_OP2025_latest.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/08a550949a984924988cef0fe3ac3599/2.0%20SP11/en-US/SFIN_ADMIN_GUIDE_211.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/b183ce53118d4308e10000000a174cb4/700_SFIN3E%20006/en-US/4d8c7807910b154ee10000000a42189e.html | legacy_product_mismatch | The saved full read concerns a legacy or different product context and is not evidence for the generic declared ERP system. No capability absence is inferred. |
| https://help.sap.com/doc/saphelp_dbm800/8.0/en-US/a1/50d253913e4608e10000000a174cb4/content.htm?no_cache=true | legacy_product_mismatch | The saved full read concerns a legacy or different product context and is not evidence for the generic declared ERP system. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26b/faugl/using-general-ledger.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26b/faigl/implementing-enterprise-structures-and-general-ledger.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/24c/faugl/general-ledger-and-subledger-accounting-reports.html | generic_navigation | The saved read returns generic Help Center navigation rather than the target document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/24b/faofc/overview-of-advanced-collections-work-area.html | generic_navigation | The saved read returns generic Help Center navigation rather than the target document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/24c/faigl/overview-of-accounting-data-archive-and-purge.html | generic_navigation | The saved read returns generic Help Center navigation rather than the target document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/25a/faofc/how-you-manually-reconcile-a-bank-statement.html | generic_navigation | The saved read returns generic Help Center navigation rather than the target document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/planning-budgeting-cloud/fin-tutorial-budget-revisions-budgetary-control/index.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/25a/faofc/overview-of-cash-positioning-and-forecasting.html | generic_navigation | The saved read returns generic Help Center navigation rather than the target document body. It supports no claim and no capability absence is inferred. |
| https://blogs.oracle.com/analytics/tackle-order-to-cash-challenges-with-oracle-fusion-analytics | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://blogs.oracle.com/analytics/unlocking-legacy-ebs-data-for-oracle-fusion-cloud | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://blogs.oracle.com/fusioninsider/easy-erp-addon-to-automate-account-reconciliation | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://blogs.oracle.com/fusioninsider/take-control-of-your-cash-flow-with-ai-see-how | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/accounting-and-financial-close-j58-pt/audit-journal?version=2608 | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/5e23dc8fe9be4fd496f8ab556667ea05/30cb8deab95e4d8c9420aeabb2ae496f.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/186460fdc35a4b64a713da9bb00deb1e/560cb5020e714342860c8691086ee7c7.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learning.sap.com/courses/configuring-additional-settings-in-financial-accounting-in-sap-s-4hana/executing-data-archiving-for-specific-fi-objects | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/651d8af3ea974ad1a4d74449122c620e/318e1df880af4283ae42583b9b81044c.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/fd8427fa19d140c7b66d8457a70473a1/2456e5b8e4cb44d4af306bcdeaf1c291.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/external-tax-audit-2oo-hr/display-audit-log-f7c16b6083174609a39e0d06a86ffa1b | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/accounting-and-financial-close-j58-pt/display-journal-entries | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/474a13c5e9964c849c3a14d6c04339b5/100/en-US/d22d8538c40344378c66ad83931d153d.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3275655 | preview_only | The saved SAP KBA read is preview-only and requires login for the full version. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/bd39d476d1e34b48afed98759286efd6/787e0e992eb04c688730b1032f49a3f6.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/government-budget-management-6yu/check-budget-availability | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/bd39d476d1e34b48afed98759286efd6/b588cc2d87254bcd983d3d927559d9cb.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3215874 | preview_only | The saved SAP KBA read is preview-only and requires login for the full version. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3798665 | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://www.oracle.com/webfolder/community/fusion_applications/4144763.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/webfolder/technetwork/tutorials/tutorial/cloud/r13/wn/fin/releases/24B/24B-financials-wn.htm | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/a/ocom/docs/fusion-apps-suite-product-overview.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/24b/faigl/overview-of-accounting-data-archive-and-purge.html | generic_navigation | The saved read returns generic Help Center navigation rather than the target document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/readiness/erp/24b/fins24b/24B-fin-wn-f32458.htm | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faups/budgetary-control-and-encumbrance-accounting.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faigf/jpk-extract-accounting-books.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/cd/G44591_01/trans/G40887-01/getting-started-with-your-financials-implementation.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/cd/G12028_01/trans/F97262-01/extract-data-stores-for-financials.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |

## Source appendix

- https://help.sap.com/docs/SAP_S4HANA_CLOUD/fd849abf7f5441d9bcc148200b0d22fe/4d72a7ce5ab546d5a5822efb63d190d2.html
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/configure-manage-database-log
- https://learn.microsoft.com/en-us/dynamics365/finance/localizations/india/apac-ind-audit-trail-edit-logs-accounting-software
- https://blogs.oracle.com/erp-ace/what-is-the-fusion-accounting-hub
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/cm-credit-and-collections-overview
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/coll-process-auto-faq
- https://help.sap.com/docs/s4hana-cloud-best-practices/collections-and-dispute-management-bfc-pt/purpose
- https://www.oracle.com/erp/financial-management/
- https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financials-cloud-ds.pdf
- https://userapps.support.sap.com/sap/support/knowledge/en/3793293
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/archive-data
- https://docs.oracle.com/cd/G55130_01/trans/G51876-01/overview-of-accounting-data-archive-and-purge.html
- https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/8e9cf99e948c469eb1e7c9a582e3b0c0/d5b5d153e8b34208e10000000a174cb4.html
- https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/reconcile-bank-statements-advanced-bank-reconciliation
- https://doc.workday.com/admin-guide/en-us/financial-management/budgets/spend-control/spend-budget-checking/dan1370797226074.html
- https://userapps.support.sap.com/sap/support/knowledge/en/3585549
- https://learn.microsoft.com/en-us/dynamics365/finance/budgeting/budget-control-overview-configuration
- https://help.sap.com/docs/SAP_S4HANA_CLOUD/6b39bd1d0e5e4099a5b65d835c29c696/b54be33ef65c45a6be2dbb67487e432e.html
- https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/cash-flow-forecasting

## Coverage and handoff

Coverage becomes 200 reviewed / 427 unreviewed / 600 vendor-source rows. T5 is 6/98 reviewed; enterprise-resource-planning-erp-system 6/98. Batch 31 should review the next 6 T5 records (financial accounting consolidation, financial accounting cost accounting, financial accounting credit master data, financial accounting customer payment posting, financial accounting expense management, financial accounting financial dimension validation) after updated main and green CI are confirmed. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
