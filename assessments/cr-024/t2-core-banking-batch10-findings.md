# Tranche 2 batch 10 findings: core-banking customer-deposit accounts (6 records)

## Status and authority

Reviewer assessment work product only. No catalogue record, relationship, lifecycle status or approval status was changed. Recommendations are not approvals; issue #12 remains the controlling owner-governed admission decision and issue #16 tracks the review workstream.

- Interface population baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS source pin: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC source pin: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Review date: 2026-12-29
- Method: `evidence-review-methodology.md`; review status `reviewed_tranche_2`.

## Records reviewed

| Interface | Kind / pattern | Exposure | Distinct publishers | Recommendation |
|---|---|---|---:|---|
| General Ledger Interface | file-transfer / batch | rel:if-0076-exposes | 3 (2 partial; 1 capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Interest Accrual & Capitalization | file-transfer / batch | rel:if-0077-exposes | 3 (2 partial; 1 capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Regulatory Reporting Extraction | file-transfer / batch | rel:if-0078-exposes | 3 (3 partial; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Standing Order & Scheduled Transfer | file-transfer / batch | rel:if-0079-exposes | 3 (2 partial; 1 capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Teller Cash Management | rest-api / request-response | rel:if-0080-exposes | 3 (2 partial; 1 capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Transaction Posting | rest-api / request-response | rel:if-0081-exposes | 3 (2 partial; 1 capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch10.csv` (18 rows) and `interface-boundary-assessment-t2-core-banking-batch10.csv` (6 rows).

## Cross-cutting findings

1. **No `exact_boundary` claim is verified in this batch.** All six records have partial or capability-only vendor evidence and material common-contract gaps. This is not a finding that the underlying banking capabilities are absent.
2. **`CDA-005` is now confirmed across two reviewed records.** Account Statement Generation (batch 9) and Interest Accrual & Capitalization (this batch) both declare TT-CDA-005, FNS-CDA-005 and FIS-CDA-005 for different service offerings. The living Account Statement Generation recommendation now states that class-wide identifier remediation is required; historical batch-9 CSVs are not rewritten.
3. **General-ledger posting does not establish the declared batch file.** Temenos provides accounting/branch APIs, Finastra describes a real-time GL platform, and FIS HORIZON describes automatic interfacing through a user-defined interface table. These are different boundary shapes.
4. **Interest accrual/capitalization is strongly corroborated as capability, not as a common file.** Temenos provides re-accrual API and capitalisation-event evidence; Finastra and FIS provide product/accrual controls. The shared CDA-005 identifiers are a separate material defect.
5. **Regulatory reporting evidence is heterogeneous.** ODS/ETL, analytics feeds and report-design/government-reporting capabilities do not establish one internal-analyst regulatory dataset extract, jurisdiction model or delivery contract.
6. **Standing Order & Scheduled Transfer has a direct pattern conflict.** Located evidence describes standing-instruction APIs and automatic transfer processing, while the record declares file-transfer/batch. No common instruction file or recurrence/exception contract is established.
7. **Teller Cash Management is only partially corroborated.** Teller accounting, browser teller processing and cash-device integration do not establish the specific REST cash-position/denomination resource, balancing semantics or commit model.
8. **Transaction Posting does not verify one combined mixed-consumer operation.** Temenos documents debit/credit endpoints and a separate overdraft-limit endpoint; Finastra native evidence is capability-only; FIS KCORE24 describes posting and overdraft management at product level. Overdraft checking on posting is not established as a shared operation.
9. **Vendor-reference remediation remains necessary across all six records.** Generic `FIS Core Banking` spans multiple distinct FIS cores. Finastra announced the Universal Banking acquisition on 2026-06-19, but no first-party completion notice was located; current ownership/reference currency is not inferred.
10. **Coverage becomes 84 reviewed / 543 unreviewed / 252 vendor rows.** T2 is 12/46 with 34 records remaining. All records remain active/proposed and non-admitted.

## Explicit limitations

- No live vendor tenant, API call, GL posting, interest run, regulatory extract, standing-order file, teller cash operation or transaction posting was tested.
- Temenos pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps are not publication dates. The Interest Capitalised event page failed one automated retrieval attempt and succeeded on retry, so it is treated as retrieved rather than unavailable.
- Some long Finastra pages and FIS PDF reads were truncated. Targeted first-party search excerpts are used only for located claims; no exact contract is inferred from a snippet. The Finastra Essence brochure is dated 2018-04, FIS Profile is dated 2023, and HORIZON/KCORE24 brochure currency is qualified in the vendor register.
- Finastra acquisition announcement reviewed: https://www.finastra.com/press-media/pollen-street-capital-acquire-universal-banking (2026-06-19). No first-party completion notice was located; this is a reference-currency limitation, not proof that the transaction completed or did not complete.
- FIS product-mapping evidence: https://codeconnect.fisglobal.com/app/apicatalog. HORIZON, Profile and KCORE24 evidence is product-specific and is not silently substituted for the generic declared FIS Core Banking reference.
- The other identifier collisions queued by the batch-9 preflight remain for their own substantive reviews; this batch marks only the six records above as reviewed.
