# CR-024 T7 register batch 67 findings: records 61-66 in register order

Review date: 2027-01-02. Scope: T7 register batch 67.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 16 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- All 18 batch identifiers are unique across the pinned interface population.

## Record assessments

### Case Resolution Automation

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-case-resolution-automation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Automate case resolution via macros.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common case resolution automation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-005**: `capability_only`. The saved first-party Salesforce source states: "Automation ensures that each case gets to the right agent or team immediately, improving resolution speed and service quality." This substantiates only the named product capability adjacent to Case Resolution Automation, not the generic declared system boundary.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Case Resolution Automation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Case Resolution Automation and does not substantiate that scoped capability. Source-scope sentence: "In addition, there are the four tiles that are associated with the Vendor invoice automation feature: * **Manual receipt match needed** * **Matching validation not successful** * **Invoices not submitted to workflow** * **Invoices not imported** (These four tiles require that the Vendor invoice automation feature be turned on in **Feature management**.) To use the **Recover vendor invoices** tile, the feature must be turned on in **Accounts payable parameters**." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Case Resolution Automation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Vendor invoice automation workspace - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoices-workspace

  - **Oracle / OFU-SVC-005**: `unsupported`. The complete first-party Oracle read was reviewed for Case Resolution Automation and does not substantiate that scoped capability. Source-scope sentence: "### AI and automation * Yes, Oracle Fusion Cloud Supply Chain Planning uses built-in machine learning, AI agents and agentic applications, generative AI assistants, analytics, exception summaries, advisor messages, and guided resolution support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Case Resolution Automation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Supply Chain Planning software | Oracle: https://www.oracle.com/scm/supply-chain-planning/supply-planning/

### Entitlement & Contract Validation

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-entitlement-contract-validation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Validate entitlements and service contracts on case.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common entitlement and contract validation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-007**: `unsupported`. The complete first-party Salesforce read was reviewed for Entitlement & Contract Validation and does not substantiate that scoped capability. Source-scope sentence: "Topics include initial case setup, assignment and escalation rules, Omni-Channel routing, entitlement management, Knowledge Base integration, and agent productivity tools." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Entitlement & Contract Validation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-007**: `unsupported`. The complete first-party Microsoft read was reviewed for Entitlement & Contract Validation and does not substantiate that scoped capability. Source-scope sentence: "Typical scenarios include: * **Quoting or contract validation tools** - Retrieve calculated prices to validate quotes against Supply Chain Management pricing rules." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Entitlement & Contract Validation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Calculate prices for external systems through the pricing calculation API - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-pricing-calculation-api

  - **Oracle / OFU-SVC-007**: `unsupported`. The complete first-party Oracle read was reviewed for Entitlement & Contract Validation and does not substantiate that scoped capability. Source-scope sentence: "For payroll-relevant use cases, Manager Concierge Workspace can help managers act on connected compensation, performance, talent, and absence signals, My Help Workspace can help employees track open requests and find updates related to issues such as pay or HR service questions, and Contract Compliance Workspace can help teams monitor contract terms and policy changes, recommend next steps, and complete reviews, approvals, and updates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Entitlement & Contract Validation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

### Field Service Dispatch

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-field-service-dispatch`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Dispatch field service work orders.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common field service dispatch resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-006**: `unsupported`. The complete first-party Salesforce read was reviewed for Field Service Dispatch and does not substantiate that scoped capability. Source-scope sentence: "This includes defining case fields, ensuring agents capture key details, keeping customers updated at each stage, and closing cases effectively." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Field Service Dispatch. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-006**: `unsupported`. The complete first-party Microsoft read was reviewed for Field Service Dispatch and does not substantiate that scoped capability. Source-scope sentence: "coverage code If you don't specify a value in the **Multiple** field for a product on the **Default order setting** page, and if you're using the *Min./Max.* replenishment method, master planning replenishes the inventory up to a specific level when the predicted on-hand level is below a specific threshold." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Field Service Dispatch. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Replenishment methods and quantity modification - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification

  - **Oracle / OFU-SVC-006**: `unsupported`. The complete first-party Oracle read was reviewed for Field Service Dispatch and does not substantiate that scoped capability. Source-scope sentence: "Note: If you implemented centralized payment processing, the service provider setup and your business unit access affect the list of values in the Invoice Group field." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Field Service Dispatch. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Using Payables Invoice to Pay: https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/payment-process-requests.html

### Knowledge Base

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-knowledge-base`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Author and search knowledge articles.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common knowledge base resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-003**: `capability_only`. The saved first-party Salesforce source states: "Topics include initial case setup, assignment and escalation rules, Omni-Channel routing, entitlement management, Knowledge Base integration, and agent productivity tools." This substantiates only the named product capability adjacent to Knowledge Base, not the generic declared system boundary.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Knowledge Base. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-003**: `unsupported`. The complete first-party Microsoft read was reviewed for Knowledge Base and does not substantiate that scoped capability. Source-scope sentence: "You can configure the system so that it uses one of the following formulas to calculate the unit price based on the sales trade agreement price: * *Unit price* = *Sales trade agreement price* (if no margin component price adjustment applies) * *Unit price* = *Sales trade agreement price* ± *Margin component price adjustments* | Sales trade agreement | | Item base price | The **Item base price** page lets you set prices for each item by using either calculated values or manually entered values." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Knowledge Base. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Sales order base price determination rules - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-base-price-determination-rules

  - **Oracle / OFU-SVC-003**: `unsupported`. The complete first-party Oracle read was reviewed for Knowledge Base and does not substantiate that scoped capability. Source-scope sentence: "Enlarge image + 8/12 ### Optimized asset maintenance for consistently peak performance By combining operational data from connected equipment, knowledge base, and built-in AI recommendations, Oracle Fusion Cloud Maintenance turns maintenance from reactive to proactive." Semantic review: The quote concerns Oracle Fusion Cloud Maintenance, not the scoped customer-service knowledge-base capability. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Knowledge Base. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manufacturing | Oracle Corporation: https://www.oracle.com/scm/manufacturing/

### Omni-Channel Work Routing

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-omni-channel-work-routing`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Execute omni-channel work routing by agent capacity; Manage agent presence and capacity.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common omni-channel work routing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-004**: `unsupported`. The complete first-party Salesforce read was reviewed for Omni-Channel Work Routing and does not substantiate that scoped capability. Source-scope sentence: "• Omni-Channel for Lightning Experience Provide multi-channel support (email, chat, messaging, voice) and intelligently route work based on skills, availability, and workload." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Omni-Channel Work Routing. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-004**: `unsupported`. The complete first-party Microsoft read was reviewed for Omni-Channel Work Routing and does not substantiate that scoped capability. Source-scope sentence: "The **Vendor collaboration** module is targeted at vendors who don't have electronic data interchange (EDI) integration with Microsoft Dynamics 365 Supply Chain Management. It lets vendors work with purchase orders (POs), invoices, consignment inventory information, and requests for quotation (RFQs), and also lets them access parts of their vendor master data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Omni-Channel Work Routing. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Vendor collaboration with external vendors - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

  - **Oracle / OFU-SVC-004**: `unsupported`. The complete first-party Oracle read was reviewed for Omni-Channel Work Routing and does not substantiate that scoped capability. Source-scope sentence: "Related services The following Oracle Cloud services support Oracle Replenishment Planning: • Oracle Fusion Cloud Order Management centralizes and standardizes your order fulfillment across multiple sales channels • Oracle Fusion Cloud Supply Chain Execution handles inventory, costing, maintenance activities and manufacturing of both in-house and contract-manufactured goods • Oracle Fusion Cloud Procurement integrates sourcing, contracts and purchasing of goods and services Connect with us Call +1.800.ORACLE1 or visit oracle.com." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Omni-Channel Work Routing. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Fusion Cloud Demand Management - Replenishment Planning: https://www.oracle.com/a/ocom/docs/applications/oracle-replenishment-planning-solution-brief.pdf

### Post-Case Survey

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-post-case-survey`.
- Declared boundary: `message-topic` / `external-customer` / `event-push`; Declared consumer class external-customer; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Generate post-case closure surveys.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common post-case survey resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-012**: `unsupported`. The complete first-party Salesforce read was reviewed for Post-Case Survey and does not substantiate that scoped capability. Source-scope sentence: "### ## **Table of Contents** Case Management Basics Set up Cases for Success Automate for Speed and Accuracy Go Further with Optimization Boost Agent Productivity Keep the Momentum Going Success Story: CloudKicks * * * Case Management Basics Before launching into configuration, it's important to understand what case management is and how it fits into your service strategy." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Post-Case Survey. It does not establish the declared message-topic external-customer event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-012**: `unsupported`. The complete first-party Microsoft read was reviewed for Post-Case Survey and does not substantiate that scoped capability. Source-scope sentence: "For more information, see the following topics: * Plan your chart of accounts * Create advanced rules for journals * Create a journal entry using template * Create and validate journals * Post periodic journals * Process ledger allocation journal ### Global general journals The **Global general journal** lets you enter a journal into any legal entities that you define in your environment, without having to switch companies before you create the journal." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Post-Case Survey. It does not establish the declared message-topic external-customer event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: General journal processing - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-journal-processing

  - **Oracle / OFU-SVC-012**: `unsupported`. The complete first-party Oracle read was reviewed for Post-Case Survey and does not substantiate that scoped capability. Source-scope sentence: "For payroll-relevant use cases, Manager Concierge Workspace can help managers act on connected compensation, performance, talent, and absence signals, My Help Workspace can help employees track open requests and find updates related to issues such as pay or HR service questions, and Contract Compliance Workspace can help teams monitor contract terms and policy changes, recommend next steps, and complete reviews, approvals, and updates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Post-Case Survey. It does not establish the declared message-topic external-customer event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financials-cloud-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.oracle.com/cd/G55130_01/trans/G51876-01/overview-of-accounting-data-archive-and-purge.html | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.oracle.com/en/cloud/saas/project-management/26d/oapjb/export-invoice-details.html | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/erp/billing-and-revenue-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/erp/oracle-financial-reporting-compliance-cloud-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/fusion-data-intelligence/erp-analytics/procurement-product-tour/ | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.oracle.com/en/cloud/saas/readiness/common/rrdem/backflush-lot-and-serial-controlled-materials-during-operation-completion-using-a-rest-api-and-file-based-data-import.html | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.oracle.com/cd/E18727_01/doc.121/e13678/T228107T228120.htm | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-order-management-cloud-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/scm/warehouse-management-cloud-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/siebel/ds-sales-analytics.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.oracle.com/en/cloud/saas/sales/faoec/overview.html | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://learn.microsoft.com/en-us/dynamics365/business-central/sales-reports | wrong_product | Product exclusion matched: business-central Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-supply-chain-collaboration-cloud-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-inventory-management-cloud-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://learn.microsoft.com/en-us/dynamics365/business-central/walkthrough-receiving-and-putting-away-in-advanced-warehousing | wrong_product | Product exclusion matched: business-central Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/assets/fusion-invent-manag-ds-1555652.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://learn.microsoft.com/en-us/dynamics365/intelligent-order-management/overview | wrong_product | Product exclusion matched: intelligent-order-management Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-transportation-management-cloud-ds.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-payable/vendor-invoices-workspace
- https://www.oracle.com/scm/supply-chain-planning/supply-planning/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-pricing-calculation-api
- https://www.oracle.com/human-capital-management/payroll/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/replenishment-methods-quantity-modification
- https://docs.oracle.com/en/cloud/saas/financials/26d/fappp/payment-process-requests.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/unified-pricing-management/upm-base-price-determination-rules
- https://www.oracle.com/scm/manufacturing/
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors
- https://www.oracle.com/a/ocom/docs/applications/oracle-replenishment-planning-solution-brief.pdf
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/general-journal-processing

## Coverage and handoff

Coverage becomes 414 reviewed / 213 unreviewed / 1242 vendor-source rows. Tranche status: T7 in progress 16/93; T8 in progress 9/48; T9 in progress 44/71; T10 in progress 3/73. Batch 68 should review those next 6 records after updated main and green CI are confirmed. All 18 batch identifiers are unique across the pinned interface population. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
