# Tranche 1 batch 5 findings: payment-processing-platform platform token and subscription billing (6 records)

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
| Platform OAuth Token | rest-api / request-response | rel:if-0486-exposes | 3 (2 corroborated; 1 contradicted) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Subscription Billing Agreement | rest-api / request-response | rel:if-0487-exposes | 3 | `remediate_boundary_definition` |
| Connected Account Payout | file-transfer / batch | rel:if-0500-exposes | 3 (2 capability-evidenced; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Dunning & Retry | file-transfer / batch | rel:if-0501-exposes | 3 | `remediate_boundary_definition` |
| Payment Method Vault | rest-api / request-response | rel:if-0502-exposes | 3 | `remediate_boundary_definition` |
| Payout Reconciliation | file-transfer / batch | rel:if-0503-exposes | 3 | `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-payment-processing-batch5.csv` (18 rows) and `interface-boundary-assessment-t1-payment-processing-batch5.csv` (6 rows).

## Cross-cutting findings

1. **The Adyen platform OAuth claim is contradicted.** Adyen general API documentation specifies API key or basic authentication. Its located OAuth 2.0 flow is for open-banking account-holder consent, not a generic Payments Platform token boundary. PayPal client credentials and Stripe Connect OAuth also use different grant and consent models.
2. **The Zuora connected-account payout claim is unsupported on reviewed evidence.** Zuora Billing/Payments material describes customer payment collection and gateway orchestration; no first-party connected-account payout API was located. Stripe directly corroborates connected-account payouts, while PayPal evidence covers general batch payouts only.
3. **BIL-001 is a three-record identifier collision.** Dunning & Retry, Subscription Analytics and Subscription Billing Cycle all declare ST/PP/ZUO-BIL-001. The latter two records remain unreviewed; identifier uniqueness needs class-wide remediation.
4. **File-transfer/batch declarations again diverge from the evidence.** Connected Account Payout and Dunning & Retry are API or in-platform capabilities. Payout Reconciliation has closer file evidence through Stripe itemized CSV and Paypal partner SFTP reports, but scope, access and delivery semantics differ; Zuora evidence is gateway payment/refund reconciliation.
5. **Subscription Billing Agreement and Payment Method Vault overlap.** Customer approval, mandates, setup tokens and recurring tokens corroborate related capabilities at all three vendors, but no common agreement or vault contract emerges. The owner may wish to consolidate or clearly separate these boundaries.
6. All six records remain `active/proposed` and non-admitted; recommendations only.

## Explicit limitations

- No first-party Zuora Billing connected-account payout evidence was located; the row is marked `unsupported`, not inferred from related payment-collection material.
- No generic Adyen Payments Platform OAuth token flow was located; the open-banking OAuth flow was not treated as a substitute.
- Sources without a disclosed publication or update date are recorded as `date_not_disclosed`; retrieval currency is anchored to 2026-12-29.
- No reviewed source set establishes one substitutable vendor-neutral contract for any of the six records.

## Disposition

No source catalogue record was modified. Recommended owner actions are recorded for the issue #12 decision register. The remaining 4 unreviewed payment-processing-platform records and 11 financial-messaging-network records stay `not_reviewed` in `tranche-register.csv`.
