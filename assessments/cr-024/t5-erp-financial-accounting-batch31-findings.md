# CR-024 Tranche 5 batch 31 findings: ERP consolidation, cost, credit, payment, expense and dimension-validation boundaries

Review date: 2026-12-30. Scope: ERP Tranche 5 batch 31: consolidation, cost accounting, credit master data, customer payment posting, expense management, and financial dimension validation.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 17 partial / 1 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- No target identifier is shared beyond its own record in the pinned T5 population. Oracle credit-data import remains capability_only, Microsoft expense evidence remains Russia-localized, and no excluded read implies capability absence.
- 43 unavailable, truncated, preview-only, navigation-only, legacy-mismatch, out-of-scope or otherwise excluded reads do not support claim text. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Consolidation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-consolidation`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal ERP financial-accounting provider to internal analyst consumer; located consolidation processing, version maintenance and reporting models do not verify one declared consolidation file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Perform consolidation of company ledgers.
- Protocol and contract: Microsoft describes multi-company consolidation, aggregation, elimination and a separate consolidation legal entity. SAP Public Edition KBA 2980325 describes consolidation-version settings and states that no standard tool deletes a consolidation version. Oracle's dated 2024 datasheet describes preconfigured consolidation models and multiple consolidation methods. No common file-transfer batch contract is established. No common company, ledger and consolidation-version identifiers, consolidation-file schema, elimination payload, batch manifest, transfer protocol or common error contract is established.
- Boundary identity: All three publishers locate consolidation capability, but product-specific processing, version-maintenance and dated datasheet evidence does not verify one generic declared consolidation-file boundary identity.
- Corroboration: All three publishers are partial. SAP also states a material version-deletion limitation. No exact common contract is established.
- Material gaps: Consolidation methods, version semantics, elimination rules, file schemas, batch scheduling, delivery and common errors remain unverified. FOL-012 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-FOL-012**: `partial`. Microsoft describes Dynamics 365 Finance consolidation for multi-company reporting, aggregation, elimination and minority interest, using a separate legal entity to process a consolidation.
    - Limit: Named Microsoft Dynamics 365 Finance consolidation material evidence is qualified against the generic declared system. Product processing evidence does not establish the declared consolidation file schema, internal-analyst delivery or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Financial consolidations and currency translation overview: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation

  - **SAP / S4-FOL-012**: `partial`. SAP Public Edition KBA 2980325 describes consolidation-version settings including version type, reference version, group currency and run mode. It states that there is no standard tool to delete a consolidation version because versions are widely used and master data is version-dependent.
    - Limit: Named SAP S/4HANA Cloud Public Edition Group Reporting KBA evidence is qualified against the generic declared system. Version-maintenance evidence does not establish the declared consolidation file-transfer batch operations, and the stated deletion limitation requires boundary clarification. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP KBA 2980325 - Group Reporting consolidation version maintenance: https://userapps.support.sap.com/sap/support/knowledge/en/2980325

  - **Oracle / OFU-FOL-012**: `partial`. Oracle's 2024 Financials datasheet describes preconfigured consolidation models that can handle multiple consolidation methods for different reporting requirements.
    - Limit: Named Oracle Financials dated 2024 datasheet evidence is qualified against the generic declared system. The dated high-level datasheet does not establish current-release behavior, consolidation file schemas or the declared internal-analyst batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Financials Cloud datasheet: https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financials-cloud-ds.pdf

### Cost Accounting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-cost-accounting`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal ERP financial-accounting provider to internal analyst consumer; located cost-allocation policies, cost-center distribution and multidimensional allocation rules do not verify one declared cost-accounting file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute cost accounting allocation policies; Maintain cost center allocations and assessments.
- Protocol and contract: Microsoft describes cost allocation policies, date-effective rules and allocation bases for overhead costs. SAP Public Edition KBA 2868809 describes Manage Allocations for cost-center distribution with sender and receiver segments. Oracle 26D describes Calculation Manager multidimensional allocation rules and sequential rule sets. No common file-transfer batch contract is established. No common cost-center, cost-object and allocation-policy identifiers, allocation-rule schema, distribution file, batch manifest, transfer protocol or common error contract is established.
- Boundary identity: All three publishers locate allocation capability, but cost-control, Public Edition distribution and generic multidimensional-rule evidence does not verify one generic declared cost-accounting file boundary identity.
- Corroboration: All three publishers are partial. Oracle evidence is general multidimensional allocation evidence and does not by itself prove cost-center-specific semantics. No exact common contract is established.
- Material gaps: Allocation-policy semantics, cost-center correlation, sender and receiver rules, file schemas, batch scheduling, delivery and common errors remain unverified. FOL-010 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-FOL-010**: `partial`. Microsoft describes creating and assigning a cost allocation policy and corresponding rules to a cost control unit, with date-effective rules. Its allocation-base material describes the basis on which Cost accounting allocates overhead costs and three allocation-base types.
    - Limit: Named Microsoft Dynamics 365 Finance Cost accounting material evidence is qualified against the generic declared system. Product configuration evidence does not establish the declared cost-accounting file schema, internal-analyst delivery or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft cost allocation policy and allocation bases: https://learn.microsoft.com/en-us/dynamics365/finance/cost-accounting/tasks/create-assign-cost-allocation-policy-cost-control-unit; https://learn.microsoft.com/en-us/dynamics365/finance/cost-accounting/allocation-bases

  - **SAP / S4-FOL-010**: `partial`. SAP Public Edition KBA 2868809 says Manage Allocations supports creation and maintenance of allocations including Cost Center Distribution, using Allocation Context Cost Center, Allocation Type Distribution and required sender and receiver segments.
    - Limit: Named SAP S/4HANA Cloud Public Edition overhead-cost KBA evidence is qualified against the generic declared system. Cost-center distribution configuration does not establish the declared cost-accounting file schema, internal-analyst delivery or batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP KBA 2868809 - Cost Center Distribution in Cloud system: https://userapps.support.sap.com/sap/support/knowledge/en/2868809

  - **Oracle / OFU-FOL-010**: `partial`. Oracle 26D describes Calculation Manager for creating, validating, deploying and administering multidimensional allocation rules, including sequential allocation rule sets and formulas, member ranges and variables.
    - Limit: Named Oracle Fusion Cloud Financials 26D Allocation Rules material evidence is qualified against the generic declared system. General multidimensional allocation evidence does not prove cost-center-specific semantics or establish the declared cost-accounting file schema and batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 26D Overview of Allocation Rules: https://docs.oracle.com/en/cloud/saas/financials/26d/faiac/overview-of-allocation-rules.html

### Credit Master Data

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-credit-master-data`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal application consumer; located credit-management maintenance, utilization reporting and third-party credit-data import do not verify one declared credit-master REST request-response boundary..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Execute receivable credit risk check at order entry; Maintain credit master data and credit limits.
- Protocol and contract: SAP Best Practices describes credit-limit utilization by business partner with a maintained credit-management profile. Microsoft describes customer credit-management details and credit-limit settings. Oracle 26D describes importing third-party credit data into scoring-model data points through a file-based template. No common REST request-response contract is established. No common customer and credit-profile identifiers, credit-limit schema, risk-check request, credit response, REST resource, authentication model or common error contract is established.
- Boundary identity: SAP and Microsoft locate direct credit-management capability. Oracle locates adjacent third-party credit-data import capability but not credit-limit maintenance or order-entry risk checks. None verifies the generic declared REST boundary identity.
- Corroboration: SAP and Microsoft are partial. Oracle is capability_only because its evidence addresses third-party credit-data import for scoring models, not the full declared credit-master and credit-limit boundary. No exact common contract is established.
- Material gaps: Credit-limit maintenance, order-entry risk checks, customer correlation, REST resources, request and response schemas, authentication and common errors remain unverified. FI-018 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-018**: `partial`. SAP Best Practices describes generating credit-limit utilization by business partner, requires a business partner with a maintained credit-management profile, and displays a list of credit-limit utilization by business partner.
    - Limit: Named SAP S/4HANA Cloud Public Edition Advanced Credit Management scope-item material evidence is qualified against the generic declared system. Utilization reporting does not establish credit-limit maintenance operations, order-entry risk-check payloads or the declared REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Advanced Credit Management - Display Credit Limit Utilization: https://help.sap.com/docs/s4hana-cloud-best-practices/advanced-credit-management-1qm-ua/display-credit-limit-utilization

  - **Microsoft / D3-FI-018**: `partial`. Microsoft describes adding customer credit-management details that control credit-management processes, including customer credit-limit settings such as Unlimited credit limit.
    - Limit: Named Microsoft Dynamics 365 Finance credit-management material evidence is qualified against the generic declared system. Customer setup evidence does not establish the declared credit-master REST resources, order-entry risk-check payload or common response and error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Add credit management information for customers: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/cm-add-credit-mgmt-information-customer

  - **Oracle / OFU-FI-018**: `capability_only`. Oracle 26D describes importing third-party credit data for scoring-model data points using a customer credit-data file template. Validated data points become available to scoring models for applicable customers and customer accounts.
    - Limit: Named Oracle Fusion Cloud Financials 26D credit-data import material evidence is qualified against the generic declared system. Third-party credit-data import is adjacent capability evidence only. It does not verify credit-limit maintenance, order-entry risk checks or the declared REST request-response boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 26D How You Import Credit Management Data Points: https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/how-you-import-credit-management-data-points.html

### Customer Payment Posting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-customer-payment-posting`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal application consumer; located customer-payment entry, incoming-payment posting and automatic receipt processing do not verify one declared customer-payment REST request-response direction..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Post incoming customer payments; Run accounts receivable aging analysis.
- Protocol and contract: SAP Best Practices describes posting incoming customer payments and applying down payments. Microsoft describes customer-payment journals, invoice marking, settlement and posting. Oracle 26D describes automatic receipt batches that apply receipts to customer transactions, while the current Oracle Financial Management page describes remittance-advice ingestion, receipt creation, matching and reconciliation. No common REST request-response contract is established. No common customer, invoice and payment identifiers, receipt schema, settlement request, posting response, REST resource, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate direct customer-payment capability, but scope-item, journal and automatic-receipt evidence does not verify one generic declared payment-posting REST boundary identity.
- Corroboration: All three publishers are partial. Oracle automatic receipt evidence is batch-oriented and does not verify the declared REST pattern. No exact common contract is established.
- Material gaps: Payment and invoice correlation, settlement semantics, posting responses, REST resources, idempotency, aging-analysis payloads and common errors remain unverified. FI-004 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-FI-004**: `partial`. SAP Best Practices says the activity posts incoming payments from the customer and describes the remainder invoice balance when a down payment is applied.
    - Limit: Named SAP S/4HANA Cloud Public Edition Best Practices payment material evidence is qualified against the generic declared system. Scope-item payment posting does not establish the declared REST resources, request and response schemas, idempotency or aging-analysis contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Best Practices Post Incoming Payments: https://help.sap.com/docs/s4hana-cloud-best-practices/produce-and-sell-standard-products-warehouse-managed-54v-de/post-incoming-payments

  - **Microsoft / D3-FI-004**: `partial`. Microsoft describes various methods for entering customer payments, marking invoices paid by a payment, settling payments to invoices and posting customer payments from a payment journal.
    - Limit: Named Microsoft Dynamics 365 Finance customer-payment material evidence is qualified against the generic declared system. Journal-based payment entry does not establish the declared internal-application REST request-response posting contract or common error semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Customer payment overview: https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/customer-payment-overview

  - **Oracle / OFU-FI-004**: `partial`. Oracle 26D describes automatic receipt batches that apply receipts to customer transactions and transfer funds on the receipt maturity date. Oracle Financial Management describes Cash Processing Agent automation for remittance-advice ingestion, receipt creation, matching and reconciliation.
    - Limit: Named Oracle Fusion Cloud Financials 26D and current Financial Management product-page material evidence is qualified against the generic declared system. Automatic batch receipts and high-level cash-processing evidence do not establish the declared REST request-response payment-posting schema, idempotency or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle automatic receipt processing; Oracle Financial Management: https://docs.oracle.com/en/cloud/saas/financials/26d/faofc/guidelines-for-automatic-receipt-processing.html; https://www.oracle.com/erp/financial-management/

### Expense Management

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-expense-management`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal application consumer; located expense-card files, travel-expense reimbursement and localized advance-holder reporting do not verify one declared expense-management REST request-response boundary..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Perform expense request and reimbursement processing; Process expense reports with corporate card feeds.
- Protocol and contract: Workday describes issuer-file credit-card transactions, worker selection into expense reports, approval, settlement and reimbursement. SAP on-premise Travel Management describes posting travel expenses to Financial Accounting, reimbursement through FI, Payroll or Data Medium Exchange, and workflow connection. Microsoft Russia-localized Finance material describes advance-holder expense transactions and amounts paid in advance. No common REST request-response contract is established. No common worker, expense-report and card-transaction identifiers, expense-line schema, reimbursement request, approval response, REST resource or common error contract is established.
- Boundary identity: Workday and SAP locate direct expense capability with dated or on-premise qualifications. Microsoft locates Russia-localized advance-holder reporting rather than a generic expense-card REST boundary. None verifies the declared common REST identity.
- Corroboration: All three publishers are partial. Microsoft evidence is localization-specific and does not prove corporate-card feeds. SAP evidence is on-premise. No exact common contract is established.
- Material gaps: Expense-request and reimbursement payloads, corporate-card feeds, worker and report correlation, approval semantics, REST resources and common errors remain unverified. WDF-005 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-WDF-005**: `partial`. Workday describes loading credit-card transaction files from issuers, workers selecting card transactions for expense reports, approval, settlement and payment of reimbursable transactions. The saved page is last updated 2023-06-23.
    - Limit: Named Workday Financial Management Expenses material dated 2023-06-23 evidence is qualified against the generic declared system. Dated product-process evidence does not establish current-release behavior or the declared expense-management REST resources, payloads and common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday Process Flow of Expense Credit Card Transactions: https://doc.workday.com/admin-guide/en-us/financial-management/expenses/credit-card-setup/dan1370797241667.html

  - **SAP / S4-WDF-005**: `partial`. SAP on-premise Travel Management describes posting travel expenses to Financial Accounting, reimbursement through FI, Payroll or Data Medium Exchange, and connection to SAP Business Workflow for approval.
    - Limit: Named SAP S/4HANA on-premise Travel Management material evidence is qualified against the generic declared system. On-premise travel-expense evidence does not establish generic cloud behavior, corporate-card feed payloads or the declared REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP S/4HANA on-premise Travel Expenses: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f4153779fcb742c094bb6157c0ff1cbe/3c80c053f89eb64ce10000000a174cb4.html

  - **Microsoft / D3-WDF-005**: `partial`. Microsoft's Russia-localized Finance material describes advance-holder reports, including an advance-holder transactions report showing employee expense transactions and amounts paid in advance.
    - Limit: Named Microsoft Dynamics 365 Finance Russia-localized advance-holder material evidence is qualified against the generic declared system. Russia-localized reporting does not establish generic expense-request processing, corporate-card feeds or the declared REST request-response boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Dynamics 365 Finance Russia advance holders reports: https://learn.microsoft.com/en-us/dynamics365/finance/localizations/russia/rus-local-management-reports-primary-forms

### Financial Dimension Validation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-financial-dimension-validation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP financial-accounting provider to internal application consumer; located journal-dimension checks, substitution and validation rules, and cross-segment validation do not verify one declared financial-dimension REST request-response boundary..
- Pinned offering: Aggregated service contract of the Financial Accounting sub-system of a Enterprise Resource Planning (ERP) System: Run financial dimension validation on postings; Run general ledger reconciliation.
- Protocol and contract: Microsoft describes journal-line validation and structural checks of ledger-account or default-dimension combinations. SAP Public Edition KBAs describe Manage Substitution and Validation Rules, field selection and dependency-based execution order. Oracle 26D describes cross-validation rules across key-flexfield segments and states that rules do not affect combinations that already exist. No common REST request-response contract is established. No common ledger, dimension and combination identifiers, validation-rule schema, validation request, detailed result response, REST resource or common error contract is established.
- Boundary identity: All three publishers locate direct validation capability, but journal checks, Public Edition rule maintenance and key-flexfield cross-validation evidence does not verify one generic declared dimension-validation REST boundary identity.
- Corroboration: All three publishers are partial. Oracle states a material limitation for pre-existing combinations. No exact common contract is established.
- Material gaps: Dimension-combination semantics, rule payloads, validation responses, treatment of existing combinations, REST resources and common errors remain unverified. FOL-011 identifiers are unique in the 98-record T5 preflight.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-FOL-011**: `partial`. Microsoft describes validating journal lines for missing accounts, invalid dimension combinations and unbalanced amounts, and checking whether a ledger-account or default-dimension combination is structurally valid with detailed results.
    - Limit: Named Microsoft Dynamics 365 Finance dimension-validation material evidence is qualified against the generic declared system. Interactive validation evidence does not establish the declared REST resources, validation request and response schemas or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Microsoft Dimension data validation: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-data-validation

  - **SAP / S4-FOL-011**: `partial`. SAP Public Edition KBAs describe field selection for substitution and validation rules and dependency-based execution order, including the rule that a write runs before a dependent read.
    - Limit: Named SAP S/4HANA Cloud Public Edition substitution and validation KBAs evidence is qualified against the generic declared system. Rule-maintenance evidence does not establish the declared financial-dimension REST resources, validation payloads, detailed responses or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP KBA 3393108 and KBA 2918464 - substitution and validation rules: https://userapps.support.sap.com/sap/support/knowledge/en/3393108; https://userapps.support.sap.com/sap/support/knowledge/en/2918464

  - **Oracle / OFU-FOL-011**: `partial`. Oracle 26D describes cross-validation rules across key-flexfield segments to prevent incompatible value combinations. It explicitly states that cross-validation rules have no effect on combinations that already exist.
    - Limit: Named Oracle Fusion Cloud Financials 26D Cross-Validation Rules material evidence is qualified against the generic declared system. Key-flexfield validation does not establish the declared REST boundary, and the stated pre-existing-combination limitation requires explicit treatment in any proposed contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Financials 26D Cross-Validation Rules: https://docs.oracle.com/en/cloud/saas/financials/26d/faigl/cross-validation-rules.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/consolidate-online | not_selected | The saved full read was redundant or unnecessary for the final claim set and supports no claim in this batch. No capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/90c07e91c7a64f328be3fd6b48955b13/aed5eca9c8294b398ab968c54abd4fed.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/r/90c07e91c7a64f328be3fd6b48955b13/latest/en-US/a8f3c709a7f642398f1dd15de35b5320.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/erp/erp-finance-accounting/ | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/5e23dc8fe9be4fd496f8ab556667ea05/7311d553088f4308e10000000a174cb4.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/0f095921571d4e94a53bfaa5f6dc120d/8f4bd953292a424de10000000a174cb4-181.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/7178d086ef4c40a6937126d05c83aec4.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/918bca53037f408f91a2295d04ac16bc/ca6aa199dbaf4d5cb1546c968dd014e4.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/admin-guide/en-us/financial-management/expenses/setting-up-expense-reports/report-steps-for-the-expense-report-event-business.html | not_selected | The saved full read was redundant or unnecessary for the final claim set and supports no claim in this batch. No capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/0fa84c9d9c634132b7c4abb9ffdd8f06/8837a41d09744bf7963720c41c9f5b83.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://blogs.oracle.com/erp-ace/use-clearing-accounts-reconciliation-to-manage-critical-business-processes | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://www.oracle.com/erp/erp-finance-module/ | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/group-valuation-5w2-qa/purpose | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3478743 | preview_only | The saved SAP KBA read is preview-only and requires login for the full version. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3444692 | preview_only | The saved SAP KBA read is preview-only and requires login for the full version. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/overhead-cost-accounting-j54-ch/cost-center-budgeting | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/basic-credit-management-bd6-cz/set-credit-limit | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3031465 | preview_only | The saved SAP KBA read is preview-only and requires login for the full version. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f4153779fcb742c094bb6157c0ff1cbe/0e09cb5389d37214e10000000a174cb4.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/s4hana-cloud-best-practices/predictive-accounting-for-travel-and-expense-management-4q0-il/system-access | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/e6175604fc874bfe84aa14d2f9ae1fbd/5c8c2825535f4e3aa9b7f716a0085221.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-exp/expense-management | legacy_product_mismatch | The saved read concerns Project Operations, Concur or another different product context and is not evidence for the generic declared system. No capability absence is inferred. |
| https://learn.microsoft.com/en-us/dynamics365/project-operations/expense/set-up-credit-card-integration | legacy_product_mismatch | The saved read concerns Project Operations, Concur or another different product context and is not evidence for the generic declared system. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26b/faiac/example-of-creating-an-allocation-rule-and-generating.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/general-ledger-reconciliation-reports.html | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/account-reconciliation-and-subledgers.html | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faugl/intercompany-reconciliation.html | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faofc/overview-of-data-points.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faofc/index.html | generic_navigation | The saved read returns generic navigation, a book landing page or no document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/CONCUR_EXPENSE/1f13d54352684d6dba6e65c8c5d75ead/c45cdc5051c31015b92ddbec5a448aaa.html | legacy_product_mismatch | The saved read concerns Project Operations, Concur or another different product context and is not evidence for the generic declared system. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26a/fairp/implementing-receivables-credit-to-cash.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faofc/using-receivables-credit-to-cash.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/farfa/op-standardreceipts-post.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/what-s-the-difference-between-a-null-data-point-value-and-a-zero.html | out_of_scope | The saved full read is adjacent or concerns a different scope and was not selected for any vendor-row claim. No capability absence is inferred. |
| https://help.sap.com/doc/474a13c5e9964c849c3a14d6c04339b5/100/en-us/51e906b801a14471ad182a160d45deb4.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://learn.microsoft.com/en-us/dynamics365/finance/localizations/russia/rus-expense-and-income-codes | not_selected | The saved full read was redundant or unnecessary for the final claim set and supports no claim in this batch. No capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/faofc/create-and-clear-receipts-for-bills-receivable-remittances.html | not_selected | The saved full read was redundant or unnecessary for the final claim set and supports no claim in this batch. No capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3719256 | preview_only | The saved SAP KBA read is preview-only and requires login for the full version. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/2456087 | preview_only | The saved SAP KBA read is preview-only and requires login for the full version. It supports no claim and no capability absence is inferred. |
| https://userapps.support.sap.com/sap/support/knowledge/en/3407040 | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/80d1546a1bb24751b807b5ceafe750e8/3982c2531bb9b44ce10000000a174cb4.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/components-of-the-credit-profile.html | unavailable_or_unusable | The saved read is rejected, blocked, empty, loading-only or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/financials/24c/fairp/components-of-the-credit-profile.html | generic_navigation | The saved read returns generic navigation, a book landing page or no document body. It supports no claim and no capability absence is inferred. |

## Source appendix

- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation
- https://userapps.support.sap.com/sap/support/knowledge/en/2980325
- https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financials-cloud-ds.pdf
- https://learn.microsoft.com/en-us/dynamics365/finance/cost-accounting/tasks/create-assign-cost-allocation-policy-cost-control-unit
- https://learn.microsoft.com/en-us/dynamics365/finance/cost-accounting/allocation-bases
- https://userapps.support.sap.com/sap/support/knowledge/en/2868809
- https://docs.oracle.com/en/cloud/saas/financials/26d/faiac/overview-of-allocation-rules.html
- https://help.sap.com/docs/s4hana-cloud-best-practices/advanced-credit-management-1qm-ua/display-credit-limit-utilization
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/cm-add-credit-mgmt-information-customer
- https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/how-you-import-credit-management-data-points.html
- https://help.sap.com/docs/s4hana-cloud-best-practices/produce-and-sell-standard-products-warehouse-managed-54v-de/post-incoming-payments
- https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/tasks/customer-payment-overview
- https://docs.oracle.com/en/cloud/saas/financials/26d/faofc/guidelines-for-automatic-receipt-processing.html
- https://www.oracle.com/erp/financial-management/
- https://doc.workday.com/admin-guide/en-us/financial-management/expenses/credit-card-setup/dan1370797241667.html
- https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f4153779fcb742c094bb6157c0ff1cbe/3c80c053f89eb64ce10000000a174cb4.html
- https://learn.microsoft.com/en-us/dynamics365/finance/localizations/russia/rus-local-management-reports-primary-forms
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-dimension-data-validation
- https://userapps.support.sap.com/sap/support/knowledge/en/3393108
- https://userapps.support.sap.com/sap/support/knowledge/en/2918464
- https://docs.oracle.com/en/cloud/saas/financials/26d/faigl/cross-validation-rules.html

## Coverage and handoff

Coverage becomes 206 reviewed / 421 unreviewed / 618 vendor-source rows. T5 is 12/98 reviewed; enterprise-resource-planning-erp-system 12/98. Batch 32 should review the next 6 T5 records (financial accounting financial statement reporting, financial accounting fixed asset accounting, financial accounting general ledger posting, financial accounting intercompany accounting, financial accounting invoice to pay workflow, financial accounting ledger balancing currency) after updated main and green CI are confirmed. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
