# CR-024 T7 register batch 68 findings: records 67-72 in register order

Review date: 2027-01-02. Scope: T7 register batch 68.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 0 capability_only / 0 contradictory / 18 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- All 18 batch identifiers are unique across the pinned interface population.

## Record assessments

### Self-Service Deflection

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-self-service-deflection`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Run self-service portal case deflection.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common self-service deflection resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-008**: `unsupported`. The complete first-party Salesforce read was reviewed for Self-Service Deflection and does not substantiate that scoped capability. Source-scope sentence: "With Knowledge, you can author, manage, and publish articles that empower customer self-service, increase agent productivity, and streamline internal operations - creating a single source of truth for your organization." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Self-Service Deflection. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-008**: `unsupported`. The complete first-party Microsoft read was reviewed for Self-Service Deflection and does not substantiate that scoped capability. Source-scope sentence: "December 7 6 min read ### B2B commerce with Dynamics 365: Simplify complex buying Discover how B2B commerce is evolving across digital self-service, trade counter sales, ERP, and agent-assisted experiences to support the way businesses actually buy." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Self-Service Deflection. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Enhance visibility with Dynamics 365 digital supply chain solutions - Microsoft Dynamics 365 Blog: https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2021/11/17/enhance-visibility-with-dynamics-365-digital-supply-chain-solutions/

  - **Oracle / OFU-SVC-008**: `unsupported`. The complete first-party Oracle read was reviewed for Self-Service Deflection and does not substantiate that scoped capability. Source-scope sentence: "Watch the demo (1:43) * **Empower a healthier world with Oracle Cloud HCM** Learn how the latest HCM innovations help deliver high-quality care and improve frontline worker experiences View the solution brochure (PDF) ## Explore Workforce Scheduling Labor optimization Shift management Worker self-scheduling Scheduling compliance * Labor optimization * Shift management * Worker self-scheduling * Scheduling compliance ### Labor optimization ##### Intelligent scheduling Optimize schedules using rules based on skills, qualifications, FTE hours, overtime, fatigue levels, and other data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Self-Service Deflection. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Workforce Scheduling: https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

### Service Console Customer View

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-service-console-customer-view`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Assemble service console unified customer view.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common service console customer view resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-011**: `unsupported`. The complete first-party Salesforce read was reviewed for Service Console Customer View and does not substantiate that scoped capability. Source-scope sentence: "These resources will help you understand the role case management plays in the Service Console and how it supports your business goals: • Service Cloud Basics This Trailhead module introduces the core concepts of Service Cloud and how its features work together to improve resolution times and customer satisfaction." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Service Console Customer View. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-011**: `unsupported`. The complete first-party Microsoft read was reviewed for Service Console Customer View and does not substantiate that scoped capability. Source-scope sentence: "Applies to Project Service app versions 2.x and 1.x With Dynamics 365 for Customer Engagement, you can collaborate with your team members on project documents, view your team’s calendar, and have group conversations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Service Console Customer View. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Collaborate with your project team members with Microsoft 365 Groups: https://learn.microsoft.com/en-us/dynamics365/project-operations/psa/collaborate-project-team-members-office-365-groups

  - **Oracle / OFU-SVC-011**: `unsupported`. The complete first-party Oracle read was reviewed for Service Console Customer View and does not substantiate that scoped capability. Source-scope sentence: "Read the analyst reports * * * * * ### Cloud readiness * View cloud readiness resources * Watch cloud readiness demos * Help Center * ### Communities and support * Cloud Customer Connect * Oracle Partner Community * Customer Success Services * ### Additional resources * Oracle AI for SCM * Customer success stories * Request a demo * Take a product tour * Contact Sales * ### Product overview * Oracle Fusion Cloud Order Management is an AI-enabled order-to-cash application within Oracle Fusion Cloud Supply Chain and Manufacturing." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Service Console Customer View. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Order Management software | Oracle: https://www.oracle.com/scm/order-management/

### Asset Service Agreement Billing

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-marketing-asset-service-agreement-billing`.
- Declared boundary: `file-transfer` / `external-customer` / `batch`; Declared consumer class external-customer; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service & Marketing sub-system of a Customer Relationship Management (CRM) System: Bill asset service agreements.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common asset service agreement billing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-CEC-013**: `unsupported`. The complete first-party Microsoft read was reviewed for Asset Service Agreement Billing and does not substantiate that scoped capability. Source-scope sentence: "### Example: Create a billing rule that is based on the number of units delivered Your organization enters into an agreement to provide a total of five training sessions to a customer’s employees at a cost of $10,000 per training session." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Asset Service Agreement Billing. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Project contracts: https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-contracts

  - **Salesforce / SF-CEC-013**: `unsupported`. The complete first-party Salesforce read was reviewed for Asset Service Agreement Billing and does not substantiate that scoped capability. Source-scope sentence: "Configuration Management Database (CMDB) and assets:** * CMDB configuration items are visible only to IT personas, not users in other domains." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Asset Service Agreement Billing. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Same-Org Implementation of IT Service | Salesforce Help: https://help.salesforce.com/s/articleView?id=service.it_srvcs_same_org_implementation.htm&language=en_US&type=5

  - **Adobe / ADB-CEC-013**: `unsupported`. The complete first-party Adobe read was reviewed for Asset Service Agreement Billing and does not substantiate that scoped capability. Source-scope sentence: "Assets CX Enterprise Assets provide a single, centralized repository of marketing-ready assets that you can share across applications." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Adobe evidence is qualified against the generic declared system reference for Asset Service Agreement Billing. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Overview of CX Enterprise Services | Adobe CX Enterprise: https://experienceleague.adobe.com/en/docs/core-services/interface/services/overview

### Cross-Application Record Sync

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-marketing-cross-application-record-sync`.
- Declared boundary: `message-topic` / `internal-application` / `event-subscribe`; Declared consumer class internal-application; located evidence does not verify one declared message-topic event-subscribe provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service & Marketing sub-system of a Customer Relationship Management (CRM) System: Synchronize business records bidirectionally across applications.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-subscribe contract is established. Common cross-application record sync resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application message-topic event-subscribe boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-CEC-010**: `unsupported`. The complete first-party Microsoft read was reviewed for Cross-Application Record Sync and does not substantiate that scoped capability. Source-scope sentence: "The two fields aren't kept in sync, so you can use different exchange rate types for revaluation and financial reporting." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Cross-Application Record Sync. It does not establish the declared message-topic internal-application event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Foreign currency revaluation for General ledger - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/foreign-currency-revaluation-general-ledger

  - **Salesforce / SF-CEC-010**: `unsupported`. The complete first-party Salesforce read was reviewed for Cross-Application Record Sync and does not substantiate that scoped capability. Source-scope sentence: "Manager in the role hierarchy spans two departments | Sees only reportees' records from the department they manage | | Report scheduled across record types | Confirm Private OWD prevents cross-department data in scheduled report delivery | | Agentforce is asked an ambiguous question (IT or another domain) | Routes to the correct domain based on portal context and data category grounding | Did this article solve your issue?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Cross-Application Record Sync. It does not establish the declared message-topic internal-application event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Same-Org Implementation of IT Service | Salesforce Help: https://help.salesforce.com/s/articleView?id=service.it_srvcs_same_org_implementation.htm&language=en_US&type=5

  - **Adobe / ADB-CEC-010**: `unsupported`. The complete first-party Adobe read was reviewed for Cross-Application Record Sync and does not substantiate that scoped capability. Source-scope sentence: "Triggers Triggers in CX Enterprise enables you to identify, define, and monitor key consumer behaviors, then generate cross-application communication to re-engage visitors." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Adobe evidence is qualified against the generic declared system reference for Cross-Application Record Sync. It does not establish the declared message-topic internal-application event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Overview of CX Enterprise Services | Adobe CX Enterprise: https://experienceleague.adobe.com/en/docs/core-services/interface/services/overview

### Customer Case Triage

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-marketing-customer-case-triage`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service & Marketing sub-system of a Customer Relationship Management (CRM) System: Create and triage customer service case.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common customer case triage resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-CEC-001**: `unsupported`. The complete first-party Microsoft read was reviewed for Customer Case Triage and does not substantiate that scoped capability. Source-scope sentence: "(This option is set and required for Public sector.) * **Returns** - If a vendor has submitted a bid, but more or modified information is required for the RFQ case, the customer can return the bid to the vendor." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Customer Case Triage. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Vendor collaboration with external vendors - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors

  - **Salesforce / SF-CEC-001**: `unsupported`. The complete first-party Salesforce read was reviewed for Customer Case Triage and does not substantiate that scoped capability. Source-scope sentence: "## Scenarios that work better with strict data isolation Maintaining separate Salesforce orgs for customer and employee data is recommended when the implementation involves highly sensitive use cases or complex regulatory requirements." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Customer Case Triage. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Same-Org Implementation of IT Service | Salesforce Help: https://help.salesforce.com/s/articleView?id=service.it_srvcs_same_org_implementation.htm&language=en_US&type=5

  - **Adobe / ADB-CEC-001**: `unsupported`. The complete first-party Adobe read was reviewed for Customer Case Triage and does not substantiate that scoped capability. Source-scope sentence: "People > Customer Attributes Build real-time orchestration use cases using contextual data stored in events or data sources." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Adobe evidence is qualified against the generic declared system reference for Customer Case Triage. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Overview of CX Enterprise Services | Adobe CX Enterprise: https://experienceleague.adobe.com/en/docs/core-services/interface/services/overview

### Customer Profile Consolidation

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-marketing-customer-profile-consolidation`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service & Marketing sub-system of a Customer Relationship Management (CRM) System: Consolidate unified customer profiles from source systems.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common customer profile consolidation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / D3-CEC-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Customer Profile Consolidation and does not substantiate that scoped capability. Source-scope sentence: "Before you can configure cash flow forecasting for the Accounts receivable, configure terms of payment, customer groups, and customer posting profiles." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Customer Profile Consolidation. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Cash flow forecasting - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/cash-flow-forecasting

  - **Salesforce / SF-CEC-005**: `unsupported`. The complete first-party Salesforce read was reviewed for Customer Profile Consolidation and does not substantiate that scoped capability. Source-scope sentence: "Devise specialized custom profiles and public groups:** Unified Employee License (UEL) or Platform User License (PUL) users who are requester-only - meaning they use only the Employee Services Portal to submit IT tickets - are indistinguishable from other internal PUL users who have broader platform access." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Customer Profile Consolidation. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Same-Org Implementation of IT Service | Salesforce Help: https://help.salesforce.com/s/articleView?id=service.it_srvcs_same_org_implementation.htm&language=en_US&type=5

  - **Adobe / ADB-CEC-005**: `unsupported`. The complete first-party Adobe read was reviewed for Customer Profile Consolidation and does not substantiate that scoped capability. Source-scope sentence: "People > Customer Attributes Build real-time orchestration use cases using contextual data stored in events or data sources." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Adobe evidence is qualified against the generic declared system reference for Customer Profile Consolidation. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Overview of CX Enterprise Services | Adobe CX Enterprise: https://experienceleague.adobe.com/en/docs/core-services/interface/services/overview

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
- https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2021/11/17/enhance-visibility-with-dynamics-365-digital-supply-chain-solutions/
- https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/
- https://learn.microsoft.com/en-us/dynamics365/project-operations/psa/collaborate-project-team-members-office-365-groups
- https://www.oracle.com/scm/order-management/
- https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-contracts
- https://help.salesforce.com/s/articleView?id=service.it_srvcs_same_org_implementation.htm&language=en_US&type=5
- https://experienceleague.adobe.com/en/docs/core-services/interface/services/overview
- https://learn.microsoft.com/en-us/dynamics365/finance/general-ledger/foreign-currency-revaluation-general-ledger
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/procurement/vendor-collaboration-work-external-vendors
- https://learn.microsoft.com/en-us/dynamics365/finance/cash-bank-management/cash-flow-forecasting

## Coverage and handoff

Coverage becomes 420 reviewed / 207 unreviewed / 1260 vendor-source rows. Tranche status: T7 in progress 22/93; T8 in progress 9/48; T9 in progress 44/71; T10 in progress 3/73. Batch 69 should review those next 6 records after updated main and green CI are confirmed. All 18 batch identifiers are unique across the pinned interface population. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
