# Tranche 1 batch 7 findings: financial-messaging-network directory, processing, reporting and authorization (6 records)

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
| BIC Directory Interface | rest-api / request-response | rel:if-0349-exposes | 3 (1 partial; 2 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| Duplicate Message Detection Interface | rest-api / request-response | rel:if-0350-exposes | 3 (1 partial; 2 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| ISO 20022 Message Processing Interface | rest-api / request-response | rel:if-0351-exposes | 3 (all partial) | `remediate_boundary_definition` |
| Message Traffic Reporting Interface | file-transfer / batch | rel:if-0353-exposes | 3 (all partial) | `remediate_boundary_definition` |
| Messaging Relationship Authorization Interface | rest-api / request-response | rel:if-0354-exposes | 3 (2 partial; 1 unsupported) | `remediate_vendor_evidence`; `remediate_boundary_definition` |
| MT Customer Credit Transfer Interface | rest-api / request-response | rel:if-0355-exposes | 3 (capability-only) | `remediate_boundary_definition` |

Registers: `vendor-source-evidence-t1-financial-messaging-batch7.csv` (18 rows) and `interface-boundary-assessment-t1-financial-messaging-batch7.csv` (6 rows).

## Cross-cutting findings

1. **No `exact_boundary` claim is verified in this batch.** Accessible evidence supports capabilities or partial boundary aspects, but not a common vendor-neutral contract. SWIFT developer references for SwiftRef, Relationship Management, Swift Messaging and GPI Customer Credit Transfer were located, but full automated reading was blocked; search excerpts are not treated as contract proof.
2. **BIC Directory has only partial SWIFT corroboration.** SwiftRef substantiates BIC data and file/web/real-time API delivery. ACI and Finastra first-party claims are unsupported on reviewed evidence. A secondary Finastra manual mirror mentions SWIFTRef/BIC uploads but is not independent first-party proof and does not establish REST.
3. **Duplicate Message Detection is not a common REST boundary.** SWIFT Alliance Access/Entry 7.0 excerpts describe an internal full-duplicate mechanism across FIN, InterAct and FileAct. ACI fraud/anomaly material is not deduplication evidence, and the dated Finastra brochure describes validation/routing rather than duplicate detection.
4. **ISO 20022 capability is strongly corroborated but channel semantics differ.** SWIFT FINplus uses InterAct store-and-forward with NAK/abort behavior; ACI describes canonical orchestration and separate open-payment APIs; Finastra describes an ISO 20022-native API/microservice hub. None establishes the declared common external-partner REST schema.
5. **Message Traffic Reporting evidence conflicts with the declared file-transfer kind.** SWIFT online Watch analytics, ACI message query/trend analysis and Finastra monitoring/reporting database capabilities do not define a batch file schema, schedule, delivery acknowledgement or reconciliation contract.
6. **Messaging Relationship Authorization needs current product evidence and boundary remediation.** SWIFT RMA is a sender-side FIN filter. ACI evidence is a 2006 Wholesale Payments System announcement, not current Universal Payments proof. Finastra first-party evidence is unsupported; a secondary XML-upload manual does not prove the declared REST boundary.
7. **MT Customer Credit Transfer mixes initiation, migration and confirmation.** SWIFT MT103 training, ACI MT103-to-PACS.008 migration guidance and Finastra MT103 status-confirmation material are capability-only. Payment-status confirmation is not payment initiation, and no common REST contract emerges.
8. All six records remain `active/proposed` and non-admitted. Financial-messaging-network is now 7/12 reviewed including the acknowledgement pilot; five records remain.

## Explicit limitations

- No live vendor tenant, API call, message submission, duplicate test, RMA change or report-file delivery was tested.
- The following SWIFT pages/PDF editions were unavailable for full automated contract review and are recorded as unavailable evidence, not as verified support:
  - SwiftRef API: https://docs.developer.swift.com/docs/api-guides/swiftref-api
  - Relationship Management API: https://docs.developer.swift.com/docs/api-guides/relationship-management-api/relationship-management-api-reference
  - Swift Messaging API: https://docs.developer.swift.com/docs/api-guides/swift-messaging-api/swift-messaging-api-reference
  - GPI Customer Credit Transfer: https://docs.developer.swift.com/docs/api-guides/gpi-apis/gpi-customer-credit-transfer-api-reference
  - Standards MT Category 1, November 2023: https://www2.swift.com/knowledgecentre/rest/v1/publications/us1m_20230720/2.0/us1m_20230720.pdf?logDownload=true
  - Standards MT Category 1, November 2022: https://www2.swift.com/knowledgecentre/rest/v1/publications/us1m_20220722/3.0/us1m_20220722.pdf?logDownload=true
- The secondary Finastra Business Guide mirror at https://manuals.plus/m/c1ebda95f8f9e08a3ee0033c2f7c829dc06a8a2e89662cf353c8c684affc86ac is contextual only. It has no verified current version/date in this review and contributes no independent first-party vendor count.
- ACI Financial Messaging is product-family evidence for the broader Universal Payments reference; exact product/module mapping requires owner/vendor confirmation. Targeted excerpts are used only for the limited claims stated in the register.
- Sources without a disclosed publication or update date are `date_not_disclosed`; retrieval currency is anchored to 2026-12-29. Dated 2006, 2019, 2020, 2022 and 2025 sources are not represented as current behavior.

## Disposition

No source catalogue record was modified. Recommended owner actions are recorded for the issue #12 decision register. The remaining five financial-messaging-network records are network-governance-reporting, sanctions-screening, standards-level-message-validation, store-and-forward-message and transaction-monitoring-exception; they stay `not_reviewed` for the next T1 batch before T2.
