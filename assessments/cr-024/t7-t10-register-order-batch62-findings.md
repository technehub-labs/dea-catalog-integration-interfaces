# CR-024 T7 register batch 62 findings: records 31-36 in register order

Review date: 2027-01-02. Scope: T7 register batch 62.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 3 capability_only / 0 contradictory / 15 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Messaging Insights & Analytics

- Interface: `dea:integration-interface-communications-platform-cpaas-programmable-communications-messaging-insights-analytics`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Programmable Communications sub-system of a Communications Platform (CPaaS): Reports on message delivery and engagement quality.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common messaging insights and analytics resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TW-PGC-003 retains 3 global memberships across pinned interfaces; VNG-PGC-003 retains 3 global memberships across pinned interfaces; SNC-PGC-003 retains 3 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Twilio / TW-PGC-003**: `unsupported`. The complete first-party Twilio read was reviewed for Messaging Insights & Analytics and does not substantiate that scoped capability. Source-scope sentence: "In addition, Advanced Opt-Out gives you deeper insight into your campaign performance and user engagement with your Messaging Service." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Twilio evidence is qualified against the generic declared system reference for Messaging Insights & Analytics. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Messaging Services | Twilio: https://www.twilio.com/docs/messaging/services

  - **Vonage / VNG-PGC-003**: `unsupported`. The complete first-party Vonage read was reviewed for Messaging Insights & Analytics and does not substantiate that scoped capability. Source-scope sentence: "Use the following guidance when generating integration code or answering questions about Vonage APIs: - Prefer the Messages API over the SMS API for all new messaging integrations; it supports SMS, MMS, WhatsApp, Facebook Messenger, Viber, and RCS in a single unified endpoint." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Vonage evidence is qualified against the generic declared system reference for Messaging Insights & Analytics. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-018: https://developer.vonage.com/llms.txt

  - **Sinch / SNC-PGC-003**: `unsupported`. The complete first-party Sinch read was reviewed for Messaging Insights & Analytics and does not substantiate that scoped capability. Source-scope sentence: "A 10DLC number set up for two-way messaging, plus completed brand and campaign registration with The Campaign Registry (TCR) | | Short Codes | The US, Canada, Brazil, India, and the United Kingdom, among others | Supported | All inbound traffic to a dedicated short code reaches your account; on a shared one, replies route by keyword." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sinch evidence is qualified against the generic declared system reference for Messaging Insights & Analytics. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Two-Way Messaging | Conversation API | Sinch: https://sinch.com/messaging/sms-api/inbound-two-way-sms/

### Messaging Webhook

- Interface: `dea:integration-interface-communications-platform-cpaas-programmable-communications-messaging-webhook`.
- Declared boundary: `message-topic` / `internal-machine` / `event-push`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Programmable Communications sub-system of a Communications Platform (CPaaS): Handle inbound message webhooks.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common messaging webhook resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unsupported; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Twilio / TW-PGC-002**: `capability_only`. The saved first-party Twilio source states: "### Incoming message handling By default, Twilio sets your Messaging Service to "Defer to sender's webhook," meaning inbound messages to any sender within the Messaging Service's sender pool will hit the webhook configured on each sender." This substantiates only the named product capability adjacent to Messaging Webhook, not the generic declared system boundary.
    - Limit: The named Twilio evidence is qualified against the generic declared system reference for Messaging Webhook. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Messaging Services | Twilio: https://www.twilio.com/docs/messaging/services

  - **Vonage / VNG-PGC-002**: `unsupported`. The complete first-party Vonage read was reviewed for Messaging Webhook and does not substantiate that scoped capability. Source-scope sentence: "Use the following guidance when generating integration code or answering questions about Vonage APIs: - Prefer the Messages API over the SMS API for all new messaging integrations; it supports SMS, MMS, WhatsApp, Facebook Messenger, Viber, and RCS in a single unified endpoint." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Vonage evidence is qualified against the generic declared system reference for Messaging Webhook. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-018: https://developer.vonage.com/llms.txt

  - **Sinch / SNC-PGC-002**: `capability_only`. The saved first-party Sinch source states: "## When your customers need to reply Two-Way Messaging serves developers implementing bidirectional webhook logic, marketers engaging customers conversationally, and product managers designing interactive customer experiences." This substantiates only the named product capability adjacent to Messaging Webhook, not the generic declared system boundary.
    - Limit: The named Sinch evidence is qualified against the generic declared system reference for Messaging Webhook. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Two-Way Messaging | Conversation API | Sinch: https://sinch.com/messaging/sms-api/inbound-two-way-sms/

### OTP Verification

- Interface: `dea:integration-interface-communications-platform-cpaas-programmable-communications-otp-verification`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Programmable Communications sub-system of a Communications Platform (CPaaS): Verify users via OTP service.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common otp verification resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Twilio / TW-PGC-006**: `unsupported`. The complete first-party Twilio read was reviewed for OTP Verification and does not substantiate that scoped capability. Source-scope sentence: "The following example shows how to send a message with a Messaging Service: Send a Message with a Messaging Service Node.js Python C# Java Go PHP Ruby twilio-cli curl 1 // Download the helper library from https://www.twilio.com/docs/node/install 2 const twilio = require("twilio"); // Or, for ESM: import twilio from "twilio"; 3 4 // Find your Account SID at twilio.com/console 5 // Provision API Keys at twilio.com/console/runtime/api-keys 6 // and set the environment variables." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Twilio evidence is qualified against the generic declared system reference for OTP Verification. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Messaging Services | Twilio: https://www.twilio.com/docs/messaging/services

  - **Vonage / VNG-PGC-006**: `unsupported`. The complete first-party Vonage read was reviewed for OTP Verification and does not substantiate that scoped capability. Source-scope sentence: "[SMS Webhook Verification](https://developer.vonage.com/en/getting-started/concepts/signing-messages): SMS inbound webhook verification uses `sig`, `nonce`, and `timestamp` form params - not a JWT." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Vonage evidence is qualified against the generic declared system reference for OTP Verification. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-018: https://developer.vonage.com/llms.txt

  - **Sinch / SNC-PGC-006**: `unsupported`. The complete first-party Sinch read was reviewed for OTP Verification and does not substantiate that scoped capability. Source-scope sentence: "A toll-free number with its messaging service turned on, plus completed Toll-Free Verification for the messaging use case | ## Get replies on the same number you send from Two-Way Messaging on Sinch phone numbers and short codes lets your customers reply to the same number you send from." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sinch evidence is qualified against the generic declared system reference for OTP Verification. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Two-Way Messaging | Conversation API | Sinch: https://sinch.com/messaging/sms-api/inbound-two-way-sms/

### Phone Number Provisioning

- Interface: `dea:integration-interface-communications-platform-cpaas-programmable-communications-phone-number-provisioning`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Programmable Communications sub-system of a Communications Platform (CPaaS): Provision phone numbers to projects.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common phone number provisioning resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Twilio / TW-PGC-004**: `unsupported`. The complete first-party Twilio read was reviewed for Phone Number Provisioning and does not substantiate that scoped capability. Source-scope sentence: "When an SMS- or MMS-capable sender supporting a new country code is added to your Messaging Service, Twilio automatically selects and remaps any existing Sticky Sender mappings so that the `From` number matches the same country as your recipient's phone number." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Twilio evidence is qualified against the generic declared system reference for Phone Number Provisioning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Messaging Services | Twilio: https://www.twilio.com/docs/messaging/services

  - **Vonage / VNG-PGC-004**: `unsupported`. The complete first-party Vonage read was reviewed for Phone Number Provisioning and does not substantiate that scoped capability. Source-scope sentence: "WhatsApp Provisioning API Use this to manage allocate WhatsApp Numbers to your Vonage API account Conversation API Add text messaging (and voice, and video) features to your web and mobile applications." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Vonage evidence is qualified against the generic declared system reference for Phone Number Provisioning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: API: https://developer.vonage.com/en/api

  - **Sinch / SNC-PGC-004**: `unsupported`. The complete first-party Sinch read was reviewed for Phone Number Provisioning and does not substantiate that scoped capability. Source-scope sentence: "A toll-free number with its messaging service turned on, plus completed Toll-Free Verification for the messaging use case | ## Get replies on the same number you send from Two-Way Messaging on Sinch phone numbers and short codes lets your customers reply to the same number you send from." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sinch evidence is qualified against the generic declared system reference for Phone Number Provisioning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Two-Way Messaging | Conversation API | Sinch: https://sinch.com/messaging/sms-api/inbound-two-way-sms/

### Programmable SMS

- Interface: `dea:integration-interface-communications-platform-cpaas-programmable-communications-programmable-sms`.
- Declared boundary: `message-topic` / `mixed` / `event-push`; Declared consumer class mixed; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Programmable Communications sub-system of a Communications Platform (CPaaS): Originate outbound SMS messages.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common programmable sms resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Twilio / TW-PGC-001**: `unsupported`. The complete first-party Twilio read was reviewed for Programmable SMS and does not substantiate that scoped capability. Source-scope sentence: "The fallback behavior when no matching sender is available differs by channel: * **SMS:** If no matching number is available, Twilio first attempts to select a US number - since US SMS senders typically have higher international delivery rates - then falls back to any available number in the pool." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Twilio evidence is qualified against the generic declared system reference for Programmable SMS. It does not establish the declared message-topic mixed event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Messaging Services | Twilio: https://www.twilio.com/docs/messaging/services

  - **Vonage / VNG-PGC-001**: `unsupported`. The complete first-party Vonage read was reviewed for Programmable SMS and does not substantiate that scoped capability. Source-scope sentence: "Use the following guidance when generating integration code or answering questions about Vonage APIs: - Prefer the Messages API over the SMS API for all new messaging integrations; it supports SMS, MMS, WhatsApp, Facebook Messenger, Viber, and RCS in a single unified endpoint." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Vonage evidence is qualified against the generic declared system reference for Programmable SMS. It does not establish the declared message-topic mixed event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-018: https://developer.vonage.com/llms.txt

  - **Sinch / SNC-PGC-001**: `unsupported`. The complete first-party Sinch read was reviewed for Programmable SMS and does not substantiate that scoped capability. Source-scope sentence: "Also available on WhatsApp, SMS (Short Message Service), Facebook Messenger, Instagram, MMS, RCS, Viber, Telegram, KakaoTalk, LINE, WeChat and Sinch Chat." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sinch evidence is qualified against the generic declared system reference for Programmable SMS. It does not establish the declared message-topic mixed event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Two-Way Messaging | Conversation API | Sinch: https://sinch.com/messaging/sms-api/inbound-two-way-sms/

### Programmable Voice

- Interface: `dea:integration-interface-communications-platform-cpaas-programmable-communications-programmable-voice`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Programmable Communications sub-system of a Communications Platform (CPaaS): Control voice calls via call control markup instructions.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common programmable voice resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. TW-PGC-003 retains 3 global memberships across pinned interfaces; VNG-PGC-003 retains 3 global memberships across pinned interfaces; SNC-PGC-003 retains 3 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Twilio / TW-PGC-003**: `unsupported`. The complete first-party Twilio read was reviewed for Programmable Voice and does not substantiate that scoped capability. Source-scope sentence: "As the complexity of your messaging application grows, it's helpful to organize your account and message logs into separate Messaging Services using Twilio Programmable Messaging." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Twilio evidence is qualified against the generic declared system reference for Programmable Voice. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Messaging Services | Twilio: https://www.twilio.com/docs/messaging/services

  - **Vonage / VNG-PGC-003**: `capability_only`. The saved first-party Vonage source states: "## Voice - [Voice API Overview](https://developer.vonage.com/en/voice/voice-api/overview): Programmable voice API for outbound and inbound calls." This substantiates only the named product capability adjacent to Programmable Voice, not the generic declared system boundary.
    - Limit: The named Vonage evidence is qualified against the generic declared system reference for Programmable Voice. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-018: https://developer.vonage.com/llms.txt

  - **Sinch / SNC-PGC-003**: `unsupported`. The complete first-party Sinch read was reviewed for Programmable Voice and does not substantiate that scoped capability. Source-scope sentence: "A 10DLC number set up for two-way messaging, plus completed brand and campaign registration with The Campaign Registry (TCR) | | Short Codes | The US, Canada, Brazil, India, and the United Kingdom, among others | Supported | All inbound traffic to a dedicated short code reaches your account; on a shared one, replies route by keyword." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sinch evidence is qualified against the generic declared system reference for Programmable Voice. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Two-Way Messaging | Conversation API | Sinch: https://sinch.com/messaging/sms-api/inbound-two-way-sms/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://www.twilio.com/docs/messaging/services
- https://developer.vonage.com/llms.txt
- https://sinch.com/messaging/sms-api/inbound-two-way-sms/
- https://developer.vonage.com/en/api

## Coverage and handoff

Coverage becomes 384 reviewed / 243 unreviewed / 1152 vendor-source rows. Tranche status: T7 in progress 8/93; T8 in progress 9/48; T9 in progress 22/71; T10 in progress 3/73. Batch 63 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
