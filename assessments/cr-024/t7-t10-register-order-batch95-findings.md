# CR-024 T9 register batch 95 findings: records 229-234 in register order

Review date: 2027-01-02. Scope: T9 register batch 95.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 0 partial / 1 capability_only / 0 contradictory / 17 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Module Registry

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-module-registry`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Publishes and serves reusable infrastructure modules.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common module registry resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TF-IAC-002 retains 5 global memberships across pinned interfaces; PUL-IAC-002 retains 5 global memberships across pinned interfaces; RHT-IAC-002 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-002**: `unsupported`. The complete first-party HashiCorp read was reviewed for Module Registry and does not substantiate that scoped capability. Source-scope sentence: "[id=i-008bef01721ee7f7c] Note: Objects have changed outside of Terraform Terraform detected the following changes made outside of Terraform since the last "terraform apply": # aws_instance.example has been changed ~ resource "aws_instance" "example" { id = "i-008bef01721ee7f7c" tags = { "Name" = "terraform-learn-state-ec2" "drift_example" = "v1" } ~ vpc_security_group_ids = [ + "sg-0226a51361bf1497a", - "sg-0b318a348a4a4e391", ] # (27 unchanged attributes hidden) # (4 unchanged blocks hidden) } This is a refresh-only plan, so Terraform will not take any actions to undo these." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Module Registry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage resource drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/state/resource-drift

  - **Pulumi / PUL-IAC-002**: `unsupported`. The complete first-party Pulumi read was reviewed for Module Registry and does not substantiate that scoped capability. Source-scope sentence: "Pulumi IDP** turns components, templates, and a private registry into a self-service platform that platform teams curate and developers consume." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Module Registry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Detecting and reconciling drift: https://www.pulumi.com/docs/iac/operations/stack-management/drift/

  - **Red Hat / RHT-IAC-002**: `unsupported`. The complete first-party Red Hat read was reviewed for Module Registry and does not substantiate that scoped capability. Source-scope sentence: "### Manage containers in your private automation hub Manage container images and registries in private automation hub, including pulling, tagging, syncing, and configuring team permissions." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Module Registry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

### Plan & Preview

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-plan-preview`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Plan infrastructure changes for review.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common plan and preview resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-001**: `unsupported`. The complete first-party HashiCorp read was reviewed for Plan & Preview and does not substantiate that scoped capability. Source-scope sentence: "[id=i-008bef01721ee7f7c] Note: Objects have changed outside of Terraform Terraform detected the following changes made outside of Terraform since the last "terraform apply": # aws_instance.example has been changed ~ resource "aws_instance" "example" { id = "i-008bef01721ee7f7c" tags = { "Name" = "terraform-learn-state-ec2" "drift_example" = "v1" } ~ vpc_security_group_ids = [ + "sg-0226a51361bf1497a", - "sg-0b318a348a4a4e391", ] # (27 unchanged attributes hidden) # (4 unchanged blocks hidden) } This is a refresh-only plan, so Terraform will not take any actions to undo these." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Plan & Preview. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage resource drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/state/resource-drift

  - **Pulumi / PUL-IAC-001**: `capability_only`. The saved first-party Pulumi source states: "Update plans - preview-and-approve workflow that pairs well with adoption." This substantiates only the named product capability adjacent to Plan & Preview, not the generic declared system boundary.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Plan & Preview. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Detecting and reconciling drift: https://www.pulumi.com/docs/iac/operations/stack-management/drift/

  - **Red Hat / RHT-IAC-001**: `unsupported`. The complete first-party Red Hat read was reviewed for Plan & Preview and does not substantiate that scoped capability. Source-scope sentence: "## Technology preview ### Bring your own knowledge to the automation intelligent assistant Learn how to extend the automation intelligent assistant with your organization's internal knowledge using the bring-your-own-knowledge capability, enabling customized responses based on your own policies, procedures, and documentation." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Plan & Preview. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

### Policy-as-Code

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-policy-as-code`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Enforces organizational policy on infrastructure changes.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common policy-as-code resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TF-IAC-002 retains 5 global memberships across pinned interfaces; PUL-IAC-002 retains 5 global memberships across pinned interfaces; RHT-IAC-002 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-002**: `unsupported`. The complete first-party HashiCorp read was reviewed for Policy-as-Code and does not substantiate that scoped capability. Source-scope sentence: "Configure and use OPA policies for infrastructure compliance, to establish guarantees around your infrastructure configuration and workflows." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Policy-as-Code. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Use health assessments to detect infrastructure drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/cloud/drift-detection

  - **Pulumi / PUL-IAC-002**: `unsupported`. The complete first-party Pulumi read was reviewed for Policy-as-Code and does not substantiate that scoped capability. Source-scope sentence: "There are two common patterns to set this up with Pulumi: * **Pulumi Kubernetes Operator.** The operator can be configured with `refresh: true`, `continueResyncOnCommitMatch: true`, and a `resyncFrequencySeconds` value to run `pulumi up --refresh` on a tight loop, regardless of whether the source code has changed." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Policy-as-Code. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Detecting and reconciling drift: https://www.pulumi.com/docs/iac/operations/stack-management/drift/

  - **Red Hat / RHT-IAC-002**: `unsupported`. The complete first-party Red Hat read was reviewed for Policy-as-Code and does not substantiate that scoped capability. Source-scope sentence: "Legal Notice ### Theme System default * About Red Hat * Jobs * Events * Locations * Contact Red Hat * Red Hat Blog * Inclusion at Red Hat * Cool Stuff Store * Red Hat Summit Service under maintenance © 2027 Red Hat * Privacy statement * Terms of use * All policies and guidelines * Digital accessibility * Cookie preferences Back to top" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Policy-as-Code. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

### Remote State

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-remote-state`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Inject workspace variables per environment; Lock and persist remote state.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common remote state resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-006**: `unsupported`. The complete first-party HashiCorp read was reviewed for Remote State and does not substantiate that scoped capability. Source-scope sentence: "If you were expecting these changes then you can apply this plan to record the updated values in the Terraform state without changing any remote objects." Semantic review: Recording values in Terraform state without changing remote objects does not substantiate remote state. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Remote State. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage resource drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/state/resource-drift

  - **Pulumi / PUL-IAC-006**: `unsupported`. The complete first-party Pulumi read was reviewed for Remote State and does not substantiate that scoped capability. Source-scope sentence: "This page covers how to detect drift and how to reconcile it in one of two ways: re-applying your program so the cloud matches the desired state code (remediation), or accepting the cloud’s state into your program (adoption)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Remote State. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Detecting and reconciling drift: https://www.pulumi.com/docs/iac/operations/stack-management/drift/

  - **Red Hat / RHT-IAC-006**: `unsupported`. The complete first-party Red Hat read was reviewed for Remote State and does not substantiate that scoped capability. Source-scope sentence: "### Configure credentials to authenticate remote systems and services Create and manage credentials for cloud providers, source control, vaults, and other services, or define custom credential types for your automation." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Remote State. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

### Secret Injection

- Interface: `dea:integration-interface-infrastructure-as-code-iac-platform-infrastructure-as-code-secret-injection`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Infrastructure as Code sub-system of a Infrastructure as Code (IaC) Platform: Injects secrets into plans and applies at runtime.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common secret injection resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TF-IAC-002 retains 5 global memberships across pinned interfaces; PUL-IAC-002 retains 5 global memberships across pinned interfaces; RHT-IAC-002 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **HashiCorp / TF-IAC-002**: `unsupported`. The complete first-party HashiCorp read was reviewed for Secret Injection and does not substantiate that scoped capability. Source-scope sentence: "[id=i-008bef01721ee7f7c] Note: Objects have changed outside of Terraform Terraform detected the following changes made outside of Terraform since the last "terraform apply": # aws_instance.example has been changed ~ resource "aws_instance" "example" { id = "i-008bef01721ee7f7c" tags = { "Name" = "terraform-learn-state-ec2" "drift_example" = "v1" } ~ vpc_security_group_ids = [ + "sg-0226a51361bf1497a", - "sg-0b318a348a4a4e391", ] # (27 unchanged attributes hidden) # (4 unchanged blocks hidden) } This is a refresh-only plan, so Terraform will not take any actions to undo these." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named HashiCorp evidence is qualified against the generic declared system reference for Secret Injection. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage resource drift | Terraform | HashiCorp Developer: https://developer.hashicorp.com/terraform/tutorials/state/resource-drift

  - **Pulumi / PUL-IAC-002**: `unsupported`. The complete first-party Pulumi read was reviewed for Secret Injection and does not substantiate that scoped capability. Source-scope sentence: "Adopt it.** External tooling makes mutations that should be reflected in your program: a security tool adds compliance tags, a cost-optimization tool rightsizes an instance, a key-rotation system updates a secret." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Pulumi evidence is qualified against the generic declared system reference for Secret Injection. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Detecting and reconciling drift: https://www.pulumi.com/docs/iac/operations/stack-management/drift/

  - **Red Hat / RHT-IAC-002**: `unsupported`. The complete first-party Red Hat read was reviewed for Secret Injection and does not substantiate that scoped capability. Source-scope sentence: "### Deploy the automation intelligent assistant on OpenShift Container Platform Deploy the automation intelligent assistant on OpenShift by creating configuration secrets, updating the Operator YAML, and configuring your LLM model." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Secret Injection. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Red Hat Ansible Automation Platform | 2.7 | Red Hat Documentation: https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7

### API Gateway Public

- Interface: `dea:integration-interface-api-gateway-public`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Publishes, secures, throttles and observes APIs on behalf of backend services.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common api gateway public resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration. Legacy anchor is retained without rewriting the pinned binding or exposure.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **AWS / API Gateway**: `unsupported`. The complete first-party AWS read was reviewed for API Gateway Public and does not substantiate that scoped capability. Source-scope sentence: "## Topics * Architecture of API Gateway * Features of API Gateway * API Gateway use cases * Accessing API Gateway * Part of AWS serverless infrastructure * How to get started with Amazon API Gateway * Amazon API Gateway concepts * Choose between REST APIs and HTTP APIs * Get started with the REST API console ## Architecture of API Gateway The following diagram shows API Gateway architecture." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named AWS evidence is qualified against the generic declared system reference for API Gateway Public. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: What is Amazon API Gateway? - Amazon API Gateway: https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html

  - **Microsoft / API Management**: `unsupported`. The complete first-party Microsoft read was reviewed for API Gateway Public and does not substantiate that scoped capability. Source-scope sentence: "Feature support | Classic | V2 | Consumption | Self-hosted | Workspace | | ------------------ | ------- | -- | ----------- | ----------- | --------- | | Credential manager | ✔️ | ✔️ | ✔️ | ❌ | ❌ | ## Gateway throughput and scaling Important Throughput depends on many factors, including the number and rate of concurrent client connections, the kind and number of configured policies, payload sizes, backend API performance, and other factors." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for API Gateway Public. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: API Gateway Overview: https://learn.microsoft.com/en-us/azure/api-management/api-management-gateways-overview

  - **Google Cloud / Apigee**: `unsupported`. The complete first-party Google Cloud read was reviewed for API Gateway Public and does not substantiate that scoped capability. Source-scope sentence: "AI gateway capabilities * Introduction to provisioning * Build your first proxy * Analytics * Publishing * Local development * Advanced API Security * API hub find\_in\_page ### Reference * Management APIs * Policies * Policy errors * Flow variables * Proxy configuration * Endpoint properties info ### Resources * Pricing * Pay-as-you-go * Limits * Release notes * Support * Apigee community Training Training and tutorials ### Apigee and API Management Learn how to develop and manage APIs to build new applications and connected experiences using Google Cloud's Apigee API management platform." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Google Cloud evidence is qualified against the generic declared system reference for API Gateway Public. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Apigee documentation  |  Google Cloud Documentation: https://docs.cloud.google.com/apigee/docs

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.cloud.google.com/api-gateway/docs | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.cloud.google.com/api-gateway/docs/about-api-gateway | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://developer.hashicorp.com/terraform/tutorials/state/resource-drift
- https://www.pulumi.com/docs/iac/operations/stack-management/drift/
- https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/2.7
- https://developer.hashicorp.com/terraform/tutorials/cloud/drift-detection
- https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html
- https://learn.microsoft.com/en-us/azure/api-management/api-management-gateways-overview
- https://docs.cloud.google.com/apigee/docs

## Coverage and handoff

Coverage becomes 582 reviewed / 45 unreviewed / 1746 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 complete 71/71; T10 in progress 38/73. Batch 96 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
