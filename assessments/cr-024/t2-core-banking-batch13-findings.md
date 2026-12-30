# Tranche 2 batch 13 findings: core-banking loan lifecycle and interbank credit transfer (6 records)

## Status and authority

Reviewer assessment work product only. No catalogue record, relationship, lifecycle status or approval status was changed. Recommendations are not approvals; issue #12 remains the controlling owner-governed admission decision and issue #16 tracks the review workstream.

- Interface population baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS source pin: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC source pin: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Review date: 2026-12-30
- Method: `evidence-review-methodology.md`; review status `reviewed_tranche_2`.

## Records reviewed

| Interface | Kind / pattern | Exposure | Distinct publishers | Recommendation |
|---|---|---|---:|---|
| Loan Disbursement | rest-api / request-response | rel:if-0096-exposes | 3 (1 partial; 2 capability-only; LEN-001 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Loan Origination Decision | rest-api / request-response | rel:if-0097-exposes | 3 (2 partial; 1 capability-only; LEN-001 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Loan Repayment Schedule | rest-api / request-response | rel:if-0098-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Loan Accrual & Recalculation | file-transfer / batch | rel:if-0095-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| External Credit Scoring Integration | rest-api / request-response | rel:if-0094-exposes | 3 (1 partial; 1 capability-only; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Interbank Credit Transfer | rest-api / request-response | rel:if-0099-exposes | 3 (1 partial; 1 capability-only; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch13.csv` (18 rows: 9 partial, 7 capability-only, 2 unsupported) and `interface-boundary-assessment-t2-core-banking-batch13.csv` (6 rows).

## Cross-cutting findings

1. **LEN-001 is now a fully reviewed three-way identifier collision.** Arrears & Collection (batch 12), Loan Disbursement and Loan Origination & Decision declare TT-LEN-001, FNS-LEN-001 and FIS-LEN-001 for three different service offerings. The living Arrears & Collection recommendation in `coverage-status.md` is updated; historical batch CSVs are not rewritten. Class-wide identifier remediation is required.
2. **PAY-003 is a newly identified collision among unreviewed records.** Identifier-only preflight found TT-PAY-003, FNS-PAY-003 and ACI-PAY-003 shared by Intraday Liquidity Monitoring, ISO 20022 Payment Origination and Payment Sanctions Screening. All three remain `not_reviewed` and are queued for batch 14; this preflight does not mark them reviewed. PAY-002 is unique within the payments-financial-messaging group.
3. **Disbursement and origination-decision capabilities do not verify common REST boundaries.** Temenos documents POST LoanDisubursment creating a payment-order instruction and POST ConsumerLoan creating a loan, with credit assessment before disbursement. Finastra documents automated/manual/committee approval and FIS documents configurable approval rules. Customer-requested versus bank-user-initiated disbursement and the absence of a common approve/decline schema prevent exact or cross-vendor boundary claims.
4. **Repayment-schedule evidence is stronger but operation models differ.** Temenos provides schedule retrieval, simulation and recalculation; Finastra states that schedules are generated automatically and regenerated after renegotiation; FIS describes dated payment queues and auto re-amortization. These do not establish one external-customer REST schedule-generation and instalment contract.
5. **The declared loan-accrual batch file is not verified.** Temenos located evidence is limited to loan-event interest properties and explicitly excludes system-initiated activities from its guide. Finastra documents accrual/non-accrual modes and schedule regeneration; FIS documents multiple accrual schedules and auto re-amortization. No common internal-application batch file, run identifier, posting acknowledgement or replay contract emerges.
6. **External credit-scoring evidence is asymmetric.** Finastra's dated origination factsheet explicitly lists third-party interfaces to external credit bureau systems (partial). FIS Credit Assessment describes internal risk rating and probability of default/loss given default (capability-only), while Temenos material only located a customer credit-score attribute (unsupported for external-provider integration).
7. **Interbank MT origination is not established as a common external-partner REST boundary.** Temenos documents MT SWIFT inward/outward delivery-message management and payment initiation (partial). Finastra provides an API-based ISO 20022-native payment hub and MT103 confirmation-tracking material (capability-only). ACI educational SWIFT/GPI material is not a Universal Payments product contract (unsupported).
8. **Generic product mapping remains material.** The generic `FIS Core Banking` reference ambiguity and the Finastra Universal Banking ownership/reference-currency question recorded in batches 9-10 remain unresolved; this batch located no first-party evidence that resolves them. Product-specific evidence is not silently treated as evidence for the declared references.
9. **No exact cross-vendor boundary is verified in this batch.** All six boundary rows recommend both vendor-evidence and boundary-definition remediation. This is not a finding that the underlying lending or payment capabilities are absent.
10. **Coverage becomes 102 reviewed / 525 unreviewed / 306 vendor rows.** Lending is complete at 9/9, payments-financial-messaging starts at 1/8, and T2 is 30/46 with 16 records remaining. All source catalogue records remain active/proposed and non-admitted; owner decisions remain `not_decided`.

## Key first-party sources

- Temenos retail lending workflow (disbursement, loan creation, payment schedule and repayment APIs): https://developer.temenos.com/article/end-end-retail-lending-workflow (publication date not disclosed).
- Temenos Transact APIs (arrangement repayment schedules, payment initiation and MT SWIFT delivery messages; customer credit-score material): https://developer.temenos.com/transact-apis (publication date not disclosed).
- Temenos Lending Events Lifecycle Guide (loan-event interest properties): https://developer.temenos.com/article/lending-events-lifecycle-guide (publication date not disclosed).
- Finastra Fusion Essence End to End Lending capabilities factsheet (disbursement, repayment schedules, accrual and re-amortization): https://www.finastra.com/sites/default/files/file/2022-01/resource-end-to-end-lending-capabilities-lenders-building-societies_0.pdf (2022-01).
- Finastra Fusion Essence Loan Origination factsheet (assessment, approval and external credit-bureau interfaces): https://www.finastra.com/sites/default/files/documents/2018/04/brochure_fusion-loan-origination-factsheet.pdf (2018-04).
- Finastra Global PAYplus overview: https://www.finastra.com/solutions/payments/corporate-payments/fusion-global-payplus (publication date not disclosed).
- Finastra Fusion Global PAYplus SWIFT universal confirmation factsheet (MT103 confirmations): https://www.finastra.com/sites/default/files/2020-03/brochure_swift-universal-confirmation.pdf (PDF metadata 2020-03-11).
- FIS Commercial Lending Suite overview (origination workflows, approval rules and open APIs): https://www.fisglobal.com/products/fis-commercial-lending-suite (publication date not disclosed).
- FIS Commercial Loan Servicing brochure (disbursement, payment processing, accrual schedules and auto re-amortization): https://www.fisglobal.com/-/media/fisglobal/files/pdf/brochure/banking-commercial-loan-servicing-brochure.pdf (PDF metadata 2021-03-03).
- FIS Credit Assessment overview (internal credit assessment and risk rating): https://fisglobal.com/en/banking-solutions/lending/commercial-lending/fis-commercial-lending-suite/fis-credit-assessment (publication date not disclosed).
- ACI Swift GPI overview (related educational material only): https://www.aciworldwide.com/what-is-swift-gpi (publication date not disclosed).

## Explicit limitations

- No live vendor tenant, API call, loan disbursement, origination decision, schedule generation, accrual run, recalculation, external scoring request or interbank MT message was tested. All claims are documentary only; no `exact_boundary` claim is made in this batch.
- Temenos, Finastra product-page, FIS product-page and ACI pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps are not publication dates.
- Some long Temenos catalog/solution reads and the Finastra Global PAYplus page were truncated by automated retrieval. Targeted first-party search excerpts support only the located claims recorded in the vendor register; no missing schema or operation is inferred.
- The ACI Universal Payments URL resolved to generic About ACI content rather than product-contract material. The retrieved ACI Swift GPI page is educational SWIFT/GPI material and is used only to explain the `unsupported` assessment, not as ACI product-contract proof.
- Finastra and FIS evidence is product-specific. Current-release behavior, generic `FIS Core Banking` mapping and Finastra Universal Banking reference currency/ownership remain unconfirmed.
- `capability_only` and `unsupported` record the located evidence and its limits; they do not prove that a vendor capability is absent.
- Intraday Liquidity Monitoring, ISO 20022 Payment Origination and Payment Sanctions Screening remain unreviewed despite the identified PAY-003 collision. Their substantive review must complete the class-wide assessment in batch 14.
