# CR-024 Clearing File Exchange evidence review pilot

## Scope and pinned binding

This tranche reviews one service-bound interface:

- Interface: `dea:integration-interface-card-payment-network-authorization-clearing-settlement-clearing-file-exchange`
- Pinned ISS service: `dea:information-system-service-card-payment-network-authorization-clearing-settlement-clearing-file-exchange`
- Exposure relationship: `rel:if-0005-exposes`, active in the pinned Integration Interface relationship registry; the pinned ISS service declares the interface in `exposed_via`.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Application Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is active/proposed, classified `file-transfer`, `external-partner` and `batch`. The pinned ISS service is active/proposed, has a published offering, and declares the interface in `exposed_via`. Its offering is: "Exchange clearing and settlement files with issuers." This is a service-level statement, not a technical file-transfer contract.

## Evidence findings

### Visa

Visa Acceptance Solutions documents the TC 33.A capture-file format used to submit draft data and credit-voucher transactions for Visa clearing and settlement, as well as non-Visa authorization clearing records sent to gateway processors. The documented file contains header and trailer records and transaction component record groups. Visa describes controls to prevent duplicate processing using file name, file ID and sequence numbers, and completeness checks comparing record count and total amount against header values.

This is meaningful first-party evidence for a Visa-specific clearing capture-file format and validation process. It does not, by itself, specify the entire interface declared in this catalogue record. In particular, the page does not define all inbound and outbound file classes, participant-specific direction, transfer connectivity, network acknowledgement/reject lifecycle, settlement reporting, or a common format shared with another network.

Visa's Visa File Exchange Service is a separate secure file-transfer offering for non-clearing and settlement files under a stated file-size limit. It uses encrypted FTP sessions over SSL or SSH, strong authentication, client digital credentials and IP allowlisting. That transport description must not be silently generalized to the clearing capture-file flow. The transport profile and delivery mechanism for the actual clearing files require separate confirmation.

### Mastercard

Mastercard's public Chargeback Guide identifies the Global Clearing Management System (GCMS) as the dual-message system for clearing and settlement and Integrated Product Messages (IPM) as its clearing-message format. It directs participants to the GCMS Reference Manual and IPM Clearing Formats for detailed processing and data requirements.

The reviewed GCMS Reference Manual describes logical files containing a file header, clearing messages and a file trailer, and physical bulk files containing one or more logical files. It specifies file identifiers, message numbering, sequencing and clearing message types. It also describes customer transfer mechanisms including Mastercard Interface Processor. The manual is dated 26 October 2021 and was retrieved from a third-party document host, not directly from Mastercard. It is useful technical evidence but does not establish that this is the current participant specification. Current GCMS/IPM layouts, transport methods and operational profiles must be confirmed through Mastercard Connect or the participant documentation channel.

### Cross-vendor and boundary assessment

The three external-reference rows do not establish three independent vendors. "Card Networks (VisaNet / Mastercard)" is a composite reference to the same two network publishers named separately in the Visa and Mastercard rows. It contributes zero additional independent publishers. The declared references therefore represent two distinct publishers, not three.

Visa TC 33.A and Mastercard IPM are distinct network-specific formats. Both substantiate batch clearing-file exchange, but they do not establish one common vendor-neutral file schema or transfer protocol. Similarity at the level of batch file transfer does not establish substitutable operations, file structures or processing semantics.

The service contract describes a plural, multi-directional lifecycle. At minimum, the network clearing exchange can include:

- participant outclearing submissions to the network;
- network inclearing files delivered to issuers;
- file-level acknowledgements and rejection/exception data;
- settlement and reconciliation reports.

These flows have different producers, consumers, file classes and control requirements. The interface record does not identify which participant roles send and receive each class, nor whether this is one precisely bounded flow or an umbrella over several separate interfaces.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`. The declared boundary is plausible at the domain and interaction-pattern level, but it is not sufficiently specified to support admission as one common substitutable file-transfer contract.

Before an owner admission decision:

1. Identify participant roles and direction for each flow. Distinguish acquirer outclearing, network inclearing to issuers, acknowledgements, reject/exception files, settlement reports and reconciliation data.
2. Identify exact file families and format versions, including the applicable Visa TC 33.A/BASE II profiles and Mastercard IPM/GCMS profiles.
3. Specify schema layouts, encoding, header/trailer structures, control totals, file and message identifiers, sequencing, duplicate detection, partial acceptance and reject codes.
4. Specify transfer connectivity and protocol, authentication, encryption, endpoint onboarding, file naming, compression, retention, replay/resubmission, delivery windows and cut-off times.
5. Define acknowledgements, operational monitoring, settlement-cycle semantics and reconciliation responsibilities.
6. Confirm current Mastercard GCMS/IPM specifications and participant transport arrangements through the authoritative participant documentation channel.
7. Decide whether the catalogue item is an umbrella service with multiple separately modelled interfaces or one precisely bounded file flow.
8. Reconcile the composite external reference because it repeats Visa and Mastercard and does not evidence a third independent publisher.

The owner should determine the intended boundary and whether any resulting split or reclassification requires a separate catalogue change. This review does not change the source record's declared `file-transfer` or `batch` values.

## Governance outcome

- Interface and pinned ISS service remain active/proposed.
- Reviewer recommendation is `remediate_boundary_definition`.
- The declared references represent two distinct publishers; the composite Card Networks row is duplicative.
- The vendor evidence rows retain the immutable Integration Interface, ISS and ISC pins.
- No source catalogue record, lifecycle value, approval value or relationship was changed.
- Owner decision remains outstanding under issue #12.
- This is one additional representative review, not a population-wide assessment.

## Source register

- Visa Acceptance Solutions, Reference Payments Acquirer / Enhanced Capture File Specifications: https://docs.visaacceptance.com/experience/acquirer/configure-services/payments/reference-payments-acq/ (publication/update date not disclosed; retrieved 2026-12-28).
- Visa, Visa Direct OCT Global Implementation Guide, Visa File Exchange Service section: https://test.docs.oppwa.com/sites/default/files/uploads/visa-direct-oct-global-implementation-guide.pdf (dated 2025-06-02; Visa Confidential; retrieved 2026-12-28). This is contextual evidence for a separate file-transfer service, not proof of the clearing-file transport profile.
- Mastercard, Chargeback Guide: https://caribbean.mastercard.com/content/dam/mccom/global/documents/chargeback-guide.pdf (dated 2022-04-26; retrieved 2026-12-28).
- Mastercard, Global Clearing Management System Reference Manual: https://pismoassets.pismo.io/pismo-docs/mc_gcms_rm.pdf (dated 2021-10-26; hosted by Pismo; retrieved 2026-12-28). Treat as secondary-hosted Mastercard-attributed technical material pending current participant-channel confirmation.

Where the publisher does not disclose a publication/update date, retrieval date is not represented as publication date.
