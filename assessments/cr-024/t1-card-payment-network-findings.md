# Tranche 1 batch findings: card-payment-network (4 records)

## Status and authority

Reviewer assessment work product only. No catalogue record, relationship, lifecycle status or approval status was changed. Recommendations are not approvals; the owner-governed admission decision remains issue #12, and this batch contributes evidence to the issue #16 review workstream.

- Interface population baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS source pin: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC source pin: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Review date: 2026-12-29
- Method: `evidence-review-methodology.md`; review status vocabulary extended with `reviewed_tranche_1` for this batch.

## Records reviewed

| Interface | Kind / pattern | Exposure | Recommendation |
|---|---|---|---|
| Dispute Case Management | rest-api / request-response | rel:if-0006-exposes | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Interchange & Scheme Fee Calculation | file-transfer / batch | rel:if-0007-exposes | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Network Settlement Obligation | file-transfer / batch | rel:if-0008-exposes | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Settlement Reconciliation | file-transfer / batch | rel:if-0009-exposes | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-card-payment-network.csv` (12 rows) and `interface-boundary-assessment-t1-card-payment-network.csv` (4 rows).

## Cross-cutting findings

1. **Composite reference defect in all four records.** Each record declares `Card Networks (VisaNet / Mastercard)` alongside separate Visa and Mastercard references. The composite names the same two publishers and contributes no third independent vendor. Each record therefore has **2 distinct vendor publishers, not the 3** asserted by the catalogue's Gate 7 structural check. This repeats the defect found in the BIN/account-range, transaction-authorization, chargeback and clearing-file-exchange pilots and indicates a class-wide pattern in card-payment-network records.
2. **Visa first-party public evidence gaps in settlement domains.** VisaNet Settlement Service documentation is confidential to members; only a dated (2018-06-30) secondary copy was publicly located, recorded as `unavailable` for first-party claim coverage. The Visa Developer VROL capability page blocked automated retrieval and is flagged accordingly. These gaps are explicit, not inferred away.
3. **Capability corroborated, common contract not established.** As in every prior card-network pilot, first-party sources substantiate network-specific capabilities (VROL dispute lifecycle, Mastercom claims/chargeback API, published interchange tables, GCMS/SAM settlement processing, IPM/Send reconciliation artefacts) but do not establish one substitutable vendor-neutral boundary per record. All four records retain `active/proposed` and remain non-admitted pending owner decision.

## Per-record notes

- **Dispute Case Management.** VROL and Mastercom are distinct dispute platforms/APIs with different case models. No common case resource model, state transitions or evidence schema is publicly established. Remediate boundary definition and vendor evidence.
- **Interchange & Scheme Fee Calculation.** Both networks publish region-specific rate tables as documents; no batch file-feed or calculation contract exists publicly. The declared file-transfer/batch boundary appears to misrepresent network-internal fee assessment. Remediate boundary definition (owner may need to reconsider interface kind/pattern) and vendor evidence.
- **Network Settlement Obligation.** Settlement is network-operated for members (VSS; GCMS/SAM). The declared external-partner batch file boundary is unsubstantiated; Visa evidence unavailable at first party. Remediate vendor evidence and boundary definition.
- **Settlement Reconciliation.** Reconciliation artefacts are network- and product-specific (VSS reports; GCMS IPM acknowledgements; Mastercard Send CSV reports). No common internal-analyst file contract. Remediate vendor evidence and boundary definition.

## Disposition

No source catalogue record was modified. All four records remain `lifecycle_status: active`, `governance.approval_status: proposed` and non-admitted for new normative references. Recommended owner actions are recorded for the issue #12 decision register; unreviewed Tranche 1 records (payment-processing-platform, financial-messaging-network) remain `not_reviewed` in `tranche-register.csv`.
