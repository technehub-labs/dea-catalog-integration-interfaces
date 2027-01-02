# CR-024 T7 register batch 74 findings: records 103-108 in register order

Review date: 2027-01-02. Scope: T7 register batch 74.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 0 capability_only / 0 contradictory / 18 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### CSAT Survey

- Interface: `dea:integration-interface-customer-service-ticketing-platform-customer-service-management-csat-survey`.
- Declared boundary: `message-topic` / `external-customer` / `event-push`; Declared consumer class external-customer; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Service Ticketing Platform: Dispatch CSAT surveys at resolution.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common csat survey resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Zendesk / ZD-CSD-004**: `unsupported`. The complete first-party Zendesk read was reviewed for CSAT Survey and does not substantiate that scoped capability. Source-scope sentence: "# Service Level Agreements (SLA), macros, and CSAT SLAs, the different metrics and targets, badges, breaches and achievements, and schedules." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zendesk evidence is qualified against the generic declared system reference for CSAT Survey. It does not establish the declared message-topic external-customer event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Service Level Agreements (SLA), macros, and CSAT - Zendesk help: https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT

  - **Freshworks / FRW-CSD-004**: `unsupported`. The complete first-party Freshworks read was reviewed for CSAT Survey and does not substantiate that scoped capability. Source-scope sentence: "## Designing your 'Thank You' page Once the customer clicks on the primary question to give you their feedback, they will be taken to the **Thank You**page, which can have any combination of the following: * A 'thank you' message * A text box where customers can leave more comments (enable this by checking the **Collect additional feedback** option) * Additional survey questions ## Adding Additional Survey Questions * To add survey questions on the Thank You page, click on the **Add survey questions** link." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Freshworks evidence is qualified against the generic declared system reference for CSAT Survey. It does not establish the declared message-topic external-customer event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setting up customer satisfaction surveys: https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-

  - **Zoho / ZHD-CSD-004**: `unsupported`. The complete first-party Zoho read was reviewed for CSAT Survey and does not substantiate that scoped capability. Source-scope sentence: "All of these reports are displayed in the manager's dashboard, along with other useful data like CSAT ratings, ticket traffic, and agent performance." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zoho evidence is qualified against the generic declared system reference for CSAT Survey. It does not establish the declared message-topic external-customer event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: SaaS help desk software | Customer support for growing teams: https://www.zoho.com/desk/industries/helpdesk-software-for-saas-companies.html

### Knowledge Base

- Interface: `dea:integration-interface-customer-service-ticketing-platform-customer-service-management-knowledge-base`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Customer Service Management sub-system of a Customer Service Ticketing Platform: Serves help-center articles to agents and customers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common knowledge base resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. ZD-CSD-003 retains 5 global memberships across pinned interfaces; FRW-CSD-003 retains 5 global memberships across pinned interfaces; ZHD-CSD-003 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Zendesk / ZD-CSD-003**: `unsupported`. The complete first-party Zendesk read was reviewed for Knowledge Base and does not substantiate that scoped capability. Source-scope sentence: "At Zendesk, we may use this information for purposes that include ensuring basic functionality of our Sites; remembering user preferences, including your cookie preferences; measuring the effectiveness of our Sites, marketing campaigns, and email communications; and personalizing online content." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zendesk evidence is qualified against the generic declared system reference for Knowledge Base. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Service Level Agreements (SLA), macros, and CSAT - Zendesk help: https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT

  - **Freshworks / FRW-CSD-003**: `unsupported`. The complete first-party Freshworks read was reviewed for Knowledge Base and does not substantiate that scoped capability. Source-scope sentence: "For the relevant Freshdesk Omni 2023 articles, see Freshdesk Omni 2023 Knowledge Base Customer satisfaction rating (CSAT rating) remains one of the best ways to gauge how your customers feel about your service and support." Semantic review: The quote is a related-knowledge-base reference, not evidence of the declared knowledge-base capability. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Freshworks evidence is qualified against the generic declared system reference for Knowledge Base. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setting up customer satisfaction surveys: https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-

  - **Zoho / ZHD-CSD-003**: `unsupported`. The complete first-party Zoho read was reviewed for Knowledge Base and does not substantiate that scoped capability. Source-scope sentence: "English **Languages** * العربية * 中文(简体) * 中文(台灣) * Nederlands * English * English (United Kingdom) * Français (France) * Deutsch * हिन्दी * Bahasa Indonesia * 日本語 * Português * Español (España) * Tiếng Việt Default : **English** # Welcome to Zoho Cares Search our knowledge base, ask the community or submit a request." Semantic review: The quote describes searching Zoho’s own help site, not the declared customer-service knowledge-base capability. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zoho evidence is qualified against the generic declared system reference for Knowledge Base. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Desk | Macros: https://help.zoho.com/portal/en/kb/desk/automation/macros

### Macro Application

- Interface: `dea:integration-interface-customer-service-ticketing-platform-customer-service-management-macro-application`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Service Ticketing Platform: Apply macros to ticket responses.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common macro application resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. ZD-CSD-003 retains 5 global memberships across pinned interfaces; FRW-CSD-003 retains 5 global memberships across pinned interfaces; ZHD-CSD-003 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Zendesk / ZD-CSD-003**: `unsupported`. The complete first-party Zendesk read was reviewed for Macro Application and does not substantiate that scoped capability. Source-scope sentence: "# Service Level Agreements (SLA), macros, and CSAT SLAs, the different metrics and targets, badges, breaches and achievements, and schedules." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zendesk evidence is qualified against the generic declared system reference for Macro Application. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Service Level Agreements (SLA), macros, and CSAT - Zendesk help: https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT

  - **Freshworks / FRW-CSD-003**: `unsupported`. The complete first-party Freshworks read was reviewed for Macro Application and does not substantiate that scoped capability. Source-scope sentence: "## Designing your 'Thank You' page Once the customer clicks on the primary question to give you their feedback, they will be taken to the **Thank You**page, which can have any combination of the following: * A 'thank you' message * A text box where customers can leave more comments (enable this by checking the **Collect additional feedback** option) * Additional survey questions ## Adding Additional Survey Questions * To add survey questions on the Thank You page, click on the **Add survey questions** link." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Freshworks evidence is qualified against the generic declared system reference for Macro Application. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setting up customer satisfaction surveys: https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-

  - **Zoho / ZHD-CSD-003**: `unsupported`. The complete first-party Zoho read was reviewed for Macro Application and does not substantiate that scoped capability. Source-scope sentence: "### Save time and effort Instead of performing the same actions repeatedly for multiple tickets, your agents can simply create Macros." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zoho evidence is qualified against the generic declared system reference for Macro Application. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: SaaS help desk software | Customer support for growing teams: https://www.zoho.com/desk/industries/helpdesk-software-for-saas-companies.html

### Organization & Membership

- Interface: `dea:integration-interface-customer-service-ticketing-platform-customer-service-management-organization-membership`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Service Ticketing Platform: Maintain organizations and memberships.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common organization and membership resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Zendesk / ZD-CSD-005**: `unsupported`. The complete first-party Zendesk read was reviewed for Organization & Membership and does not substantiate that scoped capability. Source-scope sentence: "At Zendesk, we may use this information for purposes that include ensuring basic functionality of our Sites; remembering user preferences, including your cookie preferences; measuring the effectiveness of our Sites, marketing campaigns, and email communications; and personalizing online content." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zendesk evidence is qualified against the generic declared system reference for Organization & Membership. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Service Level Agreements (SLA), macros, and CSAT - Zendesk help: https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT

  - **Freshworks / FRW-CSD-005**: `unsupported`. The complete first-party Freshworks read was reviewed for Organization & Membership and does not substantiate that scoped capability. Source-scope sentence: "## Designing your 'Thank You' page Once the customer clicks on the primary question to give you their feedback, they will be taken to the **Thank You**page, which can have any combination of the following: * A 'thank you' message * A text box where customers can leave more comments (enable this by checking the **Collect additional feedback** option) * Additional survey questions ## Adding Additional Survey Questions * To add survey questions on the Thank You page, click on the **Add survey questions** link." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Freshworks evidence is qualified against the generic declared system reference for Organization & Membership. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setting up customer satisfaction surveys: https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-

  - **Zoho / ZHD-CSD-005**: `unsupported`. The complete first-party Zoho read was reviewed for Organization & Membership and does not substantiate that scoped capability. Source-scope sentence: "Zoho ホーム * プレスリリース * Zohoについて * お問い合わせ * Zoho コミュニティ * 製品サポートガイドライン * * 情報セキュリティについて * 知的財産権について * 迷惑メール防止規定 * サービス規約 * プライバシーポリシー * Cookieポリシー * GDPRコンプライアンス * オンライン決済後のキャンセルについて * Zoho ホーム * プレスリリース * Zohoについて * お問い合わせ * セミナー・イベント開催予定 * Zoho コミュニティ * 製品サポートガイドライン * データセンターについて * 情報セキュリティについて * コンプライアンス一覧 * 知的財産権について * 迷惑メール防止規定 * サービス規約 * プライバシーポリシー * Cookieポリシー * GDPRコンプライアンス * 悪用防止規定 * 販売規約 * サイトの利用条件 © 2026, ZOHO Japan Corporation." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zoho evidence is qualified against the generic declared system reference for Organization & Membership. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Desk | Macros: https://help.zoho.com/portal/en/kb/desk/automation/macros

### SLA Policy Enforcement

- Interface: `dea:integration-interface-customer-service-ticketing-platform-customer-service-management-sla-policy-enforcement`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Service Ticketing Platform: Enforce SLA policies on tickets.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common sla policy enforcement resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Zendesk / ZD-CSD-002**: `unsupported`. The complete first-party Zendesk read was reviewed for SLA Policy Enforcement and does not substantiate that scoped capability. Source-scope sentence: "# Service Level Agreements (SLA), macros, and CSAT SLAs, the different metrics and targets, badges, breaches and achievements, and schedules." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zendesk evidence is qualified against the generic declared system reference for SLA Policy Enforcement. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Service Level Agreements (SLA), macros, and CSAT - Zendesk help: https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT

  - **Freshworks / FRW-CSD-002**: `unsupported`. The complete first-party Freshworks read was reviewed for SLA Policy Enforcement and does not substantiate that scoped capability. Source-scope sentence: "## Designing your 'Thank You' page Once the customer clicks on the primary question to give you their feedback, they will be taken to the **Thank You**page, which can have any combination of the following: * A 'thank you' message * A text box where customers can leave more comments (enable this by checking the **Collect additional feedback** option) * Additional survey questions ## Adding Additional Survey Questions * To add survey questions on the Thank You page, click on the **Add survey questions** link." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Freshworks evidence is qualified against the generic declared system reference for SLA Policy Enforcement. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setting up customer satisfaction surveys: https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-

  - **Zoho / ZHD-CSD-002**: `unsupported`. The complete first-party Zoho read was reviewed for SLA Policy Enforcement and does not substantiate that scoped capability. Source-scope sentence: "Knowledge Base Community * Add Request * Add Topic By submitting this form, you agree to the processing of personal data according to our Privacy Policy." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zoho evidence is qualified against the generic declared system reference for SLA Policy Enforcement. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Desk | Macros: https://help.zoho.com/portal/en/kb/desk/automation/macros

### Ticket Intake & Routing

- Interface: `dea:integration-interface-customer-service-ticketing-platform-customer-service-management-ticket-intake-routing`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Customer Service Management sub-system of a Customer Service Ticketing Platform: Create and route tickets to groups.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common ticket intake and routing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Zendesk / ZD-CSD-001**: `unsupported`. The complete first-party Zendesk read was reviewed for Ticket Intake & Routing and does not substantiate that scoped capability. Source-scope sentence: "Edited Oct 28, 2026 3 votes · 1 comment 3 Votes 1 Comment * * * How do I create a first reply time SLA for agent created tickets?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zendesk evidence is qualified against the generic declared system reference for Ticket Intake & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Service Level Agreements (SLA), macros, and CSAT - Zendesk help: https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT

  - **Freshworks / FRW-CSD-001**: `unsupported`. The complete first-party Freshworks read was reviewed for Ticket Intake & Routing and does not substantiate that scoped capability. Source-scope sentence: "When the agent chooses to send it out If you choose to send the survey when the ticket is closed or resolved, you'll need to enable the corresponding email notification under either **Admin > Workflows > Email Notifications > Requester Notifications > Agent closes the ticket**OR **Agent solves the ticket**." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Freshworks evidence is qualified against the generic declared system reference for Ticket Intake & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setting up customer satisfaction surveys: https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-

  - **Zoho / ZHD-CSD-001**: `unsupported`. The complete first-party Zoho read was reviewed for Ticket Intake & Routing and does not substantiate that scoped capability. Source-scope sentence: "Zia also analyzes and identifies anomalies in your team's performance, so that you can be notified if there's something out of the ordinary, like an unusually high number of incoming tickets or multiple irritated responses from the same customer." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Zoho evidence is qualified against the generic declared system reference for Ticket Intake & Routing. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: SaaS help desk software | Customer support for growing teams: https://www.zoho.com/desk/industries/helpdesk-software-for-saas-companies.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://support.zendesk.com/hc/en-us/sections/4405298900506-Service-Level-Agreements-SLA-macros-and-CSAT
- https://support.freshdesk.com/support/solutions/articles/50000007448-setting-up-customer-satisfaction-surveys-legacy-csat-
- https://www.zoho.com/desk/industries/helpdesk-software-for-saas-companies.html
- https://help.zoho.com/portal/en/kb/desk/automation/macros

## Coverage and handoff

Coverage becomes 456 reviewed / 171 unreviewed / 1368 vendor-source rows. Tranche status: T7 in progress 58/93; T8 in progress 9/48; T9 in progress 44/71; T10 in progress 3/73. Batch 75 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
