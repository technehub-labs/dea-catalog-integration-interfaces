# CR-024 Settlement Reconciliation evidence review pilot

## Scope and pinned binding

- Interface: `dea:integration-interface-card-payment-network-authorization-clearing-settlement-settlement-reconciliation`
- Pinned ISS service: `dea:information-system-service-card-payment-network-authorization-clearing-settlement-settlement-reconciliation`
- Exposure relationship: `rel:if-0009-exposes`, active in the pinned Integration Interface relationship registry.
- ISS `exposed_via` declares the same interface.
- Integration Interface baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface declares `file-transfer`, `internal-analyst` and `batch`. The pinned ISS service is active/proposed with a published contract. Its offering is "Reconcile settlement obligations to acquirers" and names internal analysts across the Financial Services organization as consumers. The provider is the Card Payment Network Authorization, Clearing & Settlement subsystem.

The binding and exposure relationship are internally consistent. This confirms identity, not boundary completeness or owner approval.

## Evidence findings

### Visa

Visa's VisaNet Connect - Acceptance documentation states that acquiring banks receive daily settlement reports and transaction details from Visa, directly or through a sponsor bank. The same product family exposes a Get Settlement API. Its response includes settlement date, settlement currency, settlement amount, debit/credit sign, settlement service ID, cut-off time, and an indicator distinguishing interim from final positions.

Visa's product terms explicitly caution that interim settlement positions are approximate and reflect periodic aggregation points. Final positions are reported in the Visa Settlement System. Access to restricted APIs requires pre-approval by the acquirer and Visa.

This supports Visa-specific settlement reporting and settlement-position inquiry. It also shows that the same broad business purpose may be served through different interaction modes. It does not establish that all settlement reconciliation outputs are one batch file-transfer interface.

Sources:
- [VisaNet Connect - Acceptance: Getting Started](https://developer.visa.com/docs/visanet-connect-acceptance)
- [VisaNet Connect - Acceptance API reference](https://developer.visa.com/api-reference/visanet-connect-acceptance)
- [VisaNet Connect - Acceptance Product Terms](https://developer.visa.com/docs/visanet-connect-acceptance/product-terms)

### Mastercard

Mastercard's Switching Services description distinguishes three processing systems: the Authorization Platform, Global Clearing Management System (GCMS), and Settlement Account Management (SAM). It describes GCMS as the clearing facility and SAM as the settlement system. SAM calculates each acquirer's and issuer's net position and performs settlement functions by sending advisements and transferring funds.

Mastercard's Pay by Account End of Settlement (EOS) file specification explains that SAM generates an advisement containing the net value of cleared transactions for a settlement day. It identifies the SAM Advisement as the official source customers must consult for the amount due to Mastercard. The product's Zapp Platform then combines the advisement with processed transaction detail to provide settlement and reconciliation information in an EOS file.

The EOS file is a specific Pay by Account / AHI implementation. It is not evidence of one universal Mastercard GCMS/SAM file contract for all acquirers and issuers. The public switching page is a high-level product description, not a participant-level report schema or transport specification.

Sources:
- [Mastercard Switching Services: Transaction Processing](https://www.mastercard.com/eea/switching-services/our-technology/transaction.html)
- [Mastercard Pay by Account - End of Settlement File specification](https://static.developer.mastercard.com/content/pay-by-account-for-ahi/uploads/Use-Cases/pba_eos_24_09_24%205.pdf)

## Cross-vendor assessment

Both networks substantiate settlement-position calculation and reconciliation, but their documented artefacts and system boundaries differ:

- Visa describes daily settlement reports to acquiring banks and a settlement-position query API. The API distinguishes interim estimates from final positions.
- Mastercard separates clearing (GCMS) from settlement (SAM), with SAM advisements and fund transfers. A product-specific EOS file combines an advisement with processed transaction detail.

The evidence does not establish one common vendor-neutral batch file schema, transfer protocol, report model, or internal analyst interface. The three external-reference rows represent two independent publishers only: the composite Card Networks reference repeats Visa and Mastercard and contributes no third publisher.

## Boundary findings

The ISS offering and declared consumer class create an important ambiguity. It is not clear whether this interface is:

1. an inbound file exchange for network settlement advisements and reports;
2. a batch-produced internal reconciliation dataset or report for analysts;
3. an API/query interface for current and final settlement positions; or
4. a composed analyst workflow that combines network outputs with internal clearing, transaction and ledger records.

These are materially different boundaries. The service says that internal analysts reconcile settlement obligations "to acquirers", but it does not state whether the acquirers are direct interface consumers or whether internal analysts reconcile on their behalf. The declared `file-transfer` and `batch` values should not be treated as validated merely because one vendor publishes a reconciliation file.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before owner admission:

1. Identify the actual boundary: network advisement/report ingestion, internal batch reconciliation output, API position inquiry, or composed analyst workflow.
2. Define the producer, consumer, data custodian and whether acquirers are direct consumers or subjects of internal analyst reconciliation.
3. Specify settlement obligation identity, member/acquirer identifiers, settlement service and currency, business date, cut-off and time zone, net debit/credit sign, transaction/file/reconciliation keys, and clearing-to-settlement linkage.
4. Define treatment of fees, adjustments, chargebacks, interim versus final positions, corrections, unmatched/late items, tolerances, variances and exceptions.
5. Define the file/report schema and transport if batch file transfer is intended; define resources, operations, access and consistency semantics if API inquiry is intended.
6. Define delivery schedules, security, retention, replay, versioning, audit, source provenance and ledger-posting responsibilities.
7. Confirm authoritative Visa report/API profiles and Mastercard SAM/GCMS participant specifications for the intended participant role.
8. Reconcile the composite Card Networks reference; it is not a third independent vendor.

The owner should decide whether the interface remains a single boundary or is split into separately modelled network-ingestion, internal-reconciliation and analyst-query interfaces. Any reclassification or split belongs in a separately governed catalogue change.

## Governance outcome

- Interface and service remain active/proposed.
- Reviewer recommendation: `remediate_boundary_definition`.
- Two independent network publishers are represented; the composite reference is duplicative.
- The review uses the immutable Integration Interface, ISS and ISC pins above.
- No source record, lifecycle state, approval state or relationship was modified.
- Owner decision remains outstanding under Issue #12.

