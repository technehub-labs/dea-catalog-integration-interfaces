# CR-024 3DS challenge routing evidence review pilot

## Scope and pinned binding

This tranche reviews one service-bound interface:

- Interface: `dea:integration-interface-payment-processing-platform-payments-3ds-challenge-routing`
- Pinned ISS service: `dea:information-system-service-payment-processing-platform-payments-3ds-challenge-routing`
- Exposure relationship: `rel:if-0489-exposes`
- Declared external systems: Stripe Payments Platform, PayPal and Adyen Payments Platform.

Immutable baseline:
- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Application Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is `active/proposed`, classified `rest-api`, `external-customer` and `request-response`. The pinned ISS service is `active/proposed`, has a published offering and declares this interface in `exposed_via`. Its offering is “Route 3DS authentication challenges.” This is a business-level service statement, not a technical contract.

## Standards context: EMV 3-D Secure

EMVCo maintains the EMV 3DS specifications and product approval processes. The protocol defines messages, data and channels used for authentication between merchant and issuer domains. The challenge flow is not a single request-response exchange: an issuer ACS can request a challenge in its Authentication Response, the 3DS Requestor/Server and client proceed with the challenge, the cardholder interacts with the ACS, and the ACS returns the result through the 3DS message flow.

The EMVCo public specification index lists a v6.0 3DS specification bulletin configuration published on 18 December 2026. This is not by itself sufficient to identify the normative protocol version implemented by each vendor reference. The applicable protocol/core specification, bulletins and browser/app profile must be pinned for any production contract.

EMVCo's protocol is the standards-level commonality. It does not make each PSP's external API or orchestration surface identical.

## Vendor evidence findings

### Stripe

Stripe documents 3DS authentication as part of its payment flow. A PaymentIntent can transition to `requires_action` when additional authentication is required. The integration then handles the `next_action` through Stripe.js or a mobile SDK. Stripe's SCA flow guidance also distinguishes authentication from subsequent authorization and capture.

This supports Stripe's 3DS challenge handling, but not a standalone, provider-neutral challenge-routing REST API. The issuer determines whether further authentication is required; Stripe's payment and client SDK integration coordinates the action.

### PayPal

PayPal documents `Authentication_Status` values for 3DS, including `C` for challenge required, as well as authentication outcomes and liability-shift handling. Its Expanded Checkout Orders API separately documents a `PAYER_ACTION_REQUIRED` state and a HATEOAS payer-action link that redirects the buyer for additional authentication.

These are evidence of 3DS challenge state and buyer action within PayPal checkout. They are distinct API-level representations, not a single generic challenge-routing operation. The evidence does not establish an API contract substitutable with Stripe or Adyen.

### Adyen

Adyen documents native and redirect 3DS2 implementations. For native integrations, the issuer determines whether the transaction is frictionless or requires a challenge. The payment response can return a `ChallengeShopper` result/action, after which the client presents the issuer challenge and submits additional details. Adyen also documents standalone authentication, which separates authentication from the later payment authorization.

This supports Adyen's 3DS challenge handling within its Checkout API and client integration, but not a provider-neutral challenge-routing REST contract. Adyen's Sessions, Advanced, native, redirect and standalone flows must not be collapsed into one interface without a defined abstraction.

## Cross-vendor and boundary assessment

Three distinct publishers are represented: Stripe, PayPal and Adyen. Their product documentation supports the broad capability to handle EMV 3DS authentication and issuer-directed challenges. However, the documented API surfaces differ:

- Stripe uses PaymentIntent state and `next_action` handling through its SDKs.
- PayPal exposes 3DS authentication status and separate payer-action links in its checkout flows.
- Adyen uses payment result codes/actions and native or redirect challenge handling.

The shared protocol is EMV 3DS, with distinct roles and messages among the 3DS Requestor/Server, Directory Server, issuer Access Control Server and cardholder client. The record does not say whether its boundary is the merchant-to-PSP payment API, an internal PSP orchestration API, the 3DS Server-to-Directory Server/ACS protocol, or a composition of these. Its `rest-api` and `request-response` classifications do not capture the browser/app challenge continuation, redirect, asynchronous result delivery and final authentication state.

The evidence therefore supports a common 3DS challenge-handling capability, but not the precise interface identity or a common vendor-neutral REST contract. This is not a finding that the three products are non-substitutable as payment platforms. It is a finding that the declared challenge-routing boundary and contract are not sufficiently defined to demonstrate substitutability at this interface level.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Define the provider/consumer roles: merchant/3DS Requestor, PSP, 3DS Server, Directory Server, issuer ACS and cardholder client.
2. Decide whether this is a PSP-specific orchestration API, a provider-neutral internal orchestration service, or the protocol boundary between 3DS components.
3. Pin the normative EMVCo protocol/core specification, applicable bulletins and browser/app/SDK profiles. Do not infer the implemented protocol version from the latest public bulletin.
4. Define the protocol message responsibilities and state transitions, including AReq/ARes, CReq/CRes and RReq/RRes where applicable.
5. Specify challenge initiation, URL/action delivery, browser iframe versus app SDK behavior, redirect/return handling, transaction identifiers and correlation.
6. Define asynchronous callbacks/webhooks, timeouts, retries, decoupled authentication, cancellation/abandonment and terminal authentication outcomes.
7. Separate authentication completion and liability-shift evidence from payment authorization and capture.
8. Specify the REST resources/operations, payload schemas, security, versioning and mapping to each vendor-specific API. Obtain the vendor-specific integration/profile evidence needed to substantiate the intended abstraction.

The owner should decide whether to retain one composed service with a separately specified orchestration interface or split the protocol boundary, PSP API boundary and client challenge interaction into distinct interfaces. Product-category similarity and common use of EMV 3DS do not establish a common REST contract.

## Governance outcome

- Interface and pinned ISS service remain `active/proposed`.
- Reviewer recommendation is `remediate_boundary_definition`.
- Three distinct vendor publishers are represented, but exact boundary substitutability is not established.
- No source catalogue record, lifecycle value, approval value or relationship was changed.
- Owner decision remains outstanding under issue #12.
- This is one additional representative review, not a population-wide assessment.

## Source register

### Vendor sources

- Stripe, *3D Secure authentication*: https://docs.stripe.com/payments/3d-secure (publication/update date not disclosed; retrieved 2026-12-24).
- Stripe, *Designing payment flows for SCA*: https://stripe.com/gb/guides/sca-payment-flows (publication/update date not disclosed; retrieved 2026-12-24).
- PayPal, *3D Secure response parameters*: https://developer.paypal.com/platforms/checkout/advanced/customize/3d-secure/response-parameters (last updated 2026-10-14).
- PayPal, *Expanded Checkout Orders API use cases*: https://developer.paypal.com/api/rest/integration/orders-api/api-use-cases/advanced/ (last updated 2026-11-30).
- Adyen, *3D Secure 2 authentication*: https://docs.adyen.com/online-payments/3d-secure (publication/update date not disclosed; retrieved 2026-12-24).
- Adyen, *Standalone authentication*: https://docs.adyen.com/online-payments/3d-secure/standalone-authentication (publication/update date not disclosed; retrieved 2026-12-24).

### Standards source

- EMVCo, *EMV 3-D Secure*: https://www.emvco.com/emv-technologies/3-D-secure/ (public specification index includes a v6.0 bulletin configuration published 2026-12-18; retrieved 2026-12-24).
- EMVCo, *Technical Features: Challenge Flow*: https://www.emvco.com/dynamic/emv-3-d-secure-whitepaper-v2/challenge-flow/technical-features/ (retrieved 2026-12-24).

Where the publisher does not disclose a publication/update date, retrieval date is not represented as publication date.