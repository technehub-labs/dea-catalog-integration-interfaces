# CR-024 card payment transaction authorization evidence review pilot

## Scope and pinned binding

This tranche reviews one service-bound interface:

- Interface: `dea:integration-interface-card-payment-network-authorization-clearing-settlement-transaction-authorization`
- Pinned ISS service: `dea:information-system-service-card-payment-network-authorization-clearing-settlement-transaction-authorization`
- Exposure relationship: `rel:if-0010-exposes`, active in the pinned Integration Interface relationship registry; the pinned ISS service also declares the interface in `exposed_via`.

Immutable baseline:
- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Application Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is `active/proposed`, classified `rest-api` and `request-response`, with mixed consumers. The pinned ISS service is `active/proposed`, has a published offering, and declares the interface in `exposed_via`. The offering is: “Authorize card-present and card-not-present transactions; Score authorization fraud in real time.” This is a business-level service statement, not a technical contract.

## Evidence findings

### Visa

Visa's first-party VisaNet Connect - Acceptance documentation describes a RESTful API suite for acquirers, acquirer-processors and approved technology partners. An acquirer-side client sends PAN- or token-based authorization requests to Visa; Visa validates and enriches the request, routes it to the issuer, receives the issuer's approve/decline decision and returns a translated API response to the client. The Authorization API requests approval. Capture is a separate follow-on API required to initiate clearing and settlement of an approved authorization. Production use is subject to acquirer and Visa approval.

Visa Platform Connect documentation describes a different integration surface: a merchant request is mapped to Visa ISO-formatted 0100/0200 authorization messages, routed to the issuer or stand-in processing, and answered with 0110/0210 authorization response messages, which are mapped back to the merchant API. This demonstrates that “Visa authorization” does not denote one universal interface protocol. The API façade and the network message exchange are related but distinct boundaries.

Visa's first-party product documentation also describes Visa Advanced Authorization as a real-time issuer risk-scoring capability supporting authorization decisions. It does not establish that the score is an operation of the VisaNet Connect Authorization API. The ISS offering may therefore compose network authorization with an adjacent issuer-side risk-scoring capability.

### Mastercard

Mastercard's first-party Switching Services description defines authorization as transporting authorization requests, responses, cancellations and advisement messages to verify cardholder identity, card authenticity and availability of funds at purchase time. It distinguishes authorization from clearing and settlement, which are performed by separate network systems.

Mastercard Decision Intelligence Pro is separately described as a real-time risk decisioning capability that supplies a transaction score and integrates with issuer authorisation flows. The public material does not establish that this scoring product is an operation of the Mastercard switching authorization interface.

The public Mastercard switching material is conceptual. It does not provide the REST API specification, message profile, request/response schema, correlation model, response-code taxonomy, timing, timeout, reversal or versioning details needed to substantiate the record's `rest-api` classification or a normalized cross-vendor contract.

## Cross-vendor and boundary assessment

The three external-reference rows do not establish three independent vendors. “Card Networks (VisaNet / Mastercard)” is a composite reference to the same two network publishers named separately in the Visa and Mastercard rows. It contributes zero additional independent publishers. The actual evidence base contains two distinct publishers.

The sources substantiate the broad card authorization domain, but they do not demonstrate one substitutable REST API boundary:
- Visa documents a product-specific REST acquirer interface and a separate ISO 8583-style network message exchange.
- Mastercard describes network authorization message flows but does not publicly specify an equivalent REST interface in the material reviewed.
- Both vendors describe issuer-facing risk-scoring products, but these are separate capabilities and are not shown to be operations of the same network authorization API.
- Capture/clearing/settlement is a subsequent lifecycle stage, not the authorization decision itself.

The record therefore conflates at least three concerns: acquirer-to-network authorization submission, network-to-issuer authorization message exchange and issuer-side fraud/risk decision support. These may be composed in an end-to-end service, but the constituent boundaries and contracts must remain explicit.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:
1. Decide whether the interface denotes an acquirer-facing network API, a network authorization message boundary, an issuer authorization decision service, or a composed service with separately modelled interfaces.
2. Identify producer/provider and consumer roles: merchant, acquirer, processor, network, issuer and any stand-in processor.
3. Specify protocol and profile for each implementation, including REST resource/operation contracts and/or the applicable network message standard. Do not apply `rest-api` to a network message boundary without evidence.
4. Define request and response schemas, transaction/correlation identifiers, idempotency and duplicate handling, response codes, approval/decline/referral semantics, partial approvals, timeouts, retries, reversals, cancellations and advice.
5. Separate authorization from capture, clearing and settlement. Specify the authorization lifecycle and how a subsequent capture references an approved authorization.
6. Define the role and timing of fraud scoring, its producer and consumer, score schema, decision ownership and whether it is a separate issuer-facing service or an integrated network capability.
7. Obtain authoritative Mastercard technical specifications and confirm exact product/profile scope for both network implementations. Confirm the Visa product/version and regional availability applicable to the intended boundary.

The owner should decide whether to retain one composed service with separately defined interfaces or split the model into distinct API, network-message and risk-decisioning boundaries. Product-category similarity is not evidence of a common contract.

## Governance outcome

- Interface and pinned ISS service remain `active/proposed`.
- Reviewer recommendation is `remediate_boundary_definition`.
- The declared three-reference list represents only two distinct publishers.
- No source catalogue record, lifecycle value, approval value or relationship was changed.
- Owner decision remains outstanding under issue #12.
- This is one additional representative review, not a population-wide assessment.

## Source register

- Visa, *Getting started with VisaNet Connect - Acceptance*: https://developer.visa.com/docs/visanet-connect-acceptance (publication/update date not disclosed; retrieved 2026-12-24).
- Visa Acceptance Solutions, *Processing Data Flow*, Visa Platform Connect: https://developer.visaacceptance.com/docs/vas/en-us/payments/acq/all/na/payments-acq/home-acq/payments-acq-processing-data-flow.html (publication/update date not disclosed; retrieved 2026-12-24).
- Visa, *Visa risk models for cards*: https://www.visa.com/en-us/products/visa-risk-models-cards (publication/update date not disclosed; retrieved 2026-12-24).
- Mastercard, *Mastercard Switching explained*: https://www.mastercard.com/eea/switching-services/our-technology/transaction.html (publication/update date not disclosed; retrieved 2026-12-24).
- Mastercard, *Decision Intelligence Pro*: https://www.mastercard.com/gb/en/business/cybersecurity-fraud-prevention/risk-decisioning/decision-intelligence.html (publication/update date not disclosed; retrieved 2026-12-24).

Where the publisher does not disclose a publication/update date, retrieval date is not represented as publication date.