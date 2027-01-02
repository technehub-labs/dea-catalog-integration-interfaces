# CR-024 T10 register batch 93 findings: records 217-222 in register order

Review date: 2027-01-02. Scope: T10 register batch 93.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 0 partial / 1 capability_only / 0 contradictory / 17 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Identity Governance Reporting

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-identity-governance-reporting`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Reports on identity risk, entitlements and access hygiene.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common identity governance reporting resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EI-DIP-005 retains 4 global memberships across pinned interfaces; OK-DIP-005 retains 4 global memberships across pinned interfaces; KC-DIP-005 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / EI-DIP-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Identity Governance Reporting and does not substantiate that scoped capability. Source-scope sentence: "## Create and perform an access review for guests First, you must be assigned as at least one of the following roles: * User Administrator * (Preview) Microsoft 365 or Microsoft Entra Security Group owner of the group to be reviewed Then, go to the Identity Governance page to ensure that access reviews is ready for your organization." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Identity Governance Reporting. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage guest access with access reviews - Microsoft Entra ID Governance: https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews

  - **Okta / OK-DIP-005**: `unsupported`. The complete first-party Okta read was reviewed for Identity Governance Reporting and does not substantiate that scoped capability. Source-scope sentence: "If Smart Review is available for the campaign, click Start Review and select one of the available modes and follow the prompts in the UI: * By Identity * By Resource * By Recommendation (This mode is available only if you've set up Governance Analyzer.) 4." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Identity Governance Reporting. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Review campaigns: https://help.okta.com/en-us/content/topics/identity-governance/access-certification/iga-ac-review-campaign.htm

  - **Keycloak project / KC-DIP-005**: `unsupported`. The complete first-party Keycloak project read was reviewed for Identity Governance Reporting and does not substantiate that scoped capability. Source-scope sentence: "An `Identity` plays an important role during the evaluation of policies as they represent the entity to which one or more permissions should be granted or not, providing additional information and attributes that can be relevant to the different access control methods involved during the evaluation of policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Identity Governance Reporting. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Identity (Keycloak Docs Distribution 26.8.4 API): https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html

### Identity Proofing

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-identity-proofing`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Verifies identity documents during onboarding.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common identity proofing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EI-DIP-005 retains 4 global memberships across pinned interfaces; OK-DIP-005 retains 4 global memberships across pinned interfaces; KC-DIP-005 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / EI-DIP-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Identity Proofing and does not substantiate that scoped capability. Source-scope sentence: "## Create and perform an access review for guests First, you must be assigned as at least one of the following roles: * User Administrator * (Preview) Microsoft 365 or Microsoft Entra Security Group owner of the group to be reviewed Then, go to the Identity Governance page to ensure that access reviews is ready for your organization." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Identity Proofing. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage guest access with access reviews - Microsoft Entra ID Governance: https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews

  - **Okta / OK-DIP-005**: `unsupported`. The complete first-party Okta read was reviewed for Identity Proofing and does not substantiate that scoped capability. Source-scope sentence: "If Smart Review is available for the campaign, click Start Review and select one of the available modes and follow the prompts in the UI: * By Identity * By Resource * By Recommendation (This mode is available only if you've set up Governance Analyzer.) 4." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Identity Proofing. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Review campaigns: https://help.okta.com/en-us/content/topics/identity-governance/access-certification/iga-ac-review-campaign.htm

  - **Keycloak project / KC-DIP-005**: `unsupported`. The complete first-party Keycloak project read was reviewed for Identity Proofing and does not substantiate that scoped capability. Source-scope sentence: "An `Identity` plays an important role during the evaluation of policies as they represent the entity to which one or more permissions should be granted or not, providing additional information and attributes that can be relevant to the different access control methods involved during the evaluation of policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Identity Proofing. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Identity (Keycloak Docs Distribution 26.8.4 API): https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html

### Joiner-Mover-Leaver Workflow

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-joiner-mover-leaver-workflow`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Process joiner-mover-leaver lifecycle workflows; Provision and deprovision users via inbound sources.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common joiner-mover-leaver workflow resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / EI-DIP-009**: `unsupported`. The complete first-party Microsoft read was reviewed for Joiner-Mover-Leaver Workflow and does not substantiate that scoped capability. Source-scope sentence: "## Create and perform an access review for guests First, you must be assigned as at least one of the following roles: * User Administrator * (Preview) Microsoft 365 or Microsoft Entra Security Group owner of the group to be reviewed Then, go to the Identity Governance page to ensure that access reviews is ready for your organization." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Joiner-Mover-Leaver Workflow. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage guest access with access reviews - Microsoft Entra ID Governance: https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews

  - **Okta / OK-DIP-009**: `unsupported`. The complete first-party Okta read was reviewed for Joiner-Mover-Leaver Workflow and does not substantiate that scoped capability. Source-scope sentence: "You can also customize the remediation using Okta Workflows." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Joiner-Mover-Leaver Workflow. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Create identity campaigns: https://help.okta.com/en-us/content/topics/identity-governance/access-certification/create-user-campaign.htm

  - **Keycloak project / KC-DIP-009**: `unsupported`. The complete first-party Keycloak project read was reviewed for Joiner-Mover-Leaver Workflow and does not substantiate that scoped capability. Source-scope sentence: "##### Troubleshooting performance issues using JVM thread dumps Capture JVM thread dumps of a Keycloak server to diagnose performance issues ##### Troubleshooting performance issues using Java Flight Recorder (JFR) Create Java Flight Recorder (JFR) recordings of a Keycloak server to diagnose performance issues ### Securing Applications ##### Planning for securing applications and services Understand basic concepts for securing applications." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Joiner-Mover-Leaver Workflow. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Guides: https://www.keycloak.org/guides

### Multi-Factor Authentication

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-multi-factor-authentication`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Challenge and verify multi-factor authentication; Evaluate adaptive MFA policies.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common multi-factor authentication resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / EI-DIP-003**: `unsupported`. The complete first-party Microsoft read was reviewed for Multi-Factor Authentication and does not substantiate that scoped capability. Source-scope sentence: "## Additional information * **Starting July 12, 2021**, if Microsoft Entra B2B customers set up new Google integrations for use with self-service sign-up for their custom or line-of-business applications, authentication with Google identities won't work until authentications are moved to system web-views." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Multi-Factor Authentication. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Microsoft Entra B2B collaboration invitation redemption - Microsoft Entra External ID: https://learn.microsoft.com/en-us/entra/external-id/redemption-experience

  - **Okta / OK-DIP-003**: `unsupported`. The complete first-party Okta read was reviewed for Multi-Factor Authentication and does not substantiate that scoped capability. Source-scope sentence: "Okta assigns resource owners as reviewers when the campaign launches: * If the entitlement owner is unavailable and there is a bundle that includes the entitlement, the bundle owner is assigned as the reviewer if the bundle is included in the resource scope of the campaign." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Multi-Factor Authentication. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Create identity campaigns: https://help.okta.com/en-us/content/topics/identity-governance/access-certification/create-user-campaign.htm

  - **Keycloak project / KC-DIP-003**: `unsupported`. The complete first-party Keycloak project read was reviewed for Multi-Factor Authentication and does not substantiate that scoped capability. Source-scope sentence: "They can update the profile, change passwords, and setup two-factor authentication." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Multi-Factor Authentication. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Keycloak: https://www.keycloak.org/

### Privileged Access Management

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-privileged-access-management`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Activate privileged roles just-in-time (privileged access management).
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common privileged access management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EI-DIP-005 retains 4 global memberships across pinned interfaces; OK-DIP-005 retains 4 global memberships across pinned interfaces; KC-DIP-005 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Microsoft / EI-DIP-005**: `capability_only`. The saved first-party Microsoft source states: "If you want to review users' membership in administrative roles, such as Global Administrator, see Start an access review in Microsoft Entra Privileged Identity Management." This substantiates only the named product capability adjacent to Privileged Access Management, not the generic declared system boundary.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Privileged Access Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Manage guest access with access reviews - Microsoft Entra ID Governance: https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews

  - **Okta / OK-DIP-005**: `unsupported`. The complete first-party Okta read was reviewed for Privileged Access Management and does not substantiate that scoped capability. Source-scope sentence: "Running identity campaigns frequently helps ensure that users have the least privileged access." Semantic review: Least-privilege campaign hygiene does not substantiate privileged access management. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for Privileged Access Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Create identity campaigns: https://help.okta.com/en-us/content/topics/identity-governance/access-certification/create-user-campaign.htm

  - **Keycloak project / KC-DIP-005**: `unsupported`. The complete first-party Keycloak project read was reviewed for Privileged Access Management and does not substantiate that scoped capability. Source-scope sentence: "An `Identity` plays an important role during the evaluation of policies as they represent the entity to which one or more permissions should be granted or not, providing additional information and attributes that can be relevant to the different access control methods involved during the evaluation of policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for Privileged Access Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Identity (Keycloak Docs Distribution 26.8.4 API): https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html

### SAML SSO Assertion

- Interface: `dea:integration-interface-identity-and-access-management-iam-platform-identity-access-services-saml-sso-assertion`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Identity & Access Services sub-system of a Identity and Access Management (IAM) Platform: Issue SAML SSO assertions to apps.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common saml sso assertion resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Okta / OK-IAP-001**: `unsupported`. The complete first-party Okta read was reviewed for SAML SSO Assertion and does not substantiate that scoped capability. Source-scope sentence: "This type of use case is what led to the birth of federated protocols like Security Assertion Markup Language (SAML)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Okta evidence is qualified against the generic declared system reference for SAML SSO Assertion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Understanding SAML | Okta Developer: https://developer.okta.com/docs/concepts/saml/

  - **Microsoft / EI-IAP-001**: `unsupported`. The complete first-party Microsoft read was reviewed for SAML SSO Assertion and does not substantiate that scoped capability. Source-scope sentence: "These settings include: * SAML assertion attributes and NameID formats * OpenID Connect scopes and claims mapping * Redirect URIs and protocol-specific endpoints * Certificate and key configuration for token signing This configuration model lets ISV apps support multiple tenants, each with its own protocol preferences and configuration." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for SAML SSO Assertion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Understand Microsoft's SSO model - Microsoft Entra ID: https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/understand-microsoft-sso-model

  - **Keycloak project / KC-IAP-001**: `unsupported`. The complete first-party Keycloak project read was reviewed for SAML SSO Assertion and does not substantiate that scoped capability. Source-scope sentence: "### Admin API ##### Protocol Mappers Discover all built-in protocol mappers and how to use these to define token claims and assertion attributes." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Keycloak project evidence is qualified against the generic declared system reference for SAML SSO Assertion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Guides: https://www.keycloak.org/guides

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://learn.microsoft.com/en-us/entra/id-governance/manage-guest-access-with-access-reviews
- https://help.okta.com/en-us/content/topics/identity-governance/access-certification/iga-ac-review-campaign.htm
- https://www.keycloak.org/docs-api/latest/javadocs/org/keycloak/authorization/identity/Identity.html
- https://help.okta.com/en-us/content/topics/identity-governance/access-certification/create-user-campaign.htm
- https://www.keycloak.org/guides
- https://learn.microsoft.com/en-us/entra/external-id/redemption-experience
- https://www.keycloak.org/
- https://developer.okta.com/docs/concepts/saml/
- https://learn.microsoft.com/en-us/entra/identity/enterprise-apps/understand-microsoft-sso-model

## Coverage and handoff

Coverage becomes 570 reviewed / 57 unreviewed / 1710 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 in progress 62/71; T10 in progress 35/73. Batch 94 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
