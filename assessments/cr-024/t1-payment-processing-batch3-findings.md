# Tranche 1 batch 3 findings: payment-processing-platform (6 records)

## Status and authority

Reviewer assessment work product only. No catalogue record, relationship, lifecycle status or approval status was changed. Recommendations are not approvals; the owner-governed admission decision remains issue #12, and this batch contributes evidence to the issue #16 review workstream.

- Interface population baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS source pin: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC source pin: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Review date: 2026-12-29
- Method: `evidence-review-methodology.md`; review status `reviewed_tranche_1`.

## Records reviewed

| Interface | Kind / pattern | Exposure | Distinct publishers | Recommendation |
|---|---|---|---:|---|
| Bank Debit | rest-api / request-response | rel:if-0490-exposes | 3 (2 evidenced) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Card Tokenization Charge | rest-api / request-response | rel:if-0491-exposes | 3 | `remediate_boundary_definition` |
| Payment Reconciliation | file-transfer / batch | rel:if-0494-exposes | 3 | `remediate_boundary_definition` |
| Payment Reporting | file-transfer / batch | rel:if-0495-exposes | 3 | `remediate_boundary_definition` |
| Checkout Order | rest-api / request-response | rel:if-0480-exposes | 3 | `remediate_boundary_definition` |
| Payment Capture | rest-api / request-response | rel:if-0484-exposes | 3 | `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-payment-processing-batch3.csv` (18 rows) and `interface-boundary-assessment-t1-payment-processing-batch3.csv` (6 rows).

## Cross-cutting findings

1. **Second unsupported vendor claim in this class.** Following transaction tax in batch 2, no first-party PayPal merchant bank-debit acceptance API was located for Bank Debit. Two of the six batch-2/3 capability records now lack full three-vendor corroboration on reviewed evidence, indicating the catalogue's "at least 3 distinct vendor systems cited" structural check overstates evidenced corroboration for this class.
2. **Identifier collision now spans three reviewed records.** ST/PP/ADY-PMT-009 is declared on payment-reconciliation, payment-reporting (this batch) and transaction-tax (batch 2), three different boundaries. This is a concrete traceability defect, not a theoretical one.
3. **Closest match to a declared file-transfer/batch kind so far.** PayPal's SFTP Transaction Detail report (published file specification) substantiates a genuine batch file-reporting mechanism for Payment Reporting; Stripe and Adyen use different report catalogs and delivery models, so no common contract follows.
4. **Bank debit is scheme- and region-specific.** Stripe (SEPA Core, ACH) and Adyen (SEPA Core) evidence mandate-based direct debit with delayed-notification settlement; the declared generic REST boundary is too broad and PayPal is unevidenced.
5. **Tokenization models are materially different.** Stripe PaymentMethod/Customer, PayPal setup-token/payment-token vault v3 and Adyen shopperReference tokens corroborate capability but not a common vault-and-charge boundary.
6. All six records remain `active/proposed` and non-admitted; recommendations only.

## Disposition

No source catalogue record was modified. Recommended owner actions are recorded for the issue #12 decision register. The remaining 16 unreviewed payment-processing-platform records and 11 financial-messaging-network records stay `not_reviewed` in `tranche-register.csv`.
