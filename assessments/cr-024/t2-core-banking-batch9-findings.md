# Tranche 2 batch 9 findings: core-banking customer-deposit accounts (6 records)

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
| Account Opening Interface | rest-api / request-response | rel:if-0070-exposes | 3 (1 exact-boundary; 1 capability-only; 1 partial; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Account Statement Generation Interface | file-transfer / batch | rel:if-0071-exposes | 3 (2 partial; 1 capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Balance & Interest Enquiry Interface | rest-api / request-response | rel:if-0072-exposes | 3 (2 partial; 1 capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Cheque Clearing Interface | file-transfer / batch | rel:if-0073-exposes | 3 (capability-only; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Dormancy & Escheatment Interface | file-transfer / batch | rel:if-0074-exposes | 3 (2 partial; 1 unsupported; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| End-of-Day Batch Processing Interface | file-transfer / batch | rel:if-0075-exposes | 3 (2 partial; 1 unsupported; reference-currency gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch9.csv` (18 rows) and `interface-boundary-assessment-t2-core-banking-batch9.csv` (6 rows).

## Cross-cutting findings

1. **Only one narrow `exact_boundary` claim is verified.** Temenos documents POST Create Account with JSON party/product/currency input and a 200 OK arrangementActivity response. This is a vendor-specific Postman/sandbox example for NEGOTIABLE.ACCOUNT, not a live test, universal retail-account contract or cross-vendor substitutability proof.
2. **Account Statement Generation has partial, heterogeneous evidence.** Temenos documents statement delivery-channel configuration, Finastra lists Statements in a dated 2018 diagram, and FIS documents monthly statement processing in an MBP benchmark. None establishes the declared external-customer batch file contract.
3. **`CDA-005` is confirmed across two T2 records.** Account Statement Generation and Interest Accrual & Capitalization both declare TT-CDA-005, FNS-CDA-005 and FIS-CDA-005. This requires class-wide identifier remediation. Interest Accrual & Capitalization remains unreviewed and is not marked reviewed by this batch.
4. **Balance & Interest Enquiry is not corroborated as one combined external-customer REST operation.** Temenos separates balance and arrangement-condition APIs; Finastra evidence concerns a Salt Edge integration for balances; FIS describes account processing and interest/fee calculation.
5. **Cheque Clearing evidence is adjacent only.** Temenos branch/payment APIs, the Finastra-listed Newgen iCheque app and FIS Item Processing do not establish the declared incoming internal-application clearing-file boundary.
6. **Dormancy & Escheatment is incompletely supported.** Temenos documents dormancy-status API/events but not escheatment or batch files; Finastra is unsupported; FIS Profile evidence is dated 2023 and does not define the declared activation/escheatment file contract.
7. **End-of-Day Batch Processing is not verified as a file interface.** Temenos provides close-of-business service metadata, Finastra is unsupported, and FIS provides a dated MBP v3.11 benchmark with EOD workflows and Batch Transaction Load. The pinned ISS offering says `EOY/COB` although the interface and reviewed evidence use EOD/COB; this terminology mismatch requires owner confirmation.
8. **Vendor-reference remediation is required across all six records.** FIS Code Connect lists AffinityEdge, HORIZON, IBS, Profile, Modern Banking Platform and Systematics as distinct cores, so generic `FIS Core Banking` references cannot be silently mapped to one product. Finastra announced on 2026-06-19 that Pollen Street Capital would acquire Universal Banking; no first-party completion notice was located, so current ownership/reference currency is not inferred.
9. **All six boundary recommendations therefore combine `remediate_vendor_evidence` and `remediate_boundary_definition`.** This reflects reference/product-mapping and ownership-currency gaps in addition to missing common contracts; it is not a finding that no vendor capability exists.
10. **T2 starts at 6/46 reviewed.** Overall coverage becomes 78 reviewed, 549 unreviewed and 234 vendor rows. All records remain active/proposed and non-admitted.

## T2 identifier-only preflight (not substantive review)

An identifier-only scan of all 46 T2 interface records was used to detect collisions before future batches. Only the six records above are marked `reviewed_tranche_2`. The following later collisions are queued for their own evidence reviews and are not represented as completed assessments:

- `DPM-003`: account-charges-fees, certificate-of-deposit, deposit-interest-rate-administration and deposit-regulatory-reporting.
- `LEN-001`: arrears-collection, loan-disbursement and loan-origination-decision.
- `PAY-003`: intraday-liquidity-monitoring, iso-20022-payment-origination and payment-sanctions-screening.
- `TRF-003`: fx-deal-capture, guarantee-avalisation and treasury-position-risk-reporting.
- `CDA-005`: account-statement-generation (reviewed here) and interest-accrual-capitalization (still unreviewed).

## Explicit limitations

- No live vendor tenant, API call, account opening, statement delivery, balance/interest enquiry, cheque clearing file, dormancy/escheatment process or EOD job was tested.
- Temenos pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps and sample response dates are not treated as publication dates.
- Finastra Open Banking Compliance Solution and Universal Banking Apps automated page reads were truncated before the relevant app details. Only targeted first-party search excerpts are used for those limited claims; no exact contract is inferred.
- Finastra Fusion Essence evidence is a dated 2018-04 brochure. FIS Profile evidence is dated 2023 and the MBP benchmark is dated 2024/MBP v3.11. None is represented as current generic product behavior.
- Finastra acquisition announcement reviewed: https://www.finastra.com/press-media/pollen-street-capital-acquire-universal-banking (2026-06-19). No first-party completion notice was located; this is recorded as a reference-currency limitation, not as proof that the transaction completed or did not complete.
- FIS product-mapping evidence: https://codeconnect.fisglobal.com/app/apicatalog. Product-specific pages are related evidence only until the owner confirms the exact declared core product/version.
- The T2 preflight scan checked identifiers only. Later records listed above remain `not_reviewed` and require full vendor/boundary research in their own batches.
