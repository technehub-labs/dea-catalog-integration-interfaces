# CR-024 T9+T10 register batch 94 findings: records 223-228 in register order

Review date: 2027-01-02. Scope: T9+T10 register batch 94.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 16 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.
- Pinned ISS exposed_via and external_references name identity-service, while the legacy identity-api row has a separate active registry exposure and different declared references; maintainer/owner remediation required.

## Record assessments

### Session Management

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-session-management`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Bind and manage user sessions.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common session management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Okta / OK-IAP-008**: `unsupported`. The complete first-party Okta read was reviewed for Session Management and does not substantiate that scoped capability. Source-scope sentence: "Guides Concepts Journeys API Docs References SDKs Release Notes * API Access Management * Okta Open Source MCP Server * Authorization servers * Cross App Access (XAA) * Okta Agent Gateway * Brands * Sign-up flows * Direct authentication * Event hooks * External Identity Providers * Feature lifecycle management * Role assignment * How Okta works * Inline hooks * Interaction Code grant type * Key rotation * Manage user credentials * Monitor Okta * Multibrand architecture * Multi-tenant solutions * Multifactor authentication * OAuth 2.0 and OIDC overview * OAuth 2.0 and OIDC claims * Redirect vs." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Session Management. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Understanding SAML | Okta Developer: https://developer.okta.com/docs/concepts/saml/

  - **Microsoft / EI-IAP-008**: `unsupported`. The complete first-party Microsoft read was reviewed for Session Management and does not substantiate that scoped capability. Source-scope sentence: "You can adjust the lifetime of an ID token to control how often the web application expires the application session, and how often it requires the user to be reauthenticated with the Microsoft identity platform (either silently or interactively)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Session Management. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Configurable Token Lifetimes - Microsoft identity platform: https://learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes

  - **Keycloak project / KC-IAP-008**: `unsupported`. The complete first-party Keycloak project read was reviewed for Session Management and does not substantiate that scoped capability. Source-scope sentence: "Users can also manage sessions as well as view history for the account." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Session Management. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Keycloak: https://www.keycloak.org/

### Identity API

- Interface: `dea:integration-interface-identity-api`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Authenticate users via OIDC and OAuth 2.0; Broker authentication to external identity providers; Detect identity protection risk sign-ins; Federate users from LDAP directories; Issue OAuth2/OIDC tokens at token endpoint; Issue and validate access tokens.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common identity api resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration. Pinned ISS exposed_via and external_references name identity-service, while the legacy identity-api row has a separate active registry exposure and different declared references; maintainer/owner remediation required. Legacy anchor is retained without rewriting the pinned binding or exposure.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / Graph API**: `unsupported`. The complete first-party Microsoft read was reviewed for Identity API and does not substantiate that scoped capability. Source-scope sentence: "## Use identity-centric configurations to strengthen network traffic Use the **Global Secure Access APIs** for identity-centric configurations to secure access to private apps and resources, and protect access to the internet, software as a service (SaaS), and Microsoft 365 apps and resources." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Identity API. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Microsoft Entra Identity and Network Access Management APIs on Microsoft Graph - Microsoft Graph: https://learn.microsoft.com/en-us/graph/identity-network-access-overview

  - **Okta / Auth API**: `unsupported`. The complete first-party Okta read was reviewed for Identity API and does not substantiate that scoped capability. Source-scope sentence: "The Devices API (opens new window) is used to manage device identity and lifecycle." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Identity API. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Core Okta API | Okta Developer: https://developer.okta.com/docs/reference/core-okta-api/

  - **Keycloak project / Admin REST API**: `unsupported`. The complete first-party Keycloak project read was reviewed for Identity API and does not substantiate that scoped capability. Source-scope sentence: "An `Identity` plays an important role during the evaluation of policies as they represent the entity to which one or more permissions should be granted or not, providing additional information and attributes that can be relevant to the different access control methods involved during the evaluation of policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Identity API. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Identity (Keycloak Docs Distribution 26.8.4 API): https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html

### Identity

- Interface: `dea:integration-interface-identity-service`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Authenticate users via OIDC and OAuth 2.0; Broker authentication to external identity providers; Detect identity protection risk sign-ins; Federate users from LDAP directories; Issue OAuth2/OIDC tokens at token endpoint; Issue and validate access tokens.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common identity resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / EI-DIP-001**: `unsupported`. The complete first-party Microsoft read was reviewed for Identity and does not substantiate that scoped capability. Source-scope sentence: "## Create and perform an access review for guests First, you must be assigned as at least one of the following roles: * User Administrator * (Preview) Microsoft 365 or Microsoft Entra Security Group owner of the group to be reviewed Then, go to the Identity Governance page to ensure that access reviews is ready for your organization." Semantic review: The generic Identity name is not sufficiently substantiated by an access-review navigation quote; legacy identity binding also requires maintainer review. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Identity. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage guest access with access reviews - Microsoft Entra ID Governance: https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews

  - **Okta / OK-DIP-001**: `unsupported`. The complete first-party Okta read was reviewed for Identity and does not substantiate that scoped capability. Source-scope sentence: "If Smart Review is available for the campaign, click Start Review and select one of the available modes and follow the prompts in the UI: * By Identity * By Resource * By Recommendation (This mode is available only if you've set up Governance Analyzer.) 4." Semantic review: The generic Identity name is not sufficiently substantiated by a review-mode navigation quote; legacy identity binding also requires maintainer review. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Identity. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Review campaigns: https://help.okta.com/en-us/content/topics/identity-governance/access-certification/iga-ac-review-campaign.htm

  - **Keycloak project / KC-DIP-001**: `unsupported`. The complete first-party Keycloak project read was reviewed for Identity and does not substantiate that scoped capability. Source-scope sentence: "An `Identity` plays an important role during the evaluation of policies as they represent the entity to which one or more permissions should be granted or not, providing additional information and attributes that can be relevant to the different access control methods involved during the evaluation of policies." Semantic review: The generic Identity name is not sufficient for a positive rating on the legacy identity-service row; maintainer review is required. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Identity. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Identity (Keycloak Docs Distribution 26.8.4 API): https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html

### Apply & Reconcile

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-apply-reconcile`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Apply configuration to reconcile real infrastructure.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common apply and reconcile resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TF-IAC-002 retains 5 global memberships across pinned interfaces; PUL-IAC-002 retains 5 global memberships across pinned interfaces; RHT-IAC-002 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-002**: `unsupported`. The complete first-party HashiCorp read was reviewed for Apply & Reconcile and does not substantiate that scoped capability. Source-scope sentence: "[id=i-008bef01721ee7f7c] Note: Objects have changed outside of Terraform Terraform detected the following changes made outside of Terraform since the last "terraform apply": # aws_instance.example has been changed ~ resource "aws_instance" "example" { id = "i-008bef01721ee7f7c" tags = { "Name" = "terraform-learn-state-ec2" "drift_example" = "v1" } ~ vpc_security_group_ids = [ + "sg-0226a51361bf1497a", - "sg-0b318a348a4a4e391", ] # (27 unchanged attributes hidden) # (4 unchanged blocks hidden) } This is a refresh-only plan, so Terraform will not take any actions to undo these." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Apply & Reconcile. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage resource drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/state/resource-drift

  - **Pulumi / PUL-IAC-002**: `unsupported`. The complete first-party Pulumi read was reviewed for Apply & Reconcile and does not substantiate that scoped capability. Source-scope sentence: "This page covers how to detect drift and how to reconcile it in one of two ways: re-applying your program so the cloud matches the desired state code (remediation), or accepting the cloud’s state into your program (adoption)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Apply & Reconcile. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Detecting and reconciling drift: https://www.pulumi.com/docs/iac/operations/stack-management/drift/

  - **Red Hat / RHT-IAC-002**: `unsupported`. The complete first-party Red Hat read was reviewed for Apply & Reconcile and does not substantiate that scoped capability. Source-scope sentence: "### Filter events before triggering automation with Event-Driven Ansible Write and apply event filter plugins to transform or discard events before they trigger Event-Driven Ansible actions." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Apply & Reconcile. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

### Drift Detection

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-drift-detection`.
- Declared boundary: `event-stream` / `internal-analyst` / `streaming`; Declared consumer class internal-analyst; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Detect configuration drift against state; Refresh provider schemas and state drift.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common drift detection resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unsupported; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-005**: `capability_only`. The saved first-party HashiCorp source states: "A workspace must satisfy the following prerequisites in order to perform health assessments: * Use Terraform 0.15.4+ to support drift detection, or 1.3.0+ to support both drift detection and continuous validation." This substantiates only the named product capability adjacent to Drift Detection, not the generic declared system boundary.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Drift Detection. It does not establish the declared event-stream internal-analyst streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Use health assessments to detect infrastructure drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/cloud/drift-detection

  - **Pulumi / PUL-IAC-005**: `capability_only`. The saved first-party Pulumi source states: "Create a drift detection and remediation schedule:** ```bash curl -H "Accept: application/vnd.pulumi+json" \ -H "Content-Type: application/json" \ -H "Authorization: token $PULUMI_ACCESS_TOKEN" \ --request POST \ --data '{"scheduleCron":"0 0 * * *","autoRemediate":true}' \ https://api.pulumi.com/api/stacks/{organization}/{project}/{stack}/deployments/drift/schedules ``` Copy ### Setting it up via the Pulumi Service Provider This Pulumi Cloud feature is available in the Pro and Enterprise editions." This substantiates only the named product capability adjacent to Drift Detection, not the generic declared system boundary.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Drift Detection. It does not establish the declared event-stream internal-analyst streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Drift detection and remediation: https://www.pulumi.com/docs/deployments/concepts/drift/

  - **Red Hat / RHT-IAC-005**: `unsupported`. The complete first-party Red Hat read was reviewed for Drift Detection and does not substantiate that scoped capability. Source-scope sentence: "### Automate network intrusion detection and prevention systems Automate the configuration and management of intrusion detection and prevention systems (IDPS) using Ansible." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Drift Detection. It does not establish the declared event-stream internal-analyst streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

### Environment Workspace

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-environment-workspace`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Isolates environments as managed workspaces.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common environment workspace resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TF-IAC-002 retains 5 global memberships across pinned interfaces; PUL-IAC-002 retains 5 global memberships across pinned interfaces; RHT-IAC-002 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-002**: `unsupported`. The complete first-party HashiCorp read was reviewed for Environment Workspace and does not substantiate that scoped capability. Source-scope sentence: "$ terraform state list data.aws_ami.ubuntu aws_instance.example aws_key_pair.deployer aws_security_group.sg_ssh ``` $ terraform state list data.aws_ami.ubuntu aws_instance.example aws_key_pair.deployer aws_security_group.sg_ssh ``` ## Introduce drift To introduce a change to your configuration outside the Terraform workflow, create a new security group with the AWS CLI and export that value as an environment variable." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Environment Workspace. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage resource drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/state/resource-drift

  - **Pulumi / PUL-IAC-002**: `unsupported`. The complete first-party Pulumi read was reviewed for Environment Workspace and does not substantiate that scoped capability. Source-scope sentence: "Continuous reconciliation works well only when: * **Environments are highly consistent.** The program describes everything the environment needs and nothing it doesn’t." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Environment Workspace. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Detecting and reconciling drift: https://www.pulumi.com/docs/iac/operations/stack-management/drift/

  - **Red Hat / RHT-IAC-002**: `unsupported`. The complete first-party Red Hat read was reviewed for Environment Workspace and does not substantiate that scoped capability. Source-scope sentence: "GithubYoutubeTwitter * Developer resources * Cloud learning hub * Interactive labs * Training and certification * Customer support * See all documentation * Product trial center * Red Hat Ecosystem Catalog * Red Hat Store * Buy online (Japan) * Customer Portal Community * Events * How we contribute ### About Red Hat We deliver hardened solutions that make it easier for enterprises to work across platforms and environments, from the core datacenter to the network edge." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Environment Workspace. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://developer.okta.com/docs/concepts/saml/
- https://learn.microsoft.com/en-us/entra/identity-platform/configurable-token-lifetimes
- https://www.keycloak.org/
- https://learn.microsoft.com/en-us/graph/identity-network-access-overview
- https://developer.okta.com/docs/reference/core-okta-api/
- https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html
- https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews
- https://help.okta.com/en-us/content/topics/identity-governance/access-certification/iga-ac-review-campaign.htm
- https://developer.hashicorp.com/terraform/tutorials/state/resource-drift
- https://www.pulumi.com/docs/iac/operations/stack-management/drift/
- https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7
- https://developer.hashicorp.com/terraform/tutorials/cloud/drift-detection
- https://www.pulumi.com/docs/deployments/concepts/drift/

## Coverage and handoff

Coverage becomes 576 reviewed / 51 unreviewed / 1728 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 in progress 65/71; T10 in progress 38/73. Batch 95 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
