# Tranche 1 batch 8 findings: financial-messaging-network governance, screening, validation and exceptions (5 records)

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
| Network Governance Reporting Interface | file-transfer / batch | rel:if-0356-exposes | 3 (capability-only) | `remediate_boundary_definition` |
| Sanctions Screening Interface | rest-api / request-response | rel:if-0357-exposes | 3 (all partial) | `remediate_boundary_definition` |
| Standards-Level Message Validation Interface | rest-api / request-response | rel:if-0358-exposes | 3 (all partial) | `remediate_boundary_definition` |
| Store-and-Forward Message Interface | rest-api / request-response | rel:if-0359-exposes | 3 (2 contradictory; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Transaction Monitoring Exception Interface | rest-api / request-response | rel:if-0360-exposes | 3 (all partial; Finastra dated) | `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-financial-messaging-batch8.csv` (15 rows) and `interface-boundary-assessment-t1-financial-messaging-batch8.csv` (5 rows).

## Cross-cutting findings

1. **`MSG-006` is now confirmed across three reviewed records.** Message Traffic Reporting (batch 7), Network Governance Reporting and Store-and-Forward Message all declare SW-MSG-006, ACI-MSG-006 and FNS-MSG-006. This is a class-wide identifier/traceability defect requiring owner remediation. The living coverage recommendation for Message Traffic Reporting is updated; the historical batch-7 register is not rewritten.
2. **Network Governance Reporting is capability-only evidence.** SWIFT assurance reports, ACI embedded governance/audit controls and Finastra payment/regulatory reporting do not define the declared internal-analyst batch file boundary or a common report schema.
3. **Sanctions Screening has strong capability corroboration but no verified common REST contract.** SWIFT provides real-time managed screening and alerts, ACI describes API integration with sanctions platforms, and Finastra describes pre-integrated/optional Financial Screening. Native versus integrated screening, list versions and alert semantics remain unresolved.
4. **Standards-Level Message Validation is network-side or product-embedded.** SWIFT FINplus/InterAct validation, ACI centralized controls and Finastra preprocessing validation do not establish a distinct internal-machine REST operation or common error schema.
5. **Store-and-Forward Message directly conflicts with its declared REST request-response pattern.** SWIFT explicitly describes FINplus store-and-forward processing and ACI documents dated InterAct Store and Forward certification. Finastra first-party evidence is unsupported. MSG-006 is also shared here.
6. **Transaction Monitoring Exception has partial capability corroboration only.** SWIFT alerts, ACI anomaly/query functions and Finastra exception queues do not establish a common analyst REST resource, case state or decision workflow. Finastra exception-queue evidence is dated.
7. **No `exact_boundary` claim is verified in this batch.** Three additional SWIFT technical pages blocked full automated retrieval and are not treated as contract proof.
8. **Tranche 1 is complete at 49/49.** Card-payment-network is 8/8, payment-processing-platform 29/29 and financial-messaging-network 12/12. All records remain `active/proposed` and non-admitted; T2 core banking is next.

## Explicit limitations

- No live vendor tenant, API call, sanctions screen, message validation, store-and-forward delivery, exception decision or report-file delivery was tested.
- The following additional SWIFT sources were unavailable for full automated contract review and are recorded as unavailable evidence, not verified support:
  - GSS Sanction Screening API: https://docs.developer.swift.com/docs/api-guides/gss-sanction-screening-api
  - Standards MT General Information, November 2025: https://www2.swift.com/knowledgecentre/rest/v1/publications/usgi_20250718/2.0/usgi_20250718.pdf
  - Payment Anomaly Detection API: https://docs.developer.swift.com/docs/api-guides/payment-anomaly-detection-api
- The ACI store-and-forward press release is treated as dated 2015-09-15 based on the same-title secondary search result at https://www.businesswire.com/news/home/20150915005053/en/ACI-Worldwide%E2%80%99s-UP-Transaction-Banking-Achieves-Industry-Recognition; the first-party page content was reviewed, but current behavior is not inferred.
- Finastra Financial Messaging current-page claims are limited to targeted first-party search excerpts where the automated page read did not expose the relevant sections. The 2024 factsheet was retrieved in full.
- ACI Financial Messaging is product-family evidence for the broader Universal Payments reference; exact product/module mapping requires owner/vendor confirmation.
- Sources without a disclosed publication or update date are `date_not_disclosed`; retrieval currency is anchored to 2026-12-29. Dated sources are not represented as current behavior.

## Disposition

No source catalogue record was modified. Recommended owner actions are recorded for the issue #12 decision register. Tranche 1 is complete; the next batch starts T2 with the 46 `core-banking-system` records.
