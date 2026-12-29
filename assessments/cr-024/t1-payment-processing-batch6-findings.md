# Tranche 1 batch 6 findings: payment-processing-platform reporting, analytics and subscription lifecycle (4 records)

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
| Reporting & Reconciliation Extract | file-transfer / batch | rel:if-0504-exposes | 3 (1 exact-boundary; 2 partial) | `remediate_boundary_definition` |
| Subscription Analytics | rest-api / request-response | rel:if-0505-exposes | 3 (1 exact-boundary; 2 partial) | `remediate_boundary_definition` |
| Subscription Billing Cycle | file-transfer / batch | rel:if-0506-exposes | 3 (capability-only) | `remediate_boundary_definition` |
| Subscription Lifecycle | rest-api / request-response | rel:if-0507-exposes | 3 | `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-payment-processing-batch6.csv` (12 rows) and `interface-boundary-assessment-t1-payment-processing-batch6.csv` (4 rows).

## Cross-cutting findings

1. **Exact vendor-level evidence does not establish vendor-neutral substitutability.** PayPal daily Balance Reconciliation CSV on SFTP closely matches the declared internal-analyst batch file-transfer boundary. Stripe Metrics API synchronous MRR/ARR JSON queries closely match the declared internal-analyst REST request-response boundary. Other vendor evidence is narrower or API-mediated, and no common schema emerges.
2. **BIL-001 is now confirmed across three reviewed records.** Dunning & Retry (batch 5), Subscription Analytics and Subscription Billing Cycle all declare ST/PP/ZUO-BIL-001. Identifier uniqueness requires class-wide remediation.
3. **Subscription Billing Cycle contradicts its declared kind and consumer.** Stripe billing-cycle anchors, PayPal plan billing cycles and Zuora bill runs corroborate recurring-billing capability, but through authenticated API configuration and vendor-managed schedules rather than external-customer file transfer. Zuora batch bill runs still do not match the declared consumer or protocol.
4. **Subscription Lifecycle has strong API corroboration but a direction mismatch.** Stripe, PayPal and Zuora document real create/update/cancel and suspension/resumption operations. These are authenticated merchant/backend APIs with different state models, not one external-customer REST contract.
5. **Bulk extracts and synchronous analytics must remain distinct.** Stripe separates Reports API from Metrics API; PayPal separates reconciliation reports from Usage Based Billing analytics; Zuora separates AQuA/exports from ramp metrics. The owner should preserve that distinction when remediating the two catalogue boundaries.
6. All four records remain `active/proposed` and non-admitted. With this batch, payment-processing-platform is fully reviewed at 29/29; recommendations only.

## Explicit limitations

- `exact_boundary` rows record close vendor-specific documentary matches only. They are not approvals, live-service tests or evidence of a common cross-vendor contract.
- No live vendor tenant, API call, SFTP delivery or report generation was tested. Stripe Metrics API permissions/availability and Zuora Ramps feature/edition eligibility require owner verification.
- Sources without a disclosed publication or update date are recorded as `date_not_disclosed`; retrieval currency is anchored to 2026-12-29.

## Disposition

No source catalogue record was modified. Recommended owner actions are recorded for the issue #12 decision register. The remaining 11 financial-messaging-network records stay `not_reviewed` in `tranche-register.csv`; they are the next T1 batch before T2.
