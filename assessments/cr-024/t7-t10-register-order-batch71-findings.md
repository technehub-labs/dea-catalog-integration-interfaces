# CR-024 T7 register batch 71 findings: records 85-90 in register order

Review date: 2027-01-02. Scope: T7 register batch 71.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 1 capability_only / 0 contradictory / 17 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- All 18 batch identifiers are unique across the pinned interface population.

## Record assessments

### Platform Event Publishing

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-platform-automation-services-platform-event-publishing`.
- Declared boundary: `message-topic` / `internal-machine` / `event-push`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Platform Automation Services sub-system of a Customer Relationship Management (CRM) System: Publish platform events to integration subscribers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common platform event publishing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-PLT-005**: `unsupported`. The complete first-party Salesforce read was reviewed for Platform Event Publishing and does not substantiate that scoped capability. Source-scope sentence: "When the CCA runs the flow, the Save Member Verification invocable action saves this customer identity verification data for auditing purposes: * Engagement interaction record name * Engagement interaction communication channel * Engagement interaction record ID * Initiating attendee ID * Verification status * Verification details * Engagement topic * Initiating attendee type-who the call is about * Verification type * **Enable the Audit Trail Tab** Make the Audit Trail tab available for System Administrators so that they can access Audit Trail." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Platform Event Publishing. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Audit Trail | Salesforce Help: https://help.salesforce.com/s/articleView?id=ind.the_audit_trail_component.htm&language=en_US&type=5

  - **Microsoft / D3-PLT-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Platform Event Publishing and does not substantiate that scoped capability. Source-scope sentence: "As-built BOM registration** - Document composition genealogy information (as-built bill of materials (BOM)) and activity events, such as procurement, production, and distribution, against each serial and batch number." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Platform Event Publishing. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Traceability overview (preview) - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/traceability/traceability-overview

  - **Oracle / OFU-PLT-005**: `unsupported`. The complete first-party Oracle read was reviewed for Platform Event Publishing and does not substantiate that scoped capability. Source-scope sentence: "It also supports payroll costing and reporting workflows that help teams review results, track balances, manage complex pay events more consistently, give leaders clearer visibility into workforce costs, and provide employees with payroll outputs such as payslips and statements of earnings." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Platform Event Publishing. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

### Process Automation

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-platform-automation-services-process-automation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Platform Automation Services sub-system of a Customer Relationship Management (CRM) System: Execute approval process workflow; Execute flow-based process automation.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common process automation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-PLT-008**: `unsupported`. The complete first-party Salesforce read was reviewed for Process Automation and does not substantiate that scoped capability. Source-scope sentence: "When the CCA runs the flow, the Save Member Verification invocable action saves this customer identity verification data for auditing purposes: * Engagement interaction record name * Engagement interaction communication channel * Engagement interaction record ID * Initiating attendee ID * Verification status * Verification details * Engagement topic * Initiating attendee type-who the call is about * Verification type * **Enable the Audit Trail Tab** Make the Audit Trail tab available for System Administrators so that they can access Audit Trail." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Process Automation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Audit Trail | Salesforce Help: https://help.salesforce.com/s/articleView?id=ind.the_audit_trail_component.htm&language=en_US&type=5

  - **Microsoft / D3-PLT-008**: `capability_only`. The saved first-party Microsoft source states: "The other two parameters, **Enable process automation for ledger settlement** and **Enable post currency realized gains/losses for ledger settlements**, depend on the status of **Enable advanced awareness options**." This substantiates only the named product capability adjacent to Process Automation, not the generic declared system boundary.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Process Automation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Awareness between ledger settlement and year-end close - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/awareness-between-ledger-settlement-year-end-close

  - **Oracle / OFU-PLT-008**: `unsupported`. The complete first-party Oracle read was reviewed for Process Automation and does not substantiate that scoped capability. Source-scope sentence: "#### Simplify receivables operations and improve cash flow with outcome-driven AI automation and real-time insights * Reduce manual effort and ease billing complexity with Cash Processing Agent, which automates bank statement and remittance advice ingestion, receipt creation, matching, and reconciliation to boost straight-through processing in a coordinated operating model." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Process Automation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Financial management software | Oracle: https://www.oracle.com/erp/financial-management/

### Profile & Permission Enforcement

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-platform-automation-services-profile-permission-enforcement`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Platform Automation Services sub-system of a Customer Relationship Management (CRM) System: Enforce profile and permission set access.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common profile and permission enforcement resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-PLT-002**: `unsupported`. The complete first-party Salesforce read was reviewed for Profile & Permission Enforcement and does not substantiate that scoped capability. Source-scope sentence: "When the CCA runs the flow, the Save Member Verification invocable action saves this customer identity verification data for auditing purposes: * Engagement interaction record name * Engagement interaction communication channel * Engagement interaction record ID * Initiating attendee ID * Verification status * Verification details * Engagement topic * Initiating attendee type-who the call is about * Verification type * **Enable the Audit Trail Tab** Make the Audit Trail tab available for System Administrators so that they can access Audit Trail." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Profile & Permission Enforcement. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Audit Trail | Salesforce Help: https://help.salesforce.com/s/articleView?id=ind.the_audit_trail_component.htm&language=en_US&type=5

  - **Microsoft / D3-PLT-002**: `unsupported`. The complete first-party Microsoft read was reviewed for Profile & Permission Enforcement and does not substantiate that scoped capability. Source-scope sentence: "The **Revenue recognition** module has the following setup options: * Revenue recognition journals * Parameters for revenue recognition * Revenue schedules * Inventory setup * Item groups and released products * Defining revenue schedule * Defining revenue price * Inventory setup * Defining revenue schedule * Defining revenue price * Posting profiles * Bundles * Bundle components * Bundle item * Project setup ## Revenue recognition journals A new journal type is available for revenue recognition." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Profile & Permission Enforcement. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Revenue recognition setup - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/revenue-recognition-setup

  - **Oracle / OFU-PLT-002**: `unsupported`. The complete first-party Oracle read was reviewed for Profile & Permission Enforcement and does not substantiate that scoped capability. Source-scope sentence: "Your employees can perform these tasks using the self-service pages to manage their pension enrolments: • Enrol into an eligible pension scheme • End enrolment from their current scheme • Submit changes to their contribution rate • Change their pension scheme, if they're eligible to do so Employee Self-Service for New Starter Declaration Configure the profile options to make the employee self-service pages available in Redwood." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Profile & Permission Enforcement. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Configure Employee Self-Service Pages in Redwood for the United Kingdom: https://docs.oracle.com/en/cloud/saas/human-resources/fasuk/how-do-i-configure-employee-self-service-pages-in-redwood-for-the-united-kingdom.pdf

### Sandbox Refresh & Deployment

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-platform-automation-services-sandbox-refresh-deployment`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Platform Automation Services sub-system of a Customer Relationship Management (CRM) System: Perform sandbox refresh and metadata deployment.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common sandbox refresh and deployment resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-PLT-007**: `unsupported`. The complete first-party Salesforce read was reviewed for Sandbox Refresh & Deployment and does not substantiate that scoped capability. Source-scope sentence: "Loading ×Sorry to interrupt CSS Error Refresh Modal Body..." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Sandbox Refresh & Deployment. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Audit Trail | Salesforce Help: https://help.salesforce.com/s/articleView?id=ind.the_audit_trail_component.htm&language=en_US&type=5

  - **Microsoft / D3-PLT-007**: `unsupported`. The complete first-party Microsoft read was reviewed for Sandbox Refresh & Deployment and does not substantiate that scoped capability. Source-scope sentence: "The specific activities that are required to meet the daily backup requirement might vary, depending on whether the geographical location that was selected for deployment of Dynamics 365 Finance environments is inside or outside India." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Sandbox Refresh & Deployment. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Audit trail and edit logs for accounting software in India - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/localizations/india/apac-ind-audit-trail-edit-logs-accounting-software

  - **Oracle / OFU-PLT-007**: `unsupported`. The complete first-party Oracle read was reviewed for Sandbox Refresh & Deployment and does not substantiate that scoped capability. Source-scope sentence: "Depending on the scope of deployment, organizations may also use related modules or integrations for areas such as time, absence, finance, costing, and accounting, because payroll readiness depends on connected HR, financial, and operational setup rather than payroll configuration alone." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Sandbox Refresh & Deployment. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

### User Provisioning & SSO

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-platform-automation-services-user-provisioning-sso`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Platform Automation Services sub-system of a Customer Relationship Management (CRM) System: Manage user provisioning and role hierarchy; Perform SAML single sign-on identity brokering.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common user provisioning and sso resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-PLT-001**: `unsupported`. The complete first-party Salesforce read was reviewed for User Provisioning & SSO and does not substantiate that scoped capability. Source-scope sentence: "#### See Also * Identity Verification Flows * Create a Flow Using the Verify Customer Identity V2 Flow Template * Make the Verify Customer Identity V2 Flow Available to Users * Invocable Actions Did this article solve your issue?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for User Provisioning & SSO. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Audit Trail | Salesforce Help: https://help.salesforce.com/s/articleView?id=ind.the_audit_trail_component.htm&language=en_US&type=5

  - **Microsoft / D3-PLT-001**: `unsupported`. The complete first-party Microsoft read was reviewed for User Provisioning & SSO and does not substantiate that scoped capability. Source-scope sentence: "The feature is listed in the following way: * **Module:** General ledger * **Feature name:** Performance enhancement for large consolidations Reading mode disabled * * * ## Additional resources Training Learning path Configure and use the general ledger in Dynamics 365 Finance - Training Dynamics 365 Finance empowers business users to control finances and manage funds with accurate information at any time for financial planning and forecasting, and stay up to date with analytics." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for User Provisioning & SSO. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Financial consolidations and currency translation overview - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation

  - **Oracle / OFU-PLT-001**: `unsupported`. The complete first-party Oracle read was reviewed for User Provisioning & SSO and does not substantiate that scoped capability. Source-scope sentence: "## How Customer Credit Data Is Processed You can import credit data from third-party organizations for these data point categories: * Bank References * Business Information and Credit * Collateral * Financial Data * Guarantors * References * Trade References * Vendor Funding * Additional (for user-defined data points) You enter one data point value for the same combination of customer, customer account, data point category, and data point name." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for User Provisioning & SSO. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Implementing Receivables Credit to Cash: https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/how-you-import-credit-management-data-points.html

### Virtual Data Federation

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-platform-automation-services-virtual-data-federation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Platform Automation Services sub-system of a Customer Relationship Management (CRM) System: Federate external data objects virtually.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common virtual data federation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-PLT-006**: `unsupported`. The complete first-party Salesforce read was reviewed for Virtual Data Federation and does not substantiate that scoped capability. Source-scope sentence: "When the CCA runs the flow, the Save Member Verification invocable action saves this customer identity verification data for auditing purposes: * Engagement interaction record name * Engagement interaction communication channel * Engagement interaction record ID * Initiating attendee ID * Verification status * Verification details * Engagement topic * Initiating attendee type-who the call is about * Verification type * **Enable the Audit Trail Tab** Make the Audit Trail tab available for System Administrators so that they can access Audit Trail." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Virtual Data Federation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Audit Trail | Salesforce Help: https://help.salesforce.com/s/articleView?id=ind.the_audit_trail_component.htm&language=en_US&type=5

  - **Microsoft / D3-PLT-006**: `unsupported`. The complete first-party Microsoft read was reviewed for Virtual Data Federation and does not substantiate that scoped capability. Source-scope sentence: "## Finance and operations data types that you can archive by using Dataverse long-term retention This feature currently supports archiving the following types of finance and operations data by using Dataverse long-term retention: * Dynamics 365 Finance General ledger * Dynamics 365 Finance Tax transactions * Dynamics 365 Supply Chain Management Inventory transactions * Dynamics 365 Supply Chain Management Inventory journals * Dynamics 365 Supply Chain Management Sales orders * Dynamics 365 Commerce transactions Support for additional data types is planned in future releases." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Virtual Data Federation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Archive data in Dynamics 365 finance and operations apps with Dataverse - Finance & Operations | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/archive-data

  - **Oracle / OFU-PLT-006**: `unsupported`. The complete first-party Oracle read was reviewed for Virtual Data Federation and does not substantiate that scoped capability. Source-scope sentence: "Improve supplier and payment strategies using embedded finance capabilities, including virtual cards, dynamic discounting, and supply chain financing." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Virtual Data Federation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Financial management software | Oracle: https://www.oracle.com/erp/financial-management/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://help.salesforce.com/s/articleView?id=ind.the_audit_trail_component.htm&language=en_US&type=5
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/traceability/traceability-overview
- https://www.oracle.com/human-capital-management/payroll/
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/awareness-between-ledger-settlement-year-end-close
- https://www.oracle.com/erp/financial-management/
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/revenue-recognition-setup
- https://docs.oracle.com/en/cloud/saas/human-resources/fasuk/how-do-i-configure-employee-self-service-pages-in-redwood-for-the-united-kingdom.pdf
- https://learn.microsoft.com/en-us/dynamics365/finance/localizations/india/apac-ind-audit-trail-edit-logs-accounting-software
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation
- https://docs.oracle.com/en/cloud/saas/financials/26d/fairp/how-you-import-credit-management-data-points.html
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/archive-data

## Coverage and handoff

Coverage becomes 438 reviewed / 189 unreviewed / 1314 vendor-source rows. Tranche status: T7 in progress 40/93; T8 in progress 9/48; T9 in progress 44/71; T10 in progress 3/73. Batch 72 should review those next 6 records after updated main and green CI are confirmed. All 18 batch identifiers are unique across the pinned interface population. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
