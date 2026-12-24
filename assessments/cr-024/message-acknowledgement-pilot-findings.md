# CR-024 financial message acknowledgement evidence review pilot

## Scope and pinned binding

This tranche reviews one service-bound interface: dea:integration-interface-financial-messaging-network-messaging-connectivity-message-acknowledgement.

Immutable baseline:
- Integration Interface: 814d17c1825abc6c7adbc7f729aef85db91013a3
- Information System Services: 99ee85017e3b1ae9e77d2f471781791ff942b8c2
- Application Components: 1530a667a9eace490fa3344d9afa32fabfb93e64

The interface resolves to ISS service dea:information-system-service-financial-messaging-network-messaging-connectivity-message-acknowledgement through active exposure relationship rel:if-0352-exposes. The pinned ISS service declares the matching exposed_via interface ID. Its state is active/proposed and its published offering is "Generate message acknowledgement (ACK/NACK)." That offering is not a technical contract.

## Evidence findings

### SWIFT Financial Messaging Network

The SWIFT FIN System Messages handbook defines a specific ACK/NAK sent from FIN to the submitting user. It identifies the acknowledged message in the basic header and includes tag 177 (date/time safely stored), tag 451 (accept/reject), optional tag 405 (rejection reason), and optional tag 108 (message user reference).

This is authoritative evidence for a FIN network/service-level acknowledgement profile. It confirms receipt, safe storage and acceptance/rejection by FIN. It does not confirm payment settlement or beneficiary receipt. The source is specifically FIN; it does not establish that FINplus/InterAct or every SWIFT messaging service uses the same wire contract. The source is dated 23 July 2021.

### ACI Worldwide Universal Payments

ACI's first-party Financial Messaging overview describes a platform that routes, converts and governs multiple payment-message standards, including SWIFT MT and ISO 20022. This supports financial-messaging capability only. The public first-party page reviewed does not specify an ACK/NACK interface, schema, correlation identifier, acceptance stage, response timing, rejection taxonomy, retry/deduplication behavior or delivery guarantee. No public technical contract for the declared ACI product reference was located in this review.

The ACI reference therefore requires further authoritative technical evidence. Product-domain similarity is not evidence of the declared acknowledgement boundary.

### Finastra Global PAYplus

The Global PAYplus Fndt Feeder Interface guide describes a request/response handoff. GPP generates a response when the message is first stored in its database. The response acts as an acknowledgement or status report, includes the feeder transaction reference for matching and carries message status in an Fndt structure with a pain.002 payload.

This is an application-level feeder acknowledgement after GPP persistence, not the same boundary as SWIFT network acceptance. The guide identifies product version 4.6.8 and catalogue ID GPP4.6-00-T16-01-201801. It is dated 2018 and explicitly notes it had not been certified for GPP V4.6. Current product behavior requires confirmation. The available copy is hosted by a third-party manual mirror, although the document identifies Finastra as publisher.

## Cross-vendor assessment

The three references do not establish one substitutable ACK/NACK contract:

| Publisher | Evidenced acknowledgement | Stage |
|---|---|---|
| SWIFT FIN | FIN service-message ACK/NAK with message identity, acceptance/rejection and optional reason | Network receipt, safe storage and FIN validation |
| ACI | Financial-messaging capability; no public ACK/NACK technical contract located | Not established |
| Finastra Global PAYplus | Fndt feeder response with feeder reference and pain.002 status after first database persistence | Application ingestion/persistence and payment-status reporting |

The central ambiguity is the meaning of "acknowledgement". Network receipt, network validation/storage, application receipt/persistence and business/payment status are distinct processing stages. A positive network ACK must not be interpreted as settlement or beneficiary receipt. A pain.002 payment status is not interchangeable with a FIN transport/service ACK.

The current message-topic/event-push classification does not define those semantics, correlation, sequencing or delivery behavior.

## Recommendation

Reviewer recommendation: **remediate_boundary_definition**. ACI technical evidence also requires remediation.

Before an owner admission decision, define:
1. Acknowledgement stage and state model: network receipt, network validation/storage, application receipt/persistence, business/payment status; intermediate, terminal and failure states.
2. Correlation and idempotency: message, transaction and network references; duplicate/replay behavior; handling where a negative response lacks the original user reference.
3. Outcome semantics: positive/negative outcomes, reason-code taxonomy, timestamps and clock semantics, and distinction between ACK/NAK, payment status and settlement.
4. Interaction contract: synchronous/asynchronous response, response timing, topic/event or API transport, ordering, delivery guarantees, retry, replay and terminal-state behavior.
5. Canonical schema/versioning and explicit mappings to the applicable SWIFT FIN and FINplus profiles and ISO 20022 pain.002 or other status messages.
6. Authoritative ACI technical evidence for the exact product and acknowledgement behavior, current-version Finastra confirmation, and identification of the specific SWIFT service/profile.

The owner should decide whether this is one normalized acknowledgement event contract, several stage-specific acknowledgement interfaces, or a composed service with separately modelled network and application boundaries. Do not manufacture equivalence by normalizing labels alone.

## Governance outcome

- Interface and pinned ISS service remain active/proposed.
- Reviewer recommendation is remediate_boundary_definition; ACI evidence requires further substantiation.
- No catalogue record, lifecycle value, approval value or relationship was changed.
- Owner decision remains outstanding under issue #12.
- This is one additional representative review, not a population-wide assessment.

## Source register

- SWIFT, *FIN System Messages*, ACK/NAK of a FIN message sent by a logical terminal, 23 July 2021: https://www2.swift.com/knowledgecentre/rest/v1/publications/ufsm_20210723/2.0/ufsm_20210723.pdf#page=19
- ACI Worldwide, *ACI Financial Messaging*, first-party product overview; date not disclosed, retrieved 24 December 2026: https://www.aciworldwide.com/solutions/financial-messaging
- Finastra, *Global PAYplus Fndt Message Usage for Feeder Interface - Single Transaction Handoff*, product version 4.6.8, catalogue ID GPP4.6-00-T16-01-201801: https://manuals.plus/m/31db67521e347c9b8c6e382923b0c6b1322b5bbc9ac1e68c620c83de8de1dd7e
- Finastra, *Global PAYplus*, current product overview, retrieved 24 December 2026: https://www.finastra.com/payments/solutions/global-payplus

Sources reviewed 24 December 2026. Retrieval date is not represented as publication date where a source does not disclose one.
