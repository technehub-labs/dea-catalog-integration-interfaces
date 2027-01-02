# CR-024 T7+T9 register batch 66 findings: records 55-60 in register order

Review date: 2027-01-02. Scope: T7+T9 register batch 66.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 4 capability_only / 0 contradictory / 14 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Repository Checkout & Cache

- Interface: `dea:integration-interface-continuous-integration-continuous-delivery-ci-cd-platform-ci-cd-workflows-repository-checkout-cache`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the CI/CD Workflows sub-system of a Continuous Integration / Continuous Delivery (CI/CD) Platform: Check out repositories and restore caches on runners.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common repository checkout and cache resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. GA-CIC-003 retains 3 global memberships across pinned interfaces; GLB-CIC-003 retains 3 global memberships across pinned interfaces; CCI-CIC-003 retains 3 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **GitHub / GA-CIC-003**: `unsupported`. The complete first-party GitHub read was reviewed for Repository Checkout & Cache and does not substantiate that scoped capability. Source-scope sentence: "Once custom deployment protection rules have been created and installed on a repository, you can enable the custom deployment protection rule for any environment in the repository." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named GitHub evidence is qualified against the generic declared system reference for Repository Checkout & Cache. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployments and environments - GitHub Docs: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments

  - **GitLab / GLB-CIC-003**: `unsupported`. The complete first-party GitLab read was reviewed for Repository Checkout & Cache and does not substantiate that scoped capability. Source-scope sentence: "The approval status details are shown: * Eligible approvers * Number of approvals granted, and number of approvals required * Users who have granted approval * History of approvals or rejections ## View blocked deployments Review the status of your deployments, including whether a deployment is blocked." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Repository Checkout & Cache. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployment approvals | GitLab Docs: https://docs.gitlab.com/ci/environments/deployment_approvals/

  - **CircleCI / CCI-CIC-003**: `unsupported`. The complete first-party CircleCI read was reviewed for Repository Checkout & Cache and does not substantiate that scoped capability. Source-scope sentence: "Disable PR approval requirement temporarily * In your repository ruleset, uncheck “Require a pull request before merging” * Also uncheck “Require status checks to pass” initially to avoid being blocked by any test failures * Keep “Block force pushes” enabled to maintain some protection * You can re-enable these protections once your CI pipeline is working correctly 2." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named CircleCI evidence is qualified against the generic declared system reference for Repository Checkout & Cache. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Implementing access control policies in CI/CD pipelines - CircleCI: https://circleci.com/blog/access-control-cicd/

### Self-Hosted Runner Registration

- Interface: `dea:integration-interface-continuous-integration-continuous-delivery-ci-cd-platform-ci-cd-workflows-self-hosted-runner-registration`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the CI/CD Workflows sub-system of a Continuous Integration / Continuous Delivery (CI/CD) Platform: Register self-hosted runners to pools.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common self-hosted runner registration resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **GitHub / GA-CIC-008**: `unsupported`. The complete first-party GitHub read was reviewed for Self-Hosted Runner Registration and does not substantiate that scoped capability. Source-scope sentence: "Note * Workflows that run on self-hosted runners are not run in an isolated container, even if they use environments." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named GitHub evidence is qualified against the generic declared system reference for Self-Hosted Runner Registration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployments and environments - GitHub Docs: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments

  - **GitLab / GLB-CIC-008**: `unsupported`. The complete first-party GitLab read was reviewed for Self-Hosted Runner Registration and does not substantiate that scoped capability. Source-scope sentence: "/ * * * # Deployment approvals * Tier: Premium, Ultimate * Offering: GitLab.com, GitLab Self-Managed, GitLab Dedicated You can require additional approvals for deployments to protected environments." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Self-Hosted Runner Registration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployment approvals | GitLab Docs: https://docs.gitlab.com/ci/environments/deployment_approvals/

  - **CircleCI / CCI-CIC-008**: `unsupported`. The complete first-party CircleCI read was reviewed for Self-Hosted Runner Registration and does not substantiate that scoped capability. Source-scope sentence: "For individual accounts** If you’re using a personal GitHub account for this tutorial, you have a few options to work around the self-approval limitation: 1." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named CircleCI evidence is qualified against the generic declared system reference for Self-Hosted Runner Registration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Implementing access control policies in CI/CD pipelines - CircleCI: https://circleci.com/blog/access-control-cicd/

### Workflow Artifact

- Interface: `dea:integration-interface-continuous-integration-continuous-delivery-ci-cd-platform-ci-cd-workflows-workflow-artifact`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the CI/CD Workflows sub-system of a Continuous Integration / Continuous Delivery (CI/CD) Platform: Upload and download workflow artifacts.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common workflow artifact resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **GitHub / GA-CIC-005**: `unsupported`. The complete first-party GitHub read was reviewed for Workflow Artifact and does not substantiate that scoped capability. Source-scope sentence: "You can use environments to require approval for a job to proceed, restrict which branches can trigger a workflow, gate deployments with custom deployment protection rules, or limit access to secrets." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named GitHub evidence is qualified against the generic declared system reference for Workflow Artifact. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployment environments - GitHub Docs: https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments

  - **GitLab / GLB-CIC-005**: `unsupported`. The complete first-party GitLab read was reviewed for Workflow Artifact and does not substantiate that scoped capability. Source-scope sentence: "The approval status details are shown: * Eligible approvers * Number of approvals granted, and number of approvals required * Users who have granted approval * History of approvals or rejections ## View blocked deployments Review the status of your deployments, including whether a deployment is blocked." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Workflow Artifact. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployment approvals | GitLab Docs: https://docs.gitlab.com/ci/environments/deployment_approvals/

  - **CircleCI / CCI-CIC-005**: `unsupported`. The complete first-party CircleCI read was reviewed for Workflow Artifact and does not substantiate that scoped capability. Source-scope sentence: "Create a test organization * Create a free GitHub organization and invite a secondary account * This gives you a more realistic multi-person workflow for testing For this tutorial, both Option 1 or 2 work well since the key learning objective is understanding how access control works in team environments." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named CircleCI evidence is qualified against the generic declared system reference for Workflow Artifact. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Implementing access control policies in CI/CD pipelines - CircleCI: https://circleci.com/blog/access-control-cicd/

### Workflow Trigger

- Interface: `dea:integration-interface-continuous-integration-continuous-delivery-ci-cd-platform-ci-cd-workflows-workflow-trigger`.
- Declared boundary: `message-topic` / `internal-machine` / `event-push`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the CI/CD Workflows sub-system of a Continuous Integration / Continuous Delivery (CI/CD) Platform: Trigger workflow runs on push and PR events.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common workflow trigger resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unsupported; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **GitHub / GA-CIC-001**: `capability_only`. The saved first-party GitHub source states: "For values of `GITHUB_REF` for each workflow trigger, see Events that trigger workflows." This substantiates only the named product capability adjacent to Workflow Trigger, not the generic declared system boundary.
    - Limit: The named GitHub evidence is qualified against the generic declared system reference for Workflow Trigger. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployments and environments - GitHub Docs: https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments

  - **GitLab / GLB-CIC-001**: `unsupported`. The complete first-party GitLab read was reviewed for Workflow Trigger and does not substantiate that scoped capability. Source-scope sentence: "### Allow self-approval By default, the user who triggers a deployment pipeline can’t also approve the deployment job." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Workflow Trigger. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deployment approvals | GitLab Docs: https://docs.gitlab.com/ci/environments/deployment_approvals/

  - **CircleCI / CCI-CIC-001**: `capability_only`. The saved first-party CircleCI source states: "Once a development lead reviews and approves the changes, they’re merged to the main branch, which triggers the main branch workflow." This substantiates only the named product capability adjacent to Workflow Trigger, not the generic declared system boundary.
    - Limit: The named CircleCI evidence is qualified against the generic declared system reference for Workflow Trigger. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Implementing access control policies in CI/CD pipelines - CircleCI: https://circleci.com/blog/access-control-cicd/

### Case Escalation

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-case-escalation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Perform case escalation per entitlement and SLA.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common case escalation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-002**: `capability_only`. The saved first-party Salesforce source states: "Linda Rosenberg, CloudKicks’ Salesforce admin, proposed the idea of using case management in their existing Service Cloud instance to help manage the process of intake, routing, escalation, response, and resolution of these customer cases." This substantiates only the named product capability adjacent to Case Escalation, not the generic declared system boundary.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Case Escalation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-002**: `unsupported`. The complete first-party Microsoft read was reviewed for Case Escalation and does not substantiate that scoped capability. Source-scope sentence: "In some cases, when long-running production orders are used that span the financial reporting periods, production journals are used to report the production progress and resource consumption by the end of the period." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Case Escalation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Production process overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview

  - **Oracle / OFU-SVC-002**: `unsupported`. The complete first-party Oracle read was reviewed for Case Escalation and does not substantiate that scoped capability. Source-scope sentence: "For payroll-relevant use cases, Manager Concierge Workspace can help managers act on connected compensation, performance, talent, and absence signals, My Help Workspace can help employees track open requests and find updates related to issues such as pay or HR service questions, and Contract Compliance Workspace can help teams monitor contract terms and policy changes, recommend next steps, and complete reviews, approvals, and updates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Case Escalation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

### Case Intake & Routing

- Interface: `dea:integration-interface-customer-relationship-management-crm-system-customer-service-management-case-intake-routing`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Relationship Management (CRM) System: Create and route customer case; Execute email-to-case intake processing.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common case intake and routing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Salesforce / SF-SVC-001**: `capability_only`. The saved first-party Salesforce source states: "Linda Rosenberg, CloudKicks’ Salesforce admin, proposed the idea of using case management in their existing Service Cloud instance to help manage the process of intake, routing, escalation, response, and resolution of these customer cases." This substantiates only the named product capability adjacent to Case Intake & Routing, not the generic declared system boundary.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Case Intake & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Case Management Best Practice Guide | Salesforce Help: https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1

  - **Microsoft / D3-SVC-001**: `unsupported`. The complete first-party Microsoft read was reviewed for Case Intake & Routing and does not substantiate that scoped capability. Source-scope sentence: "In some cases, when long-running production orders are used that span the financial reporting periods, production journals are used to report the production progress and resource consumption by the end of the period." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Case Intake & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Production process overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview

  - **Oracle / OFU-SVC-001**: `unsupported`. The complete first-party Oracle read was reviewed for Case Intake & Routing and does not substantiate that scoped capability. Source-scope sentence: "For payroll-relevant use cases, Manager Concierge Workspace can help managers act on connected compensation, performance, talent, and absence signals, My Help Workspace can help employees track open requests and find updates related to issues such as pay or HR service questions, and Contract Compliance Workspace can help teams monitor contract terms and policy changes, recommend next steps, and complete reviews, approvals, and updates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Case Intake & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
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

- https://docs.github.com/en/actions/reference/workflows-and-actions/deployments-and-environments
- https://docs.gitlab.com/ci/environments/deployment_approvals/
- https://circleci.com/blog/access-control-cicd/
- https://docs.github.com/en/actions/concepts/workflows-and-actions/deployment-environments
- https://help.salesforce.com/s/articleView?id=000390829&language=en_US&type=1
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/production-control/production-process-overview
- https://www.oracle.com/human-capital-management/payroll/

## Coverage and handoff

Coverage becomes 408 reviewed / 219 unreviewed / 1224 vendor-source rows. Tranche status: T7 in progress 10/93; T8 in progress 9/48; T9 in progress 44/71; T10 in progress 3/73. Batch 67 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
