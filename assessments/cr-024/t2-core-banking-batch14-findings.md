# Tranche 2 batch 14 findings: core-banking payments and financial messaging (6 records)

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
| Intraday Liquidity Monitoring | event-stream / streaming | rel:if-0100-exposes | 3 (3 partial; PAY-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| ISO 20022 Payment Origination | rest-api / request-response | rel:if-0101-exposes | 3 (2 partial; 1 capability-only; PAY-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Payment Sanctions Screening | rest-api / request-response | rel:if-0104-exposes | 3 (1 partial; 2 capability-only; PAY-003 collision) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| KYC Screening | rest-api / request-response | rel:if-0102-exposes | 3 (1 partial; 1 capability-only; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Nostro/Vostro Reconciliation | file-transfer / batch | rel:if-0103-exposes | 3 (1 partial; 1 capability-only; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Secure Financial Message Routing | rest-api / request-response | rel:if-0105-exposes | 3 (3 partial) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch14.csv` (18 rows: 11 partial, 5 capability-only, 2 unsupported) and `interface-boundary-assessment-t2-core-banking-batch14.csv` (6 rows).

## Cross-cutting findings

1. **PAY-003 is now a fully reviewed three-way identifier collision.** Intraday Liquidity Monitoring, ISO 20022 Payment Origination and Payment Sanctions Screening declare TT-PAY-003, FNS-PAY-003 and ACI-PAY-003 for three different service offerings. All three are `reviewed_tranche_2`; their living recommendations in `coverage-status.md` record the class-wide identifier remediation. Historical batch CSVs are not rewritten.
2. **TRF-003 is a newly identified collision among unreviewed records.** Identifier-only preflight across all 46 pinned core-banking interface records found TT-TRF-003, FC-TRF-003 and FIS-TRF-003 shared by FX Deal Capture, Guarantee & Avalisation, and Treasury Position & Risk Reporting. All three remain `not_reviewed` and are queued for the next batch; this preflight does not mark them reviewed.
3. **Other payments identifiers are unique within the pinned group.** PAY-001 belongs to SEPA & ACH Payment File, PAY-002 to Interbank Credit Transfer, PAY-004 to Secure Financial Message Routing, PAY-005 to Nostro/Vostro Reconciliation and PAY-006 to KYC Screening. Only PAY-003 is shared.
4. **Real-time liquidity capability does not verify the declared event stream.** Temenos provides intraday-liquidity data APIs, Finastra describes real-time position monitoring and event centralization, and ACI describes monitoring, thresholds and liquidity-shortfall projection. No common event topic, stream schema, settlement-account position model or analyst subscription contract emerges.
5. **ISO 20022 support does not verify pacs origination.** Finastra and ACI describe ISO-native hubs, CBPR+ and message orchestration; Temenos describes payment-initiation channels and MT SWIFT/ISO MX/XML delivery messages. No common internal-application pacs operation, request/response schema or validation semantics was located.
6. **KYC evidence is asymmetric.** Temenos provides partial Transact workflow/screening API evidence. Finastra's Universal Banking-category Sumsub page is a third-party marketplace listing and capability-only for a native Finastra contract. ACI's located cross-border educational material does not substantiate a Universal Payments KYC screening API and is unsupported.
7. **The nostro/vostro batch-file boundary is not established.** Temenos provides a Nostro/Vostro Account list API and separate nostro-account events, not statement reconciliation. Finastra's dated corporate cash-management factsheet supports multi-bank statements, balance reconciliation and import/export, but not the declared bank internal-analyst file contract. ACI's generic merchant reconciliation article is unsupported for this product boundary.
8. **Sanctions-screening products and deployment models differ.** Temenos FCM is separate from the declared Transact reference; Finastra Total Screening is dated product-specific message-filter evidence; ACI documents API integration to existing external screening platforms. None establishes a common payment-party REST screening contract or match/decision schema.
9. **Secure routing capability does not verify an external-partner REST contract.** Temenos documents outward delivery messages, Finastra documents secure SWIFT connectivity and smart routing, and ACI documents least-cost SLA-driven wire/SWIFT/RTGS routing. Common route selection, security context, acknowledgement and error semantics remain absent.
10. **Product mapping and currency remain material.** No first-party Finastra completion notice for the 2026-06-19 Universal Banking acquisition announcement was located; the current Universal Banking page and Sumsub listing do not resolve ownership or reference currency. The ACI Universal Payments URL again resolved to generic About ACI content. Product-specific Finastra and ACI evidence is therefore explicitly limited rather than silently mapped.
11. **No exact cross-vendor boundary is verified in this batch.** All six boundary rows recommend both vendor-evidence and boundary-definition remediation. This is not a finding that the underlying payment, liquidity, KYC or reconciliation capabilities are absent.
12. **Coverage becomes 108 reviewed / 519 unreviewed / 324 vendor rows.** T2 is 36/46 with 10 remaining; payments-financial-messaging is 7/8 with SEPA & ACH Payment File remaining, and trade-finance-treasury is 0/9. All source catalogue records remain active/proposed and non-admitted; owner decisions remain `not_decided`.

## Key first-party sources

- Temenos Transact APIs (intraday liquidity, payment initiation and inward/outward messages): https://developer.temenos.com/transact-apis (publication date not disclosed; automated read truncated).
- Temenos Know Your Customer guide (Transact KYC workflow and screening APIs): https://developer.temenos.com/article/know-your-customer-kyc (publication date not disclosed).
- Temenos Financial Crime Mitigation APIs (watch-list and payment-message scanning; separate product): https://developer.temenos.com/fcm (publication date not disclosed).
- Temenos Transact Data Hub APIs (Nostro/Vostro Account list): https://developer.temenos.com/transact-data-hub (publication date not disclosed).
- Temenos nostro Account Updated event (adjacent event evidence, not reconciliation): https://developer.temenos.com/events/nostro-account/account-updated (publication date not disclosed).
- Finastra Global PAYplus overview: https://www.finastra.com/payments/solutions/global-payplus (publication date not disclosed; automated read truncated).
- Finastra Global PAYplus solution factsheet (ISO 20022, payment initiation, intraday liquidity and smart routing): https://www.finastra.com/sites/default/files/file/2024-01/resource-finastra-global-playplus.pdf (2024-01; PDF metadata 2024-01-11).
- Finastra Universal Banking overview (mapping/currency limitation only): https://www.finastra.com/universal-banking (publication date not disclosed; automated read truncated).
- Finastra Sumsub application listing (third-party KYC capability): https://www.finastra.com/applications/sumsub (publication date not disclosed; automated read truncated).
- Finastra Fusion Total Screening factsheet: https://www.finastra.com/sites/default/files/documents/2021/06/brochure_fusion-total-screening-sanctions-screening-solution.pdf (2021-06; PDF metadata 2021-06-03).
- Finastra Fusion Cash Management Balance and Transaction Reporting factsheet: https://www.finastra.com/sites/default/files/documents/2018/02/brochure-fusion-cash-management-balance-transaction-reporting.pdf (PDF metadata 2017-10-04).
- Finastra Financial Messaging overview: https://www.finastra.com/payments/solutions/financial-messaging (publication date not disclosed; automated read truncated).
- ACI Payments Monitoring overview: https://www.aciworldwide.com/solutions/payments-monitoring (publication date not disclosed).
- ACI Financial Messaging overview: https://www.aciworldwide.com/solutions/financial-messaging (publication date not disclosed).
- ACI RTGS/wires and cross-border overview: https://www.aciworldwide.com/solutions/aci-high-value-real-time-payments (publication date not disclosed).
- ACI payments reconciliation educational overview (related material only): https://www.aciworldwide.com/payments-reconciliation (publication date not disclosed).
- ACI cross-border payments educational overview (related material only): https://www.aciworldwide.com/cross-border-payment-processing (publication date not disclosed; automated read truncated).
- ACI Universal Payments URL (generic About ACI content; mapping limitation only): https://www.aciworldwide.com/solutions/universal-payments (publication date not disclosed).

## Explicit limitations

- No live vendor tenant, API call, event stream, pacs message, KYC assessment, sanctions decision, statement-reconciliation file or outbound route was tested. All claims are documentary only; no `exact_boundary` claim is made in this batch.
- Temenos, Finastra product-page and ACI pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps are not publication dates. Dated Finastra PDFs do not establish current-release behavior.
- Six primary or mapping pages had truncated automated reads: Temenos Transact APIs; Finastra Universal Banking, Global PAYplus, Sumsub and Financial Messaging; and ACI cross-border educational material. Only located text is used, and no missing schema or operation is inferred.
- Two additional pages were unavailable: the ACI multi-standard payment messaging guide failed retrieval, and the Finastra Cash Management viewpoint URL returned 404. Successful ACI product pages and the Finastra Cash Management PDF were used instead; no claim is inferred from the unavailable pages.
- Finastra and ACI evidence is product-specific. Finastra Universal Banking ownership/reference currency and ACI Universal Payments product mapping remain unconfirmed. Temenos FCM is explicitly treated as a separate product from Transact.
- `capability_only` and `unsupported` record the located evidence and its limits; they do not prove that a vendor capability is absent.
- FX Deal Capture, Guarantee & Avalisation and Treasury Position & Risk Reporting remain unreviewed despite the identified TRF-003 collision. Their substantive review must complete the class-wide assessment in a later batch.
