# Tranche 2 batch 15 findings: core-banking SEPA/ACH and trade finance/treasury (6 records)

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
| SEPA & ACH Payment File | file-transfer / batch | rel:if-0106-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| FX Deal Capture | rest-api / request-response | rel:if-0109-exposes | 3 (2 partial; 1 capability-only; TRF-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Guarantee & Avalisation | rest-api / request-response | rel:if-0111-exposes | 3 (2 partial; 1 unsupported; TRF-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Treasury Position & Risk Reporting | file-transfer / batch | rel:if-0115-exposes | 3 (2 partial; 1 capability-only; TRF-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Bill Collection | file-transfer / batch | rel:if-0107-exposes | 3 (2 partial; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Counterparty Limit Enforcement | rest-api / request-response | rel:if-0108-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch15.csv` (18 rows: 12 partial, 4 capability-only, 2 unsupported) and `interface-boundary-assessment-t2-core-banking-batch15.csv` (6 rows).

## Cross-cutting findings

1. **TRF-003 is now a fully reviewed three-way identifier collision.** FX Deal Capture, Guarantee & Avalisation and Treasury Position & Risk Reporting declare FC-TRF-003, TT-TRF-003 and FIS-TRF-003 for three different service offerings. All three are `reviewed_tranche_2`; their living recommendations record class-wide identifier remediation. Historical CSVs are not rewritten.
2. **The all-46 identifier preflight is complete.** Independent reads of every pinned core-banking interface confirm PAY-001 belongs only to SEPA & ACH Payment File, TRF-002 only to Bill Collection and TRF-006 only to Counterparty Limit Enforcement. Other pre-existing collisions outside this batch were not reassessed or rewritten.
3. **SEPA/ACH capability does not verify the declared internal-application file.** Temenos provides a dated REST Payment Orders POST guide, Finastra provides product-specific bulk/ACH file and SEPA processing evidence, and ACI describes consolidated corporate-client files routed to SEPA/ACH. Common file direction, schema, validation and acknowledgement semantics remain absent.
4. **FX evidence is asymmetric and incomplete for forward capture.** Oracle describes dealing-room upload and GET Foreign Exchange Details; Temenos provides a concrete spot POST returning TRADE_ID plus broader catalog/excerpt evidence; FIS Global FX is a separate external portal. None establishes a common internal-application REST capture contract for both spot and forward deals.
5. **Guarantee evidence does not establish an external-partner REST boundary.** Oracle located Direct Banking initiation/amendment contents and REST GET Guarantee Details; Temenos located create/update/manage guarantee API catalog text. FIS open-account supply-chain/receivables material is unsupported for guarantee/avalisation and is not silently mapped.
6. **Position and risk reports do not verify a common analyst batch file.** Oracle located report-batch, MAP/SIR and FX-position report evidence; Temenos located position/report APIs with mark-to-market P/L; FIS Treasury products describe position and risk reporting. Protocol, consolidation, exposure semantics and file-delivery contracts differ or remain missing.
7. **Outward bill collection has partial capability evidence only.** Oracle documents batch dispatch covering letters and bulk outward-contract booking; Temenos first-party search excerpts locate create/fetch/amend outward-collection APIs. Neither establishes the declared external-partner file-transfer schema and acknowledgement contract. FIS receivables material is unsupported for this claim.
8. **Limit administration is not synchronous enforcement.** Oracle located utilization workflows and generic REST enablement but no limit-specific REST operation; Temenos located utilization recording/retrieval APIs; FIS Enterprise Risk Suite provides separate real-time monitoring and predeal checks. No common internal-application allow/block decision contract emerges.
9. **Product mapping and currency remain material.** Finastra Universal Banking ownership/reference currency is unresolved; Global PAYplus evidence is not silently mapped. ACI Universal Payments mapping remains unconfirmed and the ACI file scenario is corporate-facing. FIS Global FX, Treasury and Enterprise Risk Suite are separate products and are not silently mapped to generic FIS Core Banking.
10. **No exact cross-vendor boundary is verified in this batch.** All six boundary rows recommend both vendor-evidence and boundary-definition remediation. This is not a finding that the underlying payment, FX, guarantee, treasury, collection or limit capabilities are absent.
11. **Seven primary reads were truncated.** Temenos Transact APIs and BCES; Oracle FX, Direct Banking trade finance, Reports, Limits and Collateral Management, and Outward Retail Bill Contract. Only located text and explicitly identified first-party search excerpts are used; no missing operation or schema is inferred.
12. **Coverage becomes 114 reviewed / 513 unreviewed / 342 vendor rows.** T2 is 42/46 with four remaining; payments-financial-messaging is complete at 8/8 and trade-finance-treasury is 5/9. All source catalogue records remain active/proposed and non-admitted; owner decisions remain `not_decided`.

## Key first-party sources

- Temenos SEPA Payment Order guide (REST payment-order initiation): https://developer.temenos.com/article/creating-sepa-payment-order (2021-05-07).
- Temenos FOREX Spot Trade guide (spot POST and trade retrieval): https://developer.temenos.com/article/creating-forex-spot-trade (2021-05-10).
- Temenos Transact APIs (FX, guarantees, treasury positions/reports and limits): https://developer.temenos.com/transact-apis (publication date not disclosed; automated read truncated).
- Temenos Business & Corporate Enterprise Service (outward collections): https://developer.temenos.com/solutions/business-corporate-enterprise-service (publication date not disclosed; automated read truncated; targeted first-party search excerpts only for located operations).
- Oracle FLEXCUBE Universal Banking FX guide: https://docs.oracle.com/cd/E53393_01/PDF/FX/FX.pdf (Release 12.0.3, April 2014; automated read truncated).
- Oracle FLEXCUBE Universal Banking REST guide: https://docs.oracle.com/cd/F42208_01/PDF/RestService/Oracle_Flexcube_Restful_Services_Usage.pdf (Release 14.5, May 2021; PDF metadata 2022-03-16).
- Oracle FLEXCUBE Direct Banking Corporate Trade Finance manual: https://docs.oracle.com/cd/E52305_01/PDF/UserManual/User%20Manual%20Oracle%20FLEXCUBE%20Direct%20Banking%20Corporate%20Trade%20Finance.pdf (Release 12.0; PDF metadata 2014-02-10; automated read truncated).
- Oracle FLEXCUBE Universal Banking Reports guide: https://docs.oracle.com/cd/F44735_01/PDF/CORE/Reports.pdf (Release 11.10, August 2021; automated read truncated).
- Oracle FLEXCUBE Universal Banking Retail Bills Automatic Processes: https://docs.oracle.com/cd/F20443_01/html/Retail_Bills/RB09_Auto.htm (publication date not disclosed; full read).
- Oracle FLEXCUBE Universal Banking Outward Retail Bill Contract: https://docs.oracle.com/cd/E86273_01/html/Retail_Bills/RB05_Otw_Contract.htm (Release 12.4; publication date not disclosed; automated read truncated).
- Oracle FLEXCUBE Universal Banking Limits and Collateral Management: https://docs.oracle.com/cd/F55411_01/PDF/EL/LCM.pdf (Release 11.11, May 2022; automated read truncated).
- Oracle FLEXCUBE Universal Banking REST guide, later release: https://docs.oracle.com/cd/G14514_01/PDF/RestService/Oracle_Flexcube_Restful_Services_Usage.pdf (Release 14.7.5, September 2024; PDF metadata 2024-10-07).
- Finastra Global PAYplus factsheet: https://www.finastra.com/sites/default/files/file/2024-01/resource-finastra-global-playplus.pdf (2024-01; PDF metadata 2024-01-11).
- Finastra ISO 20022 solution overview: https://www.finastra.com/sites/default/files/file/2024-01/resource-iso-20022-paving-way-financial-innovation.pdf (PDF metadata 2024-01-10).
- ACI Unified corporate payments: https://www.aciworldwide.com/blog/unified-corporate-payments (publication date not disclosed).
- ACI RTGS/wires and cross-border overview: https://www.aciworldwide.com/solutions/aci-high-value-real-time-payments (publication date not disclosed).
- FIS Global FX: https://www.fisglobal.com/products/global-fx (publication date not disclosed).
- FIS Supply Chain Finance Platform (related material only for unsupported guarantee/bill claims): https://www.fisglobal.com/products/bank-supply-chain-finance-platform (publication date not disclosed).
- FIS Treasury, Risk and Payment Suite: https://www.fisglobal.com/products/treasury-risk-and-payment-suite (publication date not disclosed).
- FIS Treasury and Risk Solutions overview: https://www.fisglobal.com/-/media/fisglobal/files/pdf/brochure/treasury-and-risk-solutions-overview.pdf (PDF metadata 2016-06-10).
- FIS Enterprise Risk Suite: https://www.fisglobal.com/products/fis-enterprise-risk-suite (publication date not disclosed).

## Explicit limitations

- No live vendor tenant, API call, payment file, FX deal, guarantee, position/risk file, outward-collection file or limit-enforcement decision was tested. All claims are documentary only; no `exact_boundary` claim is made in this batch.
- Pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps are not publication dates. Dated Oracle, Finastra, Temenos and FIS documents do not establish current-release behavior.
- Seven primary reads were truncated: Temenos Transact APIs and BCES; Oracle FX, Direct Banking trade finance, Reports, Limits and Collateral Management, and Outward Retail Bill Contract. Targeted first-party search excerpts are used only for explicitly located claims, especially Temenos outward collections and the broader FX catalog statement; no missing content is inferred.
- Finastra and ACI evidence is product-specific. Finastra Universal Banking ownership/reference currency and ACI Universal Payments product mapping remain unconfirmed. FIS Global FX, Treasury and Enterprise Risk Suite are explicitly treated as separate products from generic FIS Core Banking.
- `capability_only` and `unsupported` record the located evidence and its limits; they do not prove that a vendor capability is absent.
- FX Netting & Settlement, Letter of Credit Issuance, Money Market Placement and Treasury End-of-Period Batch remain `not_reviewed` and are queued for batch 16.
