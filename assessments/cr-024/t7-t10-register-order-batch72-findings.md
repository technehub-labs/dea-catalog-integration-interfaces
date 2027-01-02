# CR-024 T7 register batch 72 findings: records 91-96 in register order

Review date: 2027-01-02. Scope: T7 register batch 72.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 0 capability_only / 0 contradictory / 18 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- All 18 batch identifiers are unique across the pinned interface population.

## Record assessments

### Account & Contact Hierarchy

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-account-contact-hierarchy`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Manage account and contact hierarchy.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common account and contact hierarchy resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-003**: `unsupported`. The complete first-party Salesforce read was reviewed for Account & Contact Hierarchy and does not substantiate that scoped capability. Source-scope sentence: "# Update Accounts and Contacts in bulk with Data Import Wizard Publish Date: Apr 3, 2026 Description Modify multiple Accounts and Contacts simultaneously by creating an update file and importing it to your organization with the Data Import Wizard." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Account & Contact Hierarchy. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-003**: `unsupported`. The complete first-party Microsoft read was reviewed for Account & Contact Hierarchy and does not substantiate that scoped capability. Source-scope sentence: "# Create a vendor account This procedure shows how to create a vendor account, and add an address and contact information." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Account & Contact Hierarchy. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Create a vendor account - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/create-vendor-account

  - **Oracle / OFU-SCL-003**: `unsupported`. The complete first-party Oracle read was reviewed for Account & Contact Hierarchy and does not substantiate that scoped capability. Source-scope sentence: "Invoice Approval * Business Rule1: All invoices for a particular business unit and with specific distribution account segment values require approval from a job-based hierarchy." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Account & Contact Hierarchy. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Using Payables Invoice to Pay: https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-you-create-invoice-approval-rules-using-a-spreadsheet.html

### Bulk Data Import & Export

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-bulk-data-import-export`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Perform bulk data import and export via platform APIs.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common bulk data import and export resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-011**: `unsupported`. The complete first-party Salesforce read was reviewed for Bulk Data Import & Export and does not substantiate that scoped capability. Source-scope sentence: "# Update Accounts and Contacts in bulk with Data Import Wizard Publish Date: Apr 3, 2026 Description Modify multiple Accounts and Contacts simultaneously by creating an update file and importing it to your organization with the Data Import Wizard." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Bulk Data Import & Export. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-011**: `unsupported`. The complete first-party Microsoft read was reviewed for Bulk Data Import & Export and does not substantiate that scoped capability. Source-scope sentence: "You can select from the following types of formats: * Export * Import * Return * Remittance ### Method 1: Electronic reporting file formats For file formats that are based on ER configurations, import the configurations from Lifecycle Services (LCS)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Bulk Data Import & Export. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: File formats for methods of payment - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/localizations/europe/emea-select-file-formats-for-the-method-of-payments

  - **Oracle / OFU-SCL-011**: `unsupported`. The complete first-party Oracle read was reviewed for Bulk Data Import & Export and does not substantiate that scoped capability. Source-scope sentence: "## How Customer Credit Data Is Processed You can import credit data from third-party organizations for these data point categories: * Bank References * Business Information and Credit * Collateral * Financial Data * Guarantors * References * Trade References * Vendor Funding * Additional (for user-defined data points) You enter one data point value for the same combination of customer, customer account, data point category, and data point name." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Bulk Data Import & Export. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Implementing Receivables Credit to Cash: https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/how-you-import-credit-management-data-points.html

### Campaign Response Attribution

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-campaign-response-attribution`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Capture campaign responses and attribution.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common campaign response attribution resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-009**: `unsupported`. The complete first-party Salesforce read was reviewed for Campaign Response Attribution and does not substantiate that scoped capability. Source-scope sentence: "For more detailed information, please review these articles: * **Create a Custom List View in Salesforce Classic** * **Create or Clone a List View in Lightning Experience** * **Unable to Inline edit in a List View** * **Update Records Inline in a List View in Lightning Experience** If your organization is API enabled, you can also use Data Loader to clear existing field values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Campaign Response Attribution. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-009**: `unsupported`. The complete first-party Microsoft read was reviewed for Campaign Response Attribution and does not substantiate that scoped capability. Source-scope sentence: "On a response, a vendor can change the following information on the header: * Vendor document reference * Mode of delivery * Delivery terms * Confirmed receipt date The vendor can also add a note or attachment." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Campaign Response Attribution. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Vendor collaboration with external vendors - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

  - **Oracle / OFU-SCL-009**: `unsupported`. The complete first-party Oracle read was reviewed for Campaign Response Attribution and does not substantiate that scoped capability. Source-scope sentence: "Examples include supplier profiles, questionnaire responses, certifications, financial metrics, performance scorecards, qualification results, sourcing and negotiation activity, purchase agreements, requisitions, purchase orders, receipts, invoices, and payments." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Campaign Response Attribution. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

### Duplicate Detection & Merge

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-duplicate-detection-merge`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Perform duplicate record detection and merge.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common duplicate detection and merge resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-007**: `unsupported`. The complete first-party Salesforce read was reviewed for Duplicate Detection & Merge and does not substantiate that scoped capability. Source-scope sentence: "Note Watch the Nonprofit Salesforce How-To Series video: Merge Duplicate Contacts * **About Contact Merge** Use Contact Merge in NPSP to easily merge duplicate Contacts into a single record." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Duplicate Detection & Merge. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Find and Merge Duplicate Contacts | Salesforce Help: https://help.salesforce.com/s/articleView?id=sfdo.NPSP_Merge_Contacts.htm&language=en_US&type=5

  - **Microsoft / D3-SCL-007**: `unsupported`. The complete first-party Microsoft read was reviewed for Duplicate Detection & Merge and does not substantiate that scoped capability. Source-scope sentence: "You can use **Original voucher number** only if the **Check for voucher used** field in the **General ledger parameters** is set to **Accept duplicates** or **Warn in case of duplicates**." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Duplicate Detection & Merge. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: General journal processing - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-journal-processing

  - **Oracle / OFU-SCL-007**: `unsupported`. The complete first-party Oracle read was reviewed for Duplicate Detection & Merge and does not substantiate that scoped capability. Source-scope sentence: "Because it is natively connected to Oracle Cloud HCM, it can also use related time, absence, benefits, compensation, and other workforce data maintained in the system, helping HR, payroll, and finance teams reduce duplicate entry, limit manual consolidation, keep payroll calculations current, and work from a shared source of workforce information." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Duplicate Detection & Merge. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

### Lead Capture & Routing

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-lead-capture-routing`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Capture and route inbound leads.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common lead capture and routing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-001**: `unsupported`. The complete first-party Salesforce read was reviewed for Lead Capture & Routing and does not substantiate that scoped capability. Source-scope sentence: "For more detailed information, please review these articles: * **Create a Custom List View in Salesforce Classic** * **Create or Clone a List View in Lightning Experience** * **Unable to Inline edit in a List View** * **Update Records Inline in a List View in Lightning Experience** If your organization is API enabled, you can also use Data Loader to clear existing field values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Lead Capture & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-001**: `unsupported`. The complete first-party Microsoft read was reviewed for Lead Capture & Routing and does not substantiate that scoped capability. Source-scope sentence: "The system creates a new planned purchase order based on the negative days time fence, which it calculates by using the following formula: Lead time + Negative days + Current date - Requirement date The system uses only the planned supply orders that are within this time fence, and it creates a new planned order outside it." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Lead Capture & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Master plans overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans

  - **Oracle / OFU-SCL-001**: `unsupported`. The complete first-party Oracle read was reviewed for Lead Capture & Routing and does not substantiate that scoped capability. Source-scope sentence: "#### Orchestrate transaction capture, enforce policies, strengthen controls, and gain a real-time view of supplier and employee spend * Reduce manual effort and support compliance by automating supplier invoicing with Payables Agent, which ingests and matches invoices, interprets business policies into invoice controls, and routes items for approval and payment." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Lead Capture & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Financial management software | Oracle: https://www.oracle.com/erp/financial-management/

### Lead Qualification & Conversion

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-lead-qualification-conversion`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Qualify and convert lead to opportunity.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common lead qualification and conversion resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-002**: `unsupported`. The complete first-party Salesforce read was reviewed for Lead Qualification & Conversion and does not substantiate that scoped capability. Source-scope sentence: "For more detailed information, please review these articles: * **Create a Custom List View in Salesforce Classic** * **Create or Clone a List View in Lightning Experience** * **Unable to Inline edit in a List View** * **Update Records Inline in a List View in Lightning Experience** If your organization is API enabled, you can also use Data Loader to clear existing field values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Lead Qualification & Conversion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-002**: `unsupported`. The complete first-party Microsoft read was reviewed for Lead Qualification & Conversion and does not substantiate that scoped capability. Source-scope sentence: "The system creates a new planned purchase order based on the negative days time fence, which it calculates by using the following formula: Lead time + Negative days + Current date - Requirement date The system uses only the planned supply orders that are within this time fence, and it creates a new planned order outside it." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Lead Qualification & Conversion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Master plans overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans

  - **Oracle / OFU-SCL-002**: `unsupported`. The complete first-party Oracle read was reviewed for Lead Qualification & Conversion and does not substantiate that scoped capability. Source-scope sentence: "Watch the demo (1:43) * **Empower a healthier world with Oracle Cloud HCM** Learn how the latest HCM innovations help deliver high-quality care and improve frontline worker experiences View the solution brochure (PDF) ## Explore Workforce Scheduling Labor optimization Shift management Worker self-scheduling Scheduling compliance * Labor optimization * Shift management * Worker self-scheduling * Scheduling compliance ### Labor optimization ##### Intelligent scheduling Optimize schedules using rules based on skills, qualifications, FTE hours, overtime, fatigue levels, and other data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Lead Qualification & Conversion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Workforce Scheduling: https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/tasks/create-vendor-account
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/how-you-create-invoice-approval-rules-using-a-spreadsheet.html
- https://learn.microsoft.com/en-us/dynamics365/finance/localizations/europe/emea-select-file-formats-for-the-method-of-payments
- https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/how-you-import-credit-management-data-points.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors
- https://www.oracle.com/scm/procurement/
- https://help.salesforce.com/s/articleView?id=sfdo.NPSP_Merge_Contacts.htm&language=en_US&type=5
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-journal-processing
- https://www.oracle.com/human-capital-management/payroll/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans
- https://www.oracle.com/erp/financial-management/
- https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

## Coverage and handoff

Coverage becomes 444 reviewed / 183 unreviewed / 1332 vendor-source rows. Tranche status: T7 in progress 46/93; T8 in progress 9/48; T9 in progress 44/71; T10 in progress 3/73. Batch 73 should review those next 6 records after updated main and green CI are confirmed. All 18 batch identifiers are unique across the pinned interface population. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
