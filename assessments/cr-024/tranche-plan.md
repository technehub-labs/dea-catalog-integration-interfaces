# CR-024 evidence-review tranche program

## Status and authority

Program plan and tracking artifact for the issue #16 independent evidence review. It does not amend catalogue records, grant admission, or substitute reviewer recommendations for the accountable owner's decision under issue #12. No bulk promotion of `proposed` to `approved` is permitted at any point in this program.

- Interface population baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS source pin: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC source pin: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Method and controlled vocabularies: `evidence-review-methodology.md`
- Per-record assignment and status: `tranche-register.csv` (627 rows, one per interface record)
- Consolidated coverage: `coverage-status.md`

## Tranches

The 627 records are grouped into 10 tranches by business domain. Tranches are executed in order; large tranches (T5, T7) are expected to span multiple batches.

| Tranche | Domain | System classes | Records | Reviewed to date | Remaining |
|---|---|---|---:|---:|---:|
| T1 | Payments & financial messaging | `card-payment-network`, `payment-processing-platform`, `financial-messaging-network` | 49 | 49 | 0 |
| T2 | Core banking | `core-banking-system` | 46 | 46 | 0 |
| T3 | Telecom OSS & BSS | `telecom-operations-support-system-oss`, `telecom-business-support-system-bss` | 51 | 51 | 0 |
| T4 | Mobile core & RAN | `mobile-core-network-epc-5gc`, `radio-access-network-ran` | 42 | 36 | 6 |
| T5 | ERP | `enterprise-resource-planning-erp-system` | 98 | 0 | 98 |
| T6 | Supply chain, logistics & manufacturing | `supply-chain-visibility-platform`, `transportation-management-system-tms`, `warehouse-management-system-wms`, `iot-device-management-platform`, `manufacturing-execution-system-mes` | 56 | 0 | 56 |
| T7 | CRM & digital customer engagement | `customer-relationship-management-crm-system`, `customer-service-ticketing-platform`, `communications-platform-cpaas`, `email-delivery-platform`, `e-commerce-platform` | 93 | 0 | 93 |
| T8 | Health & insurance | `electronic-health-record-ehr-system`, `claims-management-system`, `policy-administration-system` | 48 | 1 | 47 |
| T9 | Cloud, data & platform engineering | `cloud-data-warehouse`, `cloud-infrastructure-platform`, `data-lakehouse-platform`, `event-streaming-platform`, `integration-platform`, `container-orchestration-platform`, `continuous-integration-continuous-delivery-ci-cd-platform`, `infrastructure-as-code-iac-platform` | 71 | 2 | 69 |
| T10 | Workplace, identity & IT operations | `human-capital-management-hcm-system`, `identity-and-access-management-iam-platform`, `employee-portal-platform`, `agent-orchestration-platform`, `issue-tracking-platform`, `it-service-management-itsm-platform`, `workflow-orchestration-platform` | 73 | 3 | 70 |

Reviewed-to-date includes the 29 pilot records, eight Tranche 1 batches, Tranche 2 batches 9-16 (46 core-banking-system records), Tranche 3 batches 17-22 (34 telecom batch records), and Tranche 4 batches 23-28 (six records per batch), reviewed 2026-12-29 through 2026-12-30. Tranche 3 also includes 17 pilots, giving 51/51 reviewed and completing T3.

## Batch execution protocol

Each batch produces, under `assessments/cr-024/`:

1. A vendor-source evidence register, one row per declared vendor/project reference (`vendor-source-evidence-<batch>.csv`), assessing publisher authority, currency, claim coverage and vendor independence per the methodology.
2. An interface-boundary assessment register, one row per interface (`interface-boundary-assessment-<batch>.csv`), covering direction, protocol, contract evidence, boundary identity, corroboration, distinct publisher count and material gaps.
3. A findings document (`<batch>-findings.md`) recording cross-cutting findings, per-record notes and explicit unresolved evidence.
4. Updates to `coverage-status.md` and `tranche-register.csv` (review status values: `reviewed_pilot`, `reviewed_tranche_N`, `not_reviewed`).

Rules:

- Every row cites the immutable baseline pins above; any later baseline must be separately qualified.
- Evidence is assessed against the exact declared vendor/product identifier; composite references never count as an additional independent publisher.
- Unretrievable or unpublished first-party evidence is recorded as `unavailable` with the limitation stated; it is never inferred.
- Recommendations use the controlled vocabulary only and remain separate from owner decisions. No catalogue `lifecycle_status` or `governance.approval_status` value is changed by assessment work.
- Each batch is submitted as a pull request for maintainer review; catalogue CI must remain green.

## Current status

- **T1 (complete):** card-payment-network 8/8, payment-processing-platform 29/29 and financial-messaging-network 12/12 fully reviewed. Remaining in T1: 0.
- **T2 (complete):** 46/46 core-banking-system records reviewed in batches 9-16; 0 remaining. Payments-financial-messaging is complete at 8/8 and trade-finance-treasury is complete at 9/9.
- **T3 (complete):** 51/51 reviewed (17 pilots + 34 batch records). Telecom BSS is 28/28 and telecom OSS is 23/23. No `exact_boundary` claim is verified.
- **T4 (in progress):** 36/42 reviewed. Mobile core is 25/25 and RAN is 11/17. Batch 29 is next with six T4 records: handover mobility optimization neighbor relation, self organizing network anomaly detection, self organizing network cell self configuration, self organizing network coverage capacity optimization, self organizing network energy saving, self organizing network interference mitigation, subject to updated main and green CI. Batches 23-29 cover the 42 T4 records; no batch 30 is authorized.
- **T5-T10:** per-record status in `tranche-register.csv`; other tranches retain the reviewed-to-date counts shown above.
- All owner decisions remain `not_decided`; every shared external-identifier collision, including ERI-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness; ERI-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; HWR-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness; HWR-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; NOK-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; ZTE-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness, requires maintainer/owner review.

