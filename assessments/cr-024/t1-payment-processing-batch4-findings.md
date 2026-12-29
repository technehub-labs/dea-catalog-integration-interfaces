# Tranche 1 batch 4 findings: payment-processing-platform checkout-wallet (6 records)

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
| Express Checkout | rest-api / request-response | rel:if-0482-exposes | 3 | `remediate_boundary_definition` |
| Wallet | rest-api / request-response | rel:if-0488-exposes | 3 | `remediate_boundary_definition` |
| Buyer Risk Assessment | rest-api / request-response | rel:if-0479-exposes | 3 | `remediate_boundary_definition` |
| Dispute Resolution | rest-api / external-partner | rel:if-0481-exposes | 3 | `remediate_boundary_definition` |
| Mass Payout | file-transfer / batch | rel:if-0483-exposes | 3 | `remediate_boundary_definition` |
| Platform Ledger | rest-api / request-response | rel:if-0485-exposes | 3 | `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-payment-processing-batch4.csv` (18 rows) and `interface-boundary-assessment-t1-payment-processing-batch4.csv` (6 rows).

## Cross-cutting findings

1. **CHK-004 identifier collision confirmed across three records.** Express Checkout, Wallet and Buyer Risk Assessment all declare PP/ST/ADY-CHK-004, mirroring the PMT-009 collision found in batches 2-3. Identifier uniqueness should be remediated class-wide.
2. **Declared kinds repeatedly mismatch the evidence.** Express Checkout and Wallet are evidenced as vendor UI components/SDKs rather than REST boundaries; Mass Payout is evidenced as REST batch APIs rather than file-transfer. Boundary remediation, not only evidence collection, is required.
3. **Dispute Resolution has the strongest API-level corroboration after Payment Webhook.** All three vendors document real dispute-management APIs (PayPal Disputes v1, Stripe Disputes API, Adyen Disputes API), but the declared external-partner direction conflicts with the customer/cardholder-initiated model.
4. **Platform Ledger shows three different ledger models.** PayPal balance reports/search, Stripe Balance Transactions and Adyen Balance Platform balance accounts corroborate capability without a common ledger boundary.
5. **Buyer Risk Assessment overlaps Payment Fraud Scoring (batch 2).** The same vendor risk sources substantiate both records, suggesting duplicated or overlapping boundary declarations that the owner may wish to consolidate.
6. All six records remain `active/proposed` and non-admitted; recommendations only.

## Disposition

No source catalogue record was modified. Recommended owner actions are recorded for the issue #12 decision register. The remaining 10 unreviewed payment-processing-platform records and 11 financial-messaging-network records stay `not_reviewed` in `tranche-register.csv`.
