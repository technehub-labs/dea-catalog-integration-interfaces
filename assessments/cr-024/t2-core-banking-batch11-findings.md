# Tranche 2 batch 11 findings: core-banking deposits and payments (6 records)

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
| Account Charges & Fees | file-transfer / batch | rel:if-0082-exposes | 3 (2 partial; 1 unsupported; DPM-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Account Mandate & Signatory | rest-api / request-response | rel:if-0083-exposes | 3 (2 partial; 1 unsupported; product-mapping gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Bulk Payment File | file-transfer / batch | rel:if-0084-exposes | 3 (2 partial; 1 capability-only; mapping/retrieval gaps) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Certificate of Deposit | file-transfer / batch | rel:if-0085-exposes | 3 (2 partial; 1 unsupported; DPM-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Deposit Account Origination | rest-api / request-response | rel:if-0086-exposes | 3 (1 exact-boundary; 1 partial; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Deposit Interest Rate Administration | file-transfer / batch | rel:if-0087-exposes | 3 (2 partial; 1 unsupported; DPM-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch11.csv` (18 rows) and `interface-boundary-assessment-t2-core-banking-batch11.csv` (6 rows).

## Cross-cutting findings

1. **DPM-003 is a confirmed four-way identifier collision.** Account Charges & Fees, Certificate of Deposit and Deposit Interest Rate Administration are reviewed here. Deposit Regulatory Reporting declares the same FC/TT/ACI-DPM-003 identifiers but remains `not_reviewed`; it is queued for batch 12. Only the three reviewed DPM-003 living recommendations record the collision; the fourth remains queued, and historical CSVs are not rewritten.
2. **Charges, certificate and rate capabilities do not verify the declared batch files.** Oracle provides module/screen and product-maintenance evidence; Temenos provides arrangement, lifecycle and pricing APIs. No common input schema, run identifier, approval model, posting/activation acknowledgement or replay contract emerges.
3. **Account Mandate & Signatory evidence is narrower than the preflight suggested.** Oracle documents CIF/account-signatory maintenance screens. Temenos CMB located evidence retrieves account signatories and separately manages direct-debit mandates. Direct-debit mandates are not account-signatory authority, and no create/update account-mandate REST contract was located.
4. **Bulk Payment File has the strongest file evidence but material direction and mapping gaps.** Oracle describes corporate-customer pain.001 upload and consolidation batches; Temenos describes bank-office upload/manual capture plus online-channel APIs; ACI supports FileAct/InterAct/MX at capability level. These do not establish one internal-application file boundary.
5. **Deposit Account Origination has one narrow exact documentary match.** Temenos documents POST Create Account with partyIds, productId and currency and a 200 OK response. This is a vendor-specific Postman/sandbox example, not a live test, proof of every pricing condition, mixed-consumer authentication evidence or a common cross-vendor contract.
6. **ACI corroboration is explicitly limited.** No first-party Universal Payments interface was located for charges, mandates, certificates, origination or rate administration; those rows are `unsupported`. Bulk is `capability_only`. Investor and SEC materials were not used as product-contract proof.
7. **Product and version mapping remains material.** Oracle's UB module guide is dated 2018-06 while the bulk-file guide is Release 12.4; Temenos CMB is regional/product-specific and Open Banking/Payments mapping to the declared Transact reference needs confirmation. Product-specific evidence is not silently treated as a common contract.
8. **No exact cross-vendor boundary is verified in this batch.** All six boundary rows recommend both vendor-evidence and boundary-definition remediation. This is not a finding that the underlying banking capabilities are absent.
9. **Coverage becomes 90 reviewed / 537 unreviewed / 270 vendor rows.** T2 is 18/46 with 28 records remaining. All source catalogue records remain active/proposed and non-admitted; owner decisions remain `not_decided`.

## Key first-party sources

- Oracle charges: https://docs.oracle.com/cd/F51901_01/PDF/Core/Int_Chargs.pdf (2021-11).
- Oracle mandates: https://docs.oracle.com/cd/G29457_01/PDF/Core/Modularity/Sign_Verify.pdf (2025-04).
- Oracle bulk: https://docs.oracle.com/cd/E94311_01/PDF/PM/PM.pdf (2018-06) and https://docs.oracle.com/cd/E87428_01/html/Bulk_File_Handling/Bulk_File_Handling02_Payment_Processing.htm (Release 12.4, date not disclosed).
- Oracle certificates: https://docs.oracle.com/cd/G14514_01/PDF/TD/Term_Deposits.pdf (2024-09).
- Oracle origination: https://docs.oracle.com/cd/F18207_01/PDF/ProcessDocs/Savings_Account_Creation.pdf (2019-05) and https://docs.oracle.com/cd/G52361_01/PDF/RestService/Oracle_Flexcube_Restful_Services_Usage.pdf (2026-04).
- Oracle rates: https://docs.oracle.com/cd/G61377_01/PDF/AcceleratorPack/ProductDocument/apack_prod_doc_fcubs_td.pdf (2026-10).
- Temenos APIs and guides: https://developer.temenos.com/transact-apis, https://developer.temenos.com/cmb, https://developer.temenos.com/open-banking&payments, https://developer.temenos.com/article/deposit-account, https://developer.temenos.com/article/term-deposit-events-lifecycle-guide and https://developer.temenos.com/temenos-enterprise-product-pricing-apis (publication dates not disclosed).
- ACI related material: https://aciworldwide.com/solutions/universal-payments and https://aciworldwide.com/what-we-do/wholesale-payments/payments-processing/payments-hub.aspx.

## Explicit limitations

- No live vendor tenant, API call, charge calculation, mandate maintenance, bulk file, certificate issuance/renewal, account origination or rate administration was tested.
- Temenos pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps are not publication dates. The Enterprise Product Pricing page failed one automated retrieval and succeeded on retry, so it is treated as retrieved rather than unavailable.
- The ACI Payments Hub page blocked direct automated retrieval. Targeted first-party search excerpts are used only for capability-only context, not exact contract evidence. This is recorded as one unavailable source page in the living coverage status.
- Some long Oracle PDF and Temenos catalog reads were truncated. Targeted first-party search excerpts support only the located claims recorded in the vendor register; no missing schema or operation is inferred.
- Deposit Regulatory Reporting remains unreviewed despite the confirmed DPM-003 collision. Its substantive review must complete the class-wide assessment in batch 12.
