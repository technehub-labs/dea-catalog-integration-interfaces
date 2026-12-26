# CR-024 Chargeback & Representment evidence review pilot

## Scope and pinned binding

This tranche reviews one service-bound interface:

- Interface: dea:integration-interface-card-payment-network-authorization-clearing-settlement-chargeback-representment
- Pinned ISS service: dea:information-system-service-card-payment-network-authorization-clearing-settlement-chargeback-representment
- Exposure relationship: rel:if-0004-exposes, active in the pinned Integration Interface relationship registry; the pinned ISS service also declares the interface in exposed_via.

Immutable baseline:

- Integration Interface: 814d17c1825abc6c7adbc7f729aef85db91013a3
- Information System Services: 99ee85017e3b1ae9e77d2f471781791ff942b8c2
- Application Components: 1530a667a9eace490fa3344d9afa32fabfb93e64

The interface is active/proposed, classified rest-api, external-partner and request-response. The pinned ISS service is active/proposed, has a published offering, and declares the interface in exposed_via. Its offering is: "Process chargeback and representment lifecycle." This is a business-level service statement, not a technical contract.

## Evidence findings

### Visa

Visa Acceptance Solutions describes chargeback representment as an acquirer-mediated process. A merchant reviews the dispute reason, assembles evidence relevant to the reason code, and submits its response through the acquiring bank for issuer review. The public material establishes the process and evidence purpose, but does not publish a complete case-management REST contract for the declared interface.

Visa's Visa Direct API reference includes chargeback, chargeback reversal and representment transaction message types. It also identifies transaction correlation fields such as retrieval reference number and system trace audit number. This is useful evidence that Visa has structured transaction-level dispute-related messages and correlation identifiers. It must not be silently treated as the generic merchant dispute case API: the Visa Direct reference is product/domain-specific and does not establish a full case resource model, document lifecycle, evidence schema or dispute state-transition API for the interface under review.

### Mastercard

Mastercard's Chargebacks Made Simple guide describes chargebacks as rules-based, time-sensitive workflows through which issuers and acquirers determine liability for disputed transactions. It states that only an issuer can initiate a chargeback and distinguishes chargebacks from compliance cases.

Mastercard's dispute-management product material identifies Mastercom as the platform used by issuers and acquirers to track and manage disputes throughout the lifecycle. The public materials substantiate the product and business process, but do not expose a public REST API specification, endpoint set, request/response schemas, document-upload contract, callback model, authentication profile or versioning policy. Operational access through Mastercard Connect is not evidence of a vendor-neutral REST contract matching this catalogue record.

## Cross-vendor and boundary assessment

The three external-reference rows do not establish three independent vendors. "Card Networks (VisaNet / Mastercard)" is a composite reference to the same two network publishers named separately in the Visa and Mastercard rows. It contributes zero additional independent publishers. The evidence base therefore contains two distinct publishers, not three.

The sources corroborate the broad chargeback and representment domain, but do not establish one substitutable REST boundary:

- Visa documents an acquirer-mediated merchant representment process and a Visa Direct transaction API reference containing dispute-related message types. These sources do not establish one generic merchant dispute case API.
- Mastercard documents network rules and Mastercom dispute case management, but the reviewed public materials do not expose the underlying API contract.
- The parties and direction differ across the lifecycle. Issuers initiate chargebacks; acquirers receive them and may submit representment; merchants supply evidence through acquirer channels; issuers evaluate the representment. An end-to-end lifecycle may involve several distinct interfaces.
- The published ISS offering does not identify which participant-facing interaction the declared REST interface represents.

The record therefore risks conflating merchant evidence intake, acquirer-to-network representment, issuer case response and network dispute case management. These are related lifecycle steps, not automatically one API boundary.

## Recommendation

Reviewer recommendation: remediate_boundary_definition.

Before an owner admission decision:

1. Decide whether the interface denotes merchant-to-acquirer evidence submission, acquirer-to-network representment, issuer response, network case management, or a composed lifecycle service with separately modelled interfaces.
2. Identify provider and consumer roles explicitly, including merchant, acquirer, issuer, processor, network and dispute platform.
3. Specify the protocol and actual REST resources/operations. If any network leg uses message or file exchange, model and specify that boundary rather than applying rest-api by assumption.
4. Define case, transaction and event identifiers; reason-code taxonomies; evidence/document types, size and format limits; attachment transport; acknowledgements; status transitions; and audit requirements.
5. Define lifecycle timing and rules: response deadlines, representment windows, pre-arbitration/arbitration escalation, reversals, liability outcomes, retries and duplicate handling.
6. Obtain authoritative Mastercard technical interface documentation and confirm the exact Visa product and API profile intended by the catalogue record.
7. Reconcile the composite external reference. It duplicates Visa and Mastercard and does not substantiate a third independent vendor system.

The owner should decide whether to retain one composed service with separately specified interfaces or split the participant-facing and network-facing interactions. Product-category similarity is not evidence of a common contract.

## Governance outcome

- Interface and pinned ISS service remain active/proposed.
- Reviewer recommendation is remediate_boundary_definition.
- The three declared reference rows represent only two distinct network publishers.
- No source catalogue record, lifecycle value, approval value or relationship was changed.
- Owner decision remains outstanding under issue #12.
- This is one additional representative review, not a population-wide assessment.

## Source register

- Visa, Chargeback representment: https://www.visa.com/en-us/solutions/acceptance/manage-disputes/representment (publication/update date not disclosed; retrieved 2026-12-26).
- Visa Developer, Visa Direct API Reference: https://developer.visa.com/api-reference/visa_direct/reference (publication/update date not disclosed; retrieved 2026-12-26).
- Mastercard, Chargebacks Made Simple Guide: https://www.mastercard.com/content/dam/mccom/shared/business/support/rules-pdfs/chargebacks-made-simple-guide.pdf (©2023; retrieved 2026-12-26).
- Mastercard, Dispute Management: https://www.mastercard.com/global/en/business/cybersecurity-fraud-prevention/dispute-management.html (publication/update date not disclosed; retrieved 2026-12-26).

Where the publisher does not disclose a publication/update date, retrieval date is not represented as publication date.
