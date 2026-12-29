# Tranche 1 batch 2 findings: payment-processing-platform (6 records)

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
| Payment Intent | rest-api / request-response | rel:if-0493-exposes | 3 | `remediate_boundary_definition` |
| Refund | rest-api / request-response | rel:if-0498-exposes | 3 | `remediate_boundary_definition` |
| Payment Webhook | message-topic / event-push | rel:if-0497-exposes | 3 | `remediate_boundary_definition` |
| Payment Retry | file-transfer / batch | rel:if-0496-exposes | 3 | `remediate_boundary_definition` |
| Transaction Tax | rest-api / request-response | rel:if-0499-exposes | 3 (2 evidenced) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Payment Fraud Scoring | rest-api / request-response | rel:if-0492-exposes | 3 | `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-payment-processing-batch2.csv` (18 rows) and `interface-boundary-assessment-t1-payment-processing-batch2.csv` (6 rows).

## Cross-cutting findings

1. **Vendor independence is genuine in this group.** Unlike the card-payment-network class, all six records declare three distinct vendors (Stripe, PayPal, Adyen) with no composite reference, so the independent-publisher count of 3 is structurally valid. This does not imply boundary substitutability.
2. **Reference-identifier collisions across the class.** The same identifiers are reused on different interface records: ST/PP/ADY-PMT-009 on payment-reconciliation, payment-reporting and transaction-tax; PP/ST/ADY-CHK-004 on three checkout-wallet records; ST/PP-BIL-001 on three subscription-billing-payouts records. Reused identifiers weaken per-record evidence traceability and should be made unique per interface record.
3. **Strongest corroboration with a kind mismatch (Payment Webhook).** All three vendors document event-push HTTPS callbacks with signature verification, the clearest pattern-level corroboration seen so far, but the declared `message-topic` interface kind does not match the documented mechanism, and event schemas and signature models differ.
4. **Declared kind/pattern contradicted (Payment Retry).** The record declares file-transfer/batch, while all three vendors evidence automated in-platform retry features (Stripe Smart Retries, PayPal subscription retry thresholds, Adyen Auto Rescue). The boundary definition, not just the evidence, needs remediation.
5. **Evidence gap (Transaction Tax).** Stripe and Adyen document tax-calculation APIs; no first-party PayPal tax-calculation API was located, so the declared three-vendor corroboration is not supported on reviewed evidence for this record.
6. **Consistent with prior batches:** first-party sources corroborate vendor-specific capabilities but not one substitutable vendor-neutral contract. All six records remain `active/proposed` and non-admitted.

## Disposition

No source catalogue record was modified. Recommended owner actions are recorded for the issue #12 decision register. The remaining 22 unreviewed payment-processing-platform records and 11 financial-messaging-network records stay `not_reviewed` in `tranche-register.csv`.
