# Tranche 2 batch 12 findings: core-banking regulatory reporting, payment orders and lending servicing (6 records)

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
| Deposit Regulatory Reporting | file-transfer / batch | rel:if-0088-exposes | 3 (2 partial; 1 unsupported; DPM-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Payment Order & Fund Transfer | rest-api / request-response | rel:if-0089-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Arrears & Collection | file-transfer / batch | rel:if-0090-exposes | 3 (2 partial; 1 capability-only; LEN-001 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Collateral Registration & Valuation | rest-api / request-response | rel:if-0091-exposes | 3 (2 partial; 1 unsupported; product-mapping gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Credit Limit & Exposure Checking | rest-api / request-response | rel:if-0092-exposes | 3 (1 partial; 1 capability-only; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Early Settlement & Restructuring | rest-api / request-response | rel:if-0093-exposes | 3 (2 partial; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch12.csv` (18 rows) and `interface-boundary-assessment-t2-core-banking-batch12.csv` (6 rows).

## Cross-cutting findings

1. **DPM-003 is now a fully reviewed four-way identifier collision.** Account Charges & Fees, Certificate of Deposit, Deposit Interest Rate Administration (batch 11) and Deposit Regulatory Reporting (this batch) all declare FC-DPM-003, TT-DPM-003 and ACI-DPM-003 for four different service offerings. The living recommendations in `coverage-status.md` are updated to record all four reviewed records; historical batch CSVs are not rewritten. Class-wide identifier remediation is required.
2. **LEN-001 is a newly confirmed three-way identifier collision.** Arrears & Collection is reviewed here and declares TT-LEN-001, FNS-LEN-001 and FIS-LEN-001. Loan Disbursement and Loan Origination & Decision declare the same three identifiers but remain `not_reviewed`; both are queued for batch 13. No other collision was found among the reviewed identifiers: DPM-002, LEN-004, LEN-005 and LEN-007 are unique within their groups, and the remaining lending records use LEN-002, LEN-003 and LEN-006.
3. **Regulatory reporting evidence does not verify a common internal-analyst batch extract.** Oracle documents report batch maintenance/execution and states that regulatory reporting is mainly manually prepared returns from branches (Release 11.10, 2021-08). Temenos CRS evidence is regime-specific AEoI XML reporting of account-holder tax information. ACI is `unsupported`. These are different delivery models, not one substitutable dataset-extract boundary.
4. **Payment Order & Fund Transfer has real REST evidence but no common mixed-consumer contract.** Oracle Release 14.2 (2018-12) section 3.3.7 documents a POST Funds Transfer Service between accounts with Auto Auth rights; Temenos documents inward/outward funds-transfer, bulk-transfer and ACH/wire payment-creation APIs. ACI evidence is merchant payments orchestration (`capability_only`). Dated release scope and product-specific operations prevent an exact or common boundary claim.
5. **Arrears & Collection declared external-customer batch file-transfer is not verified.** Temenos Transact Data Hub provides read-only retrieval of loans delinquent more than 30 days; Finastra Fusion Essence describes arrears/delinquency servicing capability; FIS material is first-party collections BPM/services (`capability_only`). Collection initiation and any customer-facing batch file contract remain unverified.
6. **Collateral and credit-limit evidence is product-, region- or domain-specific.** Temenos collateral evidence is a US-specific collateral-creation API; Temenos credit-limit evidence is administration, approval and utilization reporting rather than a synchronous exposure check. Finastra evidence is a dated capability factsheet. FIS collateral material concerns securities finance and derivatives margin, and FIS limits material concerns market/credit risk-limit monitoring; both are recorded `unsupported` for the declared lending boundaries rather than silently remapped.
7. **Early Settlement & Restructuring lacks a common external-customer REST contract.** Temenos documents an Initiate Loan Payoff Activity and a `restructure.loanRestructured` event; Finastra describes loan restructure/renegotiation capability; no relevant FIS first-party evidence was located (`unsupported`). Payoff calculation, event notification and functional descriptions do not establish one request-response boundary or state model.
8. **Generic product mapping remains material.** The generic `FIS Core Banking` reference ambiguity and the Finastra Universal Banking ownership/reference-currency question recorded in batches 9-10 remain unresolved; this batch located no first-party evidence that resolves them. Product-specific evidence is not silently treated as evidence for the declared references.
9. **No exact cross-vendor boundary is verified in this batch.** All six boundary rows recommend both vendor-evidence and boundary-definition remediation. This is not a finding that the underlying banking capabilities are absent; several are strongly corroborated at capability level.
10. **Coverage becomes 96 reviewed / 531 unreviewed / 288 vendor rows.** Deposits-payments is complete at 8/8 and T2 is 24/46 with 22 records remaining. All source catalogue records remain active/proposed and non-admitted; owner decisions remain `not_decided`.

## Key first-party sources

- Oracle regulatory reporting: https://docs.oracle.com/cd/F44735_01/PDF/CORE/Reports.pdf (Release 11.10.0.0.0, 2021-08).
- Oracle fund transfer: https://docs.oracle.com/cd/E99083_01/PDF/RestService/Oracle_Flexcube_Restful_Services_Usage.pdf (Release 14.2.0.0.0, 2018-12, section 3.3.7).
- Temenos regulatory reporting: https://www.temenos.com/products/core-banking/regulatory-compliance/temenos-common-reporting-standards-crs/ (date not disclosed).
- Temenos APIs: https://developer.temenos.com/transact-apis (funds transfer and payments, US Collateral API, Credit Limits, Initiate Loan Payoff Activity), https://developer.temenos.com/transact-data-hub (Customer Loan delinquency) and https://developer.temenos.com/events/event-explorer (restructure.loanRestructured); publication dates not disclosed.
- Finastra lending servicing, collateral, limits and restructuring: https://www.finastra.com/sites/default/files/file/2022-01/resource-end-to-end-lending-capabilities-lenders-building-societies_0.pdf (Fusion Essence End to End Lending capabilities factsheet, 2022-01).
- FIS collections: https://www.fisglobal.com/-/media/fisglobal/files/pdf/brochure/first-party-collections-brochure.pdf (BPM First Party Collections / CPRS, PDF metadata 2019-10-31).
- ACI related material: https://www.aciworldwide.com/solutions/payments-orchestration-platform (date not disclosed).
- FIS related material recorded as unsupported for the declared lending boundaries: https://www.fisglobal.com/products/fis-securities-finance-trading-and-collateral-platform and https://www.fisglobal.com/products/fis-enterprise-risk-suite (targeted first-party excerpts only).

## Explicit limitations

- No live vendor tenant, API call, regulatory extract, fund transfer, arrears/collection run, collateral valuation, limit check, payoff quote or restructuring was tested. All exactness claims are documentary only; no `exact_boundary` claim is made in this batch.
- Temenos and ACI pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps are not publication dates.
- Some long Oracle PDF and Temenos catalog reads were truncated by automated retrieval. Targeted first-party search excerpts support only the located claims recorded in the vendor register; no missing schema or operation is inferred. Finastra product pages returned consent boilerplate to automated retrieval, so the dated first-party Fusion Essence factsheet PDF is used instead.
- FIS securities-finance collateral and enterprise risk-limit pages were inspected through targeted first-party search excerpts only; they are used solely to explain why the declared FIS lending claims are `unsupported`, not as contract evidence.
- `unsupported` means no substantiating first-party evidence was located for the declared reference; it is not proof that a vendor capability is absent.
- Loan Disbursement and Loan Origination & Decision remain unreviewed despite the confirmed LEN-001 collision. Their substantive review must complete the class-wide assessment in batch 13.
