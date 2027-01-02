# CR-024 T10 register batch 91 findings: records 205-210 in register order

Review date: 2027-01-02. Scope: T10 register batch 91.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 1 capability_only / 0 contradictory / 16 unsupported / 1 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 5 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Total Rewards Statement

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-total-rewards-statement`.
- Declared boundary: `file-transfer` / `external-customer` / `batch`; Declared consumer class external-customer; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Delivers total rewards statements to workers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common total rewards statement resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. WD-HCH-005 retains 6 global memberships across pinned interfaces; OFU-HCH-005 retains 6 global memberships across pinned interfaces; SFS-HCH-005 retains 6 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-005**: `unsupported`. The complete first-party Workday read was reviewed for Total Rewards Statement and does not substantiate that scoped capability. Source-scope sentence: "Although Workday Payroll uses only asset, liability, and expense account types, Workday recommends that you set up all available account types in the Balance Sheet and Income Statement sections." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Total Rewards Statement. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Set Up Payroll Accounting: https://doc.workday.com/admin-guide/en-us/payroll/payroll-accounting-setup/dan1370796935174.html

  - **Oracle / OFU-HCH-005**: `unsupported`. The complete first-party Oracle read was reviewed for Total Rewards Statement and does not substantiate that scoped capability. Source-scope sentence: "#### Simplify receivables operations and improve cash flow with outcome-driven AI automation and real-time insights * Reduce manual effort and ease billing complexity with Cash Processing Agent, which automates bank statement and remittance advice ingestion, receipt creation, matching, and reconciliation to boost straight-through processing in a coordinated operating model." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Total Rewards Statement. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Financial management software | Oracle: https://www.oracle.com/erp/financial-management/

  - **SAP / SFS-HCH-005**: `unsupported`. The complete first-party SAP read was reviewed for Total Rewards Statement and does not substantiate that scoped capability. Source-scope sentence: "Image 1: Determine rewards eligibility based on data from SAP SuccessFactors Employee Central** And, when it comes time to make pay decisions, compensation planners can view employee data from SAP SuccessFactors Employee Central on the compensation worksheet for more informed planning." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Total Rewards Statement. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Worker Hire Business Process

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-worker-hire-business-process`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Execute worker hire business process; Manage worker hire, transfer and termination records.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common worker hire business process resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-001**: `unsupported`. The complete first-party Workday read was reviewed for Worker Hire Business Process and does not substantiate that scoped capability. Source-scope sentence: "Access the relevant report to view employee wage and tax amounts to ensure that they're correct: * View W-2 Form Data * View US Territory Year End Form Data Security: These domains in the USA Payroll functional area: * *Process: Tax Filing/W-2s (Reports) - USA* * *Process: US Territory Year End Forms (Reports)* * *Reports: Pay Calculation Results for Worker (US Territory Year End Forms)* * Create year-end tax forms using the relevant task: * Create W-2 Forms * Create US Territory Year End Forms Except for U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Worker Hire Business Process. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Set Up, Audit, and Print Year-End Tax Forms (USA): https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html

  - **Oracle / OFU-HCH-001**: `unsupported`. The complete first-party Oracle read was reviewed for Worker Hire Business Process and does not substantiate that scoped capability. Source-scope sentence: "Watch the demo (1:43) * **Empower a healthier world with Oracle Cloud HCM** Learn how the latest HCM innovations help deliver high-quality care and improve frontline worker experiences View the solution brochure (PDF) ## Explore Workforce Scheduling Labor optimization Shift management Worker self-scheduling Scheduling compliance * Labor optimization * Shift management * Worker self-scheduling * Scheduling compliance ### Labor optimization ##### Intelligent scheduling Optimize schedules using rules based on skills, qualifications, FTE hours, overtime, fatigue levels, and other data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Worker Hire Business Process. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Workforce Scheduling: https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

  - **SAP / SFS-HCH-001**: `unsupported`. The complete first-party SAP read was reviewed for Worker Hire Business Process and does not substantiate that scoped capability. Source-scope sentence: "All community This category Blog Knowledge base Users Managed tags AI Search Enter a search word Turn off suggestions Enter a search word Turn off suggestions Enter a user name or rank Turn off suggestions Enter a search word Turn off suggestions Enter a search word Turn off suggestions cancel Turn on suggestions Showing results for Search instead for Did you mean: Success!" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Worker Hire Business Process. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Worker Records Administration

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-worker-records-administration`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Execute contingent worker onboarding.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common worker records administration resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-009**: `unsupported`. The complete first-party Workday read was reviewed for Worker Records Administration and does not substantiate that scoped capability. Source-scope sentence: "Access the relevant report to view employee wage and tax amounts to ensure that they're correct: * View W-2 Form Data * View US Territory Year End Form Data Security: These domains in the USA Payroll functional area: * *Process: Tax Filing/W-2s (Reports) - USA* * *Process: US Territory Year End Forms (Reports)* * *Reports: Pay Calculation Results for Worker (US Territory Year End Forms)* * Create year-end tax forms using the relevant task: * Create W-2 Forms * Create US Territory Year End Forms Except for U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Worker Records Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Set Up, Audit, and Print Year-End Tax Forms (USA): https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html

  - **Oracle / OFU-HCH-009**: `unsupported`. The complete first-party Oracle read was reviewed for Worker Records Administration and does not substantiate that scoped capability. Source-scope sentence: "Watch the demo (1:43) * **Empower a healthier world with Oracle Cloud HCM** Learn how the latest HCM innovations help deliver high-quality care and improve frontline worker experiences View the solution brochure (PDF) ## Explore Workforce Scheduling Labor optimization Shift management Worker self-scheduling Scheduling compliance * Labor optimization * Shift management * Worker self-scheduling * Scheduling compliance ### Labor optimization ##### Intelligent scheduling Optimize schedules using rules based on skills, qualifications, FTE hours, overtime, fatigue levels, and other data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Worker Records Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Workforce Scheduling: https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

  - **SAP / SFS-HCH-009**: `unsupported`. The complete first-party SAP read was reviewed for Worker Records Administration and does not substantiate that scoped capability. Source-scope sentence: "All community This category Blog Knowledge base Users Managed tags AI Search Enter a search word Turn off suggestions Enter a search word Turn off suggestions Enter a user name or rank Turn off suggestions Enter a search word Turn off suggestions Enter a search word Turn off suggestions cancel Turn on suggestions Showing results for Search instead for Did you mean: Success!" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Worker Records Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Workforce Analytics

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-workforce-analytics`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Run workforce analytics and headcount reporting; Run workforce planning headcount analytics.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common workforce analytics resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. OFU-HCM-009 retains 2 global memberships across pinned interfaces; WD-HCM-009 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-HCM-009**: `unsupported`. The complete first-party Oracle read was reviewed for Workforce Analytics and does not substantiate that scoped capability. Source-scope sentence: "Watch the demo (1:43) * **Empower a healthier world with Oracle Cloud HCM** Learn how the latest HCM innovations help deliver high-quality care and improve frontline worker experiences View the solution brochure (PDF) ## Explore Workforce Scheduling Labor optimization Shift management Worker self-scheduling Scheduling compliance * Labor optimization * Shift management * Worker self-scheduling * Scheduling compliance ### Labor optimization ##### Intelligent scheduling Optimize schedules using rules based on skills, qualifications, FTE hours, overtime, fatigue levels, and other data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Workforce Analytics. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Workforce Scheduling: https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

  - **Workday / WD-HCM-009**: `unsupported`. The complete first-party Workday read was reviewed for Workforce Analytics and does not substantiate that scoped capability. Source-scope sentence: "You can configure which fields display on a job requisition by configuring optional fields, security domains, and embedded analytics." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Workforce Analytics. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setup Considerations: Job Requisitions for Recruiting: https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html

  - **SAP / SFS-HCM-009**: `unavailable`. No complete readable correctly scoped first-party source was saved for Workforce Analytics; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Workforce Analytics. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core

### Access Review Campaign

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-access-review-campaign`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Run access review campaigns.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common access review campaign resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / EI-DIP-007**: `unsupported`. The complete first-party Microsoft read was reviewed for Access Review Campaign and does not substantiate that scoped capability. Source-scope sentence: "## Create and perform an access review for guests First, you must be assigned as at least one of the following roles: * User Administrator * (Preview) Microsoft 365 or Microsoft Entra Security Group owner of the group to be reviewed Then, go to the Identity Governance page to ensure that access reviews is ready for your organization." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Access Review Campaign. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage guest access with access reviews - Microsoft Entra ID Governance: https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews

  - **Okta / OK-DIP-007**: `capability_only`. The saved first-party Okta source states: "If the campaign creator has allowed reviewers to select multiple review items simultaneously, they can also select multiple review items and approve or revoke access or reassign the reviews for the selected items." This substantiates only the named product capability adjacent to Access Review Campaign, not the generic declared system boundary.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Access Review Campaign. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Review campaigns: https://help.okta.com/en-us/content/topics/identity-governance/access-certification/iga-ac-review-campaign.htm

  - **Keycloak project / KC-DIP-007**: `unsupported`. The complete first-party Keycloak project read was reviewed for Access Review Campaign and does not substantiate that scoped capability. Source-scope sentence: "An `Identity` plays an important role during the evaluation of policies as they represent the entity to which one or more permissions should be granted or not, providing additional information and attributes that can be relevant to the different access control methods involved during the evaluation of policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Access Review Campaign. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Identity (Keycloak Docs Distribution 26.8.4 API): https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html

### API Token Management

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-api-token-management`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Manage API service tokens.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common api token management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Okta / OK-IAP-007**: `unsupported`. The complete first-party Okta read was reviewed for API Token Management and does not substantiate that scoped capability. Source-scope sentence: "Guides Concepts Journeys API Docs References SDKs Release Notes * API Access Management * Okta Open Source MCP Server * Authorization servers * Cross App Access (XAA) * Okta Agent Gateway * Brands * Sign-up flows * Direct authentication * Event hooks * External Identity Providers * Feature lifecycle management * Role assignment * How Okta works * Inline hooks * Interaction Code grant type * Key rotation * Manage user credentials * Monitor Okta * Multibrand architecture * Multi-tenant solutions * Multifactor authentication * OAuth 2.0 and OIDC overview * OAuth 2.0 and OIDC claims * Redirect vs." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for API Token Management. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Understanding SAML | Okta Developer: https://developer.okta.com/docs/concepts/saml/

  - **Microsoft / EI-IAP-007**: `unsupported`. The complete first-party Microsoft read was reviewed for API Token Management and does not substantiate that scoped capability. Source-scope sentence: "Token lifetimes for access tokens, ID tokens, and SAML2 tokens are controlled by the following policy property: * **Property**: Access Token Lifetime * **Policy property string**: `AccessTokenLifetime` * **Affects**: Access tokens, ID tokens, SAML2 tokens * **Default**: * Access tokens: varies, depending on the client application requesting the token." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for API Token Management. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Configurable Token Lifetimes - Microsoft identity platform: https://learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes

  - **Keycloak project / KC-IAP-007**: `unsupported`. The complete first-party Keycloak project read was reviewed for API Token Management and does not substantiate that scoped capability. Source-scope sentence: "### Admin API ##### Protocol Mappers Discover all built-in protocol mappers and how to use these to define token claims and assertion attributes." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for API Token Management. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Guides: https://www.keycloak.org/guides

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/doc/26f80335aa5a405bbe3c6522ed562bcd/2305/en-US/Performance_and_Goal_Management_in_SAP_SuccessFactors_Test_Script_Legacy_3KB.pdf | truncated | The saved first-party candidate is truncated and supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_SUCCESSFACTORS_PERFORMANCE_AND_GOALS | loading_only | The saved first-party candidate is loading only and supports no claim or absence inference. |
| https://help.sap.com/docs/successfactors-performance-and-goals/implementing-and-managing-performance-management/performance-and-goals | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://help.sap.com/doc/4c01541f1c7b4a3495e98a5b32d94a78/2011/en-US/SAP_SuccessFactors_Metric_Packs_Overview.pdf | truncated | The saved first-party candidate is truncated and supports no claim or absence inference. |

## Source appendix

- https://doc.workday.com/admin-guide/en-us/payroll/payroll-accounting-setup/dan1370796935174.html
- https://www.oracle.com/erp/financial-management/
- https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394
- https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html
- https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/
- https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html
- https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core
- https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews
- https://help.okta.com/en-us/content/topics/identity-governance/access-certification/iga-ac-review-campaign.htm
- https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html
- https://developer.okta.com/docs/concepts/saml/
- https://learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes
- https://www.keycloak.org/guides

## Coverage and handoff

Coverage becomes 558 reviewed / 69 unreviewed / 1674 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 in progress 62/71; T10 in progress 23/73. Batch 92 should review those next 6 records after updated main and green CI are confirmed. 5 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
