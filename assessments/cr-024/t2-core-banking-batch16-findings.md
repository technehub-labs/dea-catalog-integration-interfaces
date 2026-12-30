# Tranche 2 batch 16 findings: final core-banking trade finance and treasury records (4 records)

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
| FX Netting & Settlement | file-transfer / batch | rel:if-0110-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Letter of Credit Issuance | rest-api / request-response | rel:if-0112-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Money Market Placement | rest-api / request-response | rel:if-0113-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Treasury End-of-Period Batch | file-transfer / batch | rel:if-0114-exposes | 3 (2 partial; 1 capability-only) | `remediate_vendor_evidence`; `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t2-core-banking-batch16.csv` (12 rows: 8 partial, 4 capability-only, 0 unsupported) and `interface-boundary-assessment-t2-core-banking-batch16.csv` (4 rows).

## Cross-cutting findings

1. **All 12 target identifiers are unique to their intended records.** Independent reads of every pinned core-banking interface confirm 46 interfaces, 138 external-reference rows and 108 unique identifiers. FC/TRF/TT/FIS TRF-001, TRF-004, TRF-005 and TRF-007 each belong only to their intended batch-16 record. Existing collisions outside this batch were not reassessed or rewritten.
2. **FX netting capability does not verify the declared internal-application file.** Oracle documents counterparty FX netting and settlement through a generated Funds Transfer; Temenos documents configurable FX-settlement netting and STP; FIS documents multilateral intercompany netting in a separate Treasury product. Common file direction, deal/matching semantics, schema and acknowledgement remain absent.
3. **Import-LC workflows and APIs do not establish an external-partner REST contract.** Oracle located role-based issuance, validations and web-service calls. Temenos located LC-management catalog text and targeted BCES Create LC POST/amendment excerpts. FIS ACBS/MBP material establishes only product capability. No common import-LC operation, schema or status/amendment contract emerges.
4. **Money-market evidence does not establish one internal placement/taking REST boundary.** Oracle documents placements/borrowings and dealing-room upload; Temenos locates create/amend/delete catalog text and a targeted BCES Create Placement/Taking POST; FIS STCM concerns institutional investor fund submission and its Treasury product covers borrowing and money-market funds. Protocol and lifecycle semantics remain different or missing.
5. **EOD/EOM processing does not verify a common internal-machine file.** Oracle documents scheduler-driven EOD functions, periodic accruals and month-end frequencies. FIS MBP documents EOD/EOM workflows, capitalization and monthly fees/statements, with only an explicit targeted excerpt for Airflow triggering. Temenos Data Hub provides adjacent curated EOD snapshots, not located batch/accrual execution evidence.
6. **Product mapping and source authority remain material.** The FIS MBP benchmark is FIS-authored first-party material, not an FIS-hosted third-party analyst report. FIS Treasury, ACBS, STCM and MBP evidence is not silently mapped to generic FIS Core Banking. Temenos BCES is a pre-packaged solution and Data Hub is a separate product; those mappings remain explicit limitations.
7. **Six primary automated reads were truncated.** Oracle FX, Import LC and AEOD; Temenos Transact APIs and BCES; and the FIS MBP benchmark. Only located text and explicitly identified first-party search excerpts are used. No missing operation, schema or capability is inferred.
8. **No exact cross-vendor boundary is verified in this batch.** The 12 rows comprise 8 partial and 4 capability-only assessments, with no unsupported or exact-boundary row. All four boundary rows recommend both vendor-evidence and boundary-definition remediation. This is not a finding that the underlying capabilities are absent.
9. **T2 is complete.** Coverage becomes 118 reviewed / 509 unreviewed / 354 vendor rows. T2 is 46/46, payments-financial-messaging is 8/8 and trade-finance-treasury is 9/9. T3 telecom OSS & BSS is next with 34 records remaining. All source catalogue records remain active/proposed and non-admitted; owner decisions remain `not_decided`.

## Key first-party sources

- Oracle FLEXCUBE FX module guide: https://docs.oracle.com/cd/E86273_01/html/FX/FX03_Maint.htm (Release 12.4.0.0.0; publication date not disclosed; automated read truncated).
- Temenos Transact Treasury brochure: https://www.temenos.com/wp-content/uploads/2020/03/products-temenos-transact-treasury-brochure-interactive-2020-mar-06.pdf (PDF metadata 2020-03-10; full read).
- FIS Treasury and Risk Solutions overview: https://www.fisglobal.com/-/media/fisglobal/files/pdf/brochure/treasury-and-risk-solutions-overview.pdf (PDF metadata 2016-06-10; full read).
- Oracle FLEXCUBE Import LC Issuance guide: https://docs.oracle.com/cd/E88855_01/html/Import_LC_Issuance/Import%20LC%20Issuance01_Intro.htm (publication date not disclosed; automated read truncated).
- Temenos Transact APIs: https://developer.temenos.com/transact-apis (publication date not disclosed; automated read truncated).
- Temenos Business & Corporate Enterprise Service: https://developer.temenos.com/solutions/business-corporate-enterprise-service (publication date not disclosed; automated read truncated; targeted first-party excerpts only for located operations).
- FIS ACBS Commercial Loan System fact sheet: https://www.fisglobal.com/-/media/fisglobal/files/pdf/tip-sheet/acbs-commercial-loan-system-fact-sheet.pdf (copyright 2019; PDF metadata 2019-07-04; full read).
- Commercial Banking with FIS Modern Banking Platform: https://www.fisglobal.com/-/media/fisglobal/files/pdf/brochure/solution-modern-banking-ux-commercial-fis.pdf (copyright 2020; PDF metadata 2019-12-11; full read).
- Oracle FLEXCUBE Money Market overview: https://docs.oracle.com/cd/E80148_01/html/MM/MM02_Overvw.htm (copyright 2016; publication date not disclosed; full read).
- FIS Short-Term Cash Management: https://www.fisglobal.com/products/fis-short-term-cash-management (publication date not disclosed; full read).
- Oracle FLEXCUBE Automated End of Day guide: https://docs.oracle.com/cd/G60251_01/PDF/Common_Core/CommonCore_AEOD.pdf (Release 14.9.0.0.0, August 2026; PDF metadata 2026-09-09; automated read truncated).
- Temenos Transact Data Hub brochure: https://www.temenos.com/wp-content/uploads/2020/09/temenos-transact-data-hub.pdf (PDF metadata 2020-09-03; full read).
- FIS Modern Banking Platform 25 million account performance benchmark report: https://www.fisglobal.com/-/media/fisglobal/files/pdf/report/modern-banking-platform-25-million-account-performance-benchmark-report.pdf (FIS-authored, copyright 2024; PDF metadata 2024-12-09; automated read truncated).

## Explicit limitations

- No live vendor tenant, API call, file transfer, FX-netting run, LC issuance, money-market contract or EOD/EOM job was tested. All claims are documentary only; no `exact_boundary` claim is made in this batch.
- Pages without an explicit publication/update date are `date_not_disclosed`; retrieval timestamps and copyright notices are not represented as publication dates. Dated documents do not establish current-release behavior for other versions.
- Six primary reads were truncated: Oracle FX, Import LC and AEOD; Temenos Transact APIs and BCES; and the FIS MBP benchmark. Targeted first-party search excerpts are used only for explicitly located claims, especially Temenos BCES operations and the FIS Airflow wording; no missing content is inferred.
- FIS Treasury, ACBS, STCM and MBP evidence is product-specific. Temenos BCES and Data Hub mappings are also qualified. None is silently substituted for the exact declared vendor/product reference.
- `capability_only` records adjacent same-domain evidence and its limits; it does not prove that a vendor capability is absent.
- No core-banking records remain `not_reviewed` after this batch. The next program batch is T3, not another core-banking batch.
