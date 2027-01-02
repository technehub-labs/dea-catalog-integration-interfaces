# CR-024 T7 register batch 73 findings: records 97-102 in register order

Review date: 2027-01-02. Scope: T7 register batch 73.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 0 capability_only / 0 contradictory / 18 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Opportunity Assignment

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-opportunity-assignment`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Automate opportunity assignment and routing rules; Execute territory-based account assignment.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common opportunity assignment resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-008**: `unsupported`. The complete first-party Salesforce read was reviewed for Opportunity Assignment and does not substantiate that scoped capability. Source-scope sentence: "When you merge Contacts, all related items from each Contact, such as Opportunities and Payments, are moved to the newly-merged Contact so that no data is lost." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Opportunity Assignment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Find and Merge Duplicate Contacts | Salesforce Help: https://help.salesforce.com/s/articleView?id=sfdo.NPSP_Merge_Contacts.htm&language=en_US&type=5

  - **Microsoft / D3-SCL-008**: `unsupported`. The complete first-party Microsoft read was reviewed for Opportunity Assignment and does not substantiate that scoped capability. Source-scope sentence: "Set up project resources * Manage resource competencies * Create a new project * Set up role-based pricing * Create a project team * Synchronize resource capacity * Project resource scheduling performance * Set up roles on Work breakdown structure templates * Resource fulfillment for planned resources Reading mode disabled * * * ## Additional resources Training Module Get started with resource management in Dynamics 365 Project Operations - Training Learn about bookings and assignments in resource management for service-based organizations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Opportunity Assignment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Project resourcing home page: https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-resourcing

  - **Oracle / OFU-SCL-008**: `unsupported`. The complete first-party Oracle read was reviewed for Opportunity Assignment and does not substantiate that scoped capability. Source-scope sentence: "These contexts, input values, and return variables are available for this formula type: Contexts Context Name Data Type EFFECTIVE_DATE Date HR_RELATIONSHIP_ID Number HR_TERM_ID Number HR_ASSIGNMENT_ID Number LEGAL_EMPLOYER_ID Number LEGISLATIVE_DATA_GROUP_ID Number PERSON_ID Number Input Values Variable Name Data Type Description IV_EE_RATE Number Value of the employee rate 9 Oracle Fusion Cloud Human Resources How do I configure employee self-service pages in Redwood for the United Kingdom?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Opportunity Assignment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Configure Employee Self-Service Pages in Redwood for the United Kingdom: https://docs.oracle.com/en/cloud/saas/human-resources/fasuk/how-do-i-configure-employee-self-service-pages-in-redwood-for-the-united-kingdom.pdf

### Pipeline Forecasting

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-pipeline-forecasting`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Execute opportunity pipeline forecasting.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common pipeline forecasting resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-004**: `unsupported`. The complete first-party Salesforce read was reviewed for Pipeline Forecasting and does not substantiate that scoped capability. Source-scope sentence: "For more detailed information, please review these articles: * **Create a Custom List View in Salesforce Classic** * **Create or Clone a List View in Lightning Experience** * **Unable to Inline edit in a List View** * **Update Records Inline in a List View in Lightning Experience** If your organization is API enabled, you can also use Data Loader to clear existing field values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Pipeline Forecasting. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-004**: `unsupported`. The complete first-party Microsoft read was reviewed for Pipeline Forecasting and does not substantiate that scoped capability. Source-scope sentence: "The feature is listed in the following way: * **Module:** General ledger * **Feature name:** Performance enhancement for large consolidations Reading mode disabled * * * ## Additional resources Training Learning path Configure and use the general ledger in Dynamics 365 Finance - Training Dynamics 365 Finance empowers business users to control finances and manage funds with accurate information at any time for financial planning and forecasting, and stay up to date with analytics." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Pipeline Forecasting. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Financial consolidations and currency translation overview - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation

  - **Oracle / OFU-SCL-004**: `unsupported`. The complete first-party Oracle read was reviewed for Pipeline Forecasting and does not substantiate that scoped capability. Source-scope sentence: "Request a demo * ### PwC advances finance processes with Oracle Fusion Cloud and AI Read the PwC story * ### Avis Budget Group gains AI-powered automation with Oracle Cloud Read the Avis Budget story * ### Wendy’s serves quality customer and employee experiences with Oracle Read the Wendy's story * ### Heathrow prepares to expand by unifying HR and Finance Read the Heathrow story #### Plan, reason, and execute across project planning and financial control * Simplify planning, budgeting, and forecasting in one connected system with real-time visibility into project progress." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Pipeline Forecasting. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Fusion Cloud Project Management | Oracle: https://www.oracle.com/erp/project-management/

### Product & Price Book

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-product-price-book`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Maintain product and price book catalog.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common product and price book resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-006**: `unsupported`. The complete first-party Salesforce read was reviewed for Product & Price Book and does not substantiate that scoped capability. Source-scope sentence: "For more detailed information, please review these articles: * **Create a Custom List View in Salesforce Classic** * **Create or Clone a List View in Lightning Experience** * **Unable to Inline edit in a List View** * **Update Records Inline in a List View in Lightning Experience** If your organization is API enabled, you can also use Data Loader to clear existing field values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Product & Price Book. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-006**: `unsupported`. The complete first-party Microsoft read was reviewed for Product & Price Book and does not substantiate that scoped capability. Source-scope sentence: "Item number | Quantity | Unit price | Line net amount | Matching policy | Product receipt quantity match | Price match | Price total match | | --------------------------- | -------- | ---------- | --------------- | ------------------ | ------------------------------ | ----------- | ----------------- | | 1500 - CNC Milicron Machine | 5 | 8,100.00 | 40,500.00 | Three-way matching | Passed | Passed | Passed | Because this line passes the invoice matching process, you can post the invoice." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Product & Price Book. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Three-way matching policies - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/three-way-matching-policies

  - **Oracle / OFU-SCL-006**: `unsupported`. The complete first-party Oracle read was reviewed for Product & Price Book and does not substantiate that scoped capability. Source-scope sentence: "Apply dynamic pricing to sales orders using customer, demand, and product attributes to set prices and discounts." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Product & Price Book. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Order Management software | Oracle: https://www.oracle.com/scm/order-management/

### Quote Generation

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-quote-generation`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Generate quote from opportunity lines.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common quote generation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-005**: `unsupported`. The complete first-party Salesforce read was reviewed for Quote Generation and does not substantiate that scoped capability. Source-scope sentence: "For more detailed information, please review these articles: * **Create a Custom List View in Salesforce Classic** * **Create or Clone a List View in Lightning Experience** * **Unable to Inline edit in a List View** * **Update Records Inline in a List View in Lightning Experience** If your organization is API enabled, you can also use Data Loader to clear existing field values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Quote Generation. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Quote Generation and does not substantiate that scoped capability. Source-scope sentence: "Unless the primary address of the legal entity is in Germany, the title of the invoice will be "Corrective invoice." Reading mode disabled * * * ## Additional resources Training Learning path Set up and use features for resource/non-stocked based scenarios in Dynamics 365 Project Operations - Training Dynamics 365 Project Operations provides tools to cover project-based quotes, scheduling modes, cost and sales pricing, subcontract management, vendor invoicing, time entries, project management, material usage tracking, and intercompany pricing and invoicing." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Quote Generation. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Project invoicing: https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-invoicing

  - **Oracle / OFU-SCL-005**: `unsupported`. The complete first-party Oracle read was reviewed for Quote Generation and does not substantiate that scoped capability. Source-scope sentence: "For example, Quote to Purchase Requisition Assistant converts supplier quote details into requisitions for preparer review and validation, category managers act on Sourcing Command Center recommendations, and procurement approvals continue to use approval workflows and notifications." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Quote Generation. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Procurement Cloud | ERP: https://www.oracle.com/scm/procurement/

### Sales Analytics

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-sales-force-automation-sales-analytics`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Force Automation sub-system of a Customer Relationship Management (CRM) System: Run sales analytics and pipeline dashboards.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common sales analytics resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SCL-012**: `unsupported`. The complete first-party Salesforce read was reviewed for Sales Analytics and does not substantiate that scoped capability. Source-scope sentence: "For more detailed information, please review these articles: * **Create a Custom List View in Salesforce Classic** * **Create or Clone a List View in Lightning Experience** * **Unable to Inline edit in a List View** * **Update Records Inline in a List View in Lightning Experience** If your organization is API enabled, you can also use Data Loader to clear existing field values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Sales Analytics. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Update Accounts and Contacts in bulk with Data Import Wizard | Salesforce Help: https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1

  - **Microsoft / D3-SCL-012**: `unsupported`. The complete first-party Microsoft read was reviewed for Sales Analytics and does not substantiate that scoped capability. Source-scope sentence: "## Finance and operations data types that you can archive by using Dataverse long-term retention This feature currently supports archiving the following types of finance and operations data by using Dataverse long-term retention: * Dynamics 365 Finance General ledger * Dynamics 365 Finance Tax transactions * Dynamics 365 Supply Chain Management Inventory transactions * Dynamics 365 Supply Chain Management Inventory journals * Dynamics 365 Supply Chain Management Sales orders * Dynamics 365 Commerce transactions Support for additional data types is planned in future releases." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Sales Analytics. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Archive data in Dynamics 365 finance and operations apps with Dataverse - Finance & Operations | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/archive-data

  - **Oracle / OFU-SCL-012**: `unsupported`. The complete first-party Oracle read was reviewed for Sales Analytics and does not substantiate that scoped capability. Source-scope sentence: "Related services The following Oracle Cloud services support Oracle Replenishment Planning: • Oracle Fusion Cloud Order Management centralizes and standardizes your order fulfillment across multiple sales channels • Oracle Fusion Cloud Supply Chain Execution handles inventory, costing, maintenance activities and manufacturing of both in-house and contract-manufactured goods • Oracle Fusion Cloud Procurement integrates sourcing, contracts and purchasing of goods and services Connect with us Call +1.800.ORACLE1 or visit oracle.com." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Sales Analytics. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Fusion Cloud Demand Management - Replenishment Planning: https://www.oracle.com/a/ocom/docs/applications/oracle-replenishment-planning-solution-brief.pdf

### Agent Workspace

- Interface: `dea:integration-interface-customer-service-ticketing-platform-customer-service-management-agent-workspace`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Customer Service Management sub-system of a Customer Service Ticketing Platform: Provides agents a unified ticket workspace across channels.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common agent workspace resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. ZD-CSD-003 retains 5 global memberships across pinned interfaces; FRW-CSD-003 retains 5 global memberships across pinned interfaces; ZHD-CSD-003 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Zendesk / ZD-CSD-003**: `unsupported`. The complete first-party Zendesk read was reviewed for Agent Workspace and does not substantiate that scoped capability. Source-scope sentence: "Edited Oct 28, 2026 3 votes · 1 comment 3 Votes 1 Comment * * * How do I create a first reply time SLA for agent created tickets?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zendesk evidence is qualified against the generic declared system reference for Agent Workspace. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Service Level Agreements (SLA), macros, and CSAT - Zendesk help: https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT

  - **Freshworks / FRW-CSD-003**: `unsupported`. The complete first-party Freshworks read was reviewed for Agent Workspace and does not substantiate that scoped capability. Source-scope sentence: "When the agent chooses to send it out If you choose to send the survey when the ticket is closed or resolved, you'll need to enable the corresponding email notification under either **Admin > Workflows > Email Notifications > Requester Notifications > Agent closes the ticket**OR **Agent solves the ticket**." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Freshworks evidence is qualified against the generic declared system reference for Agent Workspace. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setting up customer satisfaction surveys: https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-

  - **Zoho / ZHD-CSD-003**: `unsupported`. The complete first-party Zoho read was reviewed for Agent Workspace and does not substantiate that scoped capability. Source-scope sentence: "These Snippets can be created for generic or specific responses, with placeholders for ticket-specific information such as customer ID, and agent name." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zoho evidence is qualified against the generic declared system reference for Agent Workspace. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: SaaS help desk software | Customer support for growing teams: https://www.zoho.com/desk/industries/helpdesk-software-for-saas-companies.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://help.salesforce.com/s/articleView?id=sfdo.NPSP_Merge_Contacts.htm&language=en_US&type=5
- https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-resourcing
- https://docs.oracle.com/en/cloud/saas/human-resources/fasuk/how-do-i-configure-employee-self-service-pages-in-redwood-for-the-united-kingdom.pdf
- https://help.salesforce.com/s/articleView?id=000385322&language=en_US&type=1
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/financial-consolidations-currency-translation
- https://www.oracle.com/erp/project-management/
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/three-way-matching-policies
- https://www.oracle.com/scm/order-management/
- https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-invoicing
- https://www.oracle.com/scm/procurement/
- https://learn.microsoft.com/en-us/dynamics365/fin-ops-core/dev-itpro/sysadmin/archive-data
- https://www.oracle.com/a/ocom/docs/applications/oracle-replenishment-planning-solution-brief.pdf
- https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT
- https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-
- https://www.zoho.com/desk/industries/helpdesk-software-for-saas-companies.html

## Coverage and handoff

Coverage becomes 450 reviewed / 177 unreviewed / 1350 vendor-source rows. Tranche status: T7 in progress 52/93; T8 in progress 9/48; T9 in progress 44/71; T10 in progress 3/73. Batch 74 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
