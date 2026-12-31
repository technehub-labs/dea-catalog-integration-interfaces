# CR-024 Tranche 5 batch 36 findings: ERP payroll calculation, reconciliation, tax, recruiting, time and scheduling boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 36: payroll calculation, payroll reconciliation, payroll tax filing, recruitment and applicant tracking, time and attendance, and workforce scheduling.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 13 partial / 5 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Five SAP rows are capability_only for different-product evidence. The other 13 rows are partial with explicit product, channel, UI, country, industry, SKU or process qualifications. No exact_boundary claim is verified.
- S4-HCM-005, OFU-HCM-005 and WD-HCM-005 are each shared by five T5 records: employee self-service portal, leave and accrual administration, payroll accounting interface, payroll tax filing and workforce scheduling. Identifiers were not rewritten and maintainer/owner review remains required.
- 39 unavailable, truncated, loading-only, secondary or otherwise excluded reads do not support claim text. The 16 selected complete first-party reads passed 49 normalized exact-phrase checks. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Payroll Calculation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-payroll-calculation`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP HCM provider to internal-application consumer; located gross-up, payroll-engine and on-cycle calculation evidence does not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Execute payroll calculation run; Post gross-to-net payroll results to accounting.
- Protocol and contract: SAP describes a SuccessFactors gross-up lookup and CSV upload. Oracle describes gross-to-net payroll processing. Workday describes recurring, continuous and batch payroll calculations. No common batch-file contract is established. No common Payroll-run, employee, gross-to-net, tax, reconciliation, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. 
- Boundary identity: Oracle and Workday locate scoped payroll-calculation capability. SAP locates a SuccessFactors compensation workaround only. None verifies one generic declared internal-application file-transfer batch identity.
- Corroboration: Oracle and Workday are partial with product and process qualifications. SAP is capability_only because the read addresses SuccessFactors Compensation rather than the declared SAP S/4HANA payroll-calculation boundary.
- Material gaps: Payroll-run, employee, gross-to-net, tax, reconciliation, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-002**: `capability_only`. SAP community material describes displaying gross salary in SuccessFactors Compensation, using a custom MDF net-to-gross lookup table and business rule, uploading a CSV lookup file, and notes that payroll systems use gross salary in calculation.
    - Limit: Named SAP SuccessFactors community material evidence is qualified against the generic declared system. The workaround is SuccessFactors Compensation and document-generation specific, not an SAP S/4HANA payroll calculation run or declared batch-file interface. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Successfactors Gross Up solution: https://community.sap.com/t5/human-capital-management-blog-posts-by-members/sap-successfactors-gross-up-solution/ba-p/13576446

  - **Oracle / OFU-HCM-002**: `partial`. Oracle describes a cloud-native payroll engine connecting HCM and ERP, applying payroll rules, calculating gross-to-net pay, generating payments, payslips and reports, and supporting configurable payroll flows and exception-based processing.
    - Limit: Named Oracle Payroll product material evidence is qualified against the generic declared system. Product-level evidence does not establish the declared file-transfer batch direction, external file schema, manifest or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **Workday / WD-HCM-002**: `partial`. Workday describes on-cycle payroll calculation on a recurring cycle, recalculation, continuous calculation, full and smart calculations, scheduled batch calculations, and review of calculated payroll and accounting results.
    - Limit: Named Workday Administrator Guide payroll material evidence is qualified against the generic declared system. The evidence describes internal payroll processing and scheduling rather than the declared file-transfer batch interface or common gross-to-net file contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Setup Considerations: On-Cycle Payroll Processing: https://doc.workday.com/admin-guide/en-us/payroll/payroll-processing/process-payroll/yrh1557269177666.html

### Payroll Reconciliation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-payroll-reconciliation`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal ERP HCM provider to internal-analyst consumer; located retroactive-accounting, reconciliation and reallocation evidence does not verify one declared file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Run payroll reconciliation and retroactive accounting.
- Protocol and contract: SAP describes HCM payroll retroactive accounting. Oracle describes validation, reconciliation and retroactive pay handling. Workday describes pay-accounting reallocation across payroll results. No common analyst batch-file contract is established. No common Payroll-run, employee, gross-to-net, tax, reconciliation, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. 
- Boundary identity: Oracle and Workday locate scoped reconciliation capability. SAP locates an HCM payroll schema example only. None verifies one generic declared internal-analyst file-transfer batch identity.
- Corroboration: Oracle and Workday are partial with product and process qualifications. SAP is capability_only because the complete read addresses HCM payroll retroactive accounting rather than the declared SAP S/4HANA analyst file boundary.
- Material gaps: Payroll-run, employee, gross-to-net, tax, reconciliation, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-009**: `capability_only`. SAP community material explains retroactive accounting in HCM payroll for past master-data changes and processing more than one payroll period, including payroll schema and personnel-calculation-rule handling and retro differences.
    - Limit: Named SAP HCM payroll community material evidence is qualified against the generic declared system. The schema and PCR example does not establish an SAP S/4HANA reconciliation file, analyst delivery contract or common reconciliation schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Retroactive Accounting functionality in HCM payroll PART-II: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/retroactive-accounting-functionality-in-hcm-payroll-part-ii/ba-p/13523244

  - **Oracle / OFU-HCM-009**: `partial`. Oracle describes payroll validation, issue reconciliation, retroactive pay handling, compliance reporting, reconciliation, audit support, payroll analytics, balance tracking and payroll costing and reporting workflows.
    - Limit: Named Oracle Payroll product material evidence is qualified against the generic declared system. Product-level reconciliation capability does not establish the declared internal-analyst batch-file direction, file layout, manifest or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **Workday / WD-HCM-009**: `partial`. Workday describes pay-accounting reallocations for retroactive costing-allocation changes across multiple payroll results or workers, gross-to-net retro eligibility, reallocation journals and review of updated accounting.
    - Limit: Named Workday Administrator Guide payroll material evidence is qualified against the generic declared system. The evidence concerns accounting reallocation processes rather than a declared analyst batch-file interface or common reconciliation payload. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: About Pay Accounting Reallocation: https://doc.workday.com/admin-guide/en-us/payroll/payroll-and-accounting-results/correct-payroll-accounting-results/pay-accounting-reallocation/about-pay-accounting-reallocation.html

### Payroll Tax Filing

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-payroll-tax-filing`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP HCM provider to internal-application consumer; located tax-form display, partner integration and year-end filing evidence does not verify one declared file-transfer batch direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Files payroll taxes with authorities and agencies.
- Protocol and contract: SAP describes country-specific tax-form services and SuccessFactors display integration. Oracle describes payroll-partner tax filing. Workday describes a preconfigured integration sending annual tax data to a tax-filing provider. No common authority-filing batch-file contract is established. No common Payroll-run, employee, gross-to-net, tax, reconciliation, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. 
- Boundary identity: Oracle and Workday locate scoped tax-filing capability. SAP locates tax-form display integration only. None verifies one generic declared internal-application authority-filing batch identity.
- Corroboration: Oracle and Workday are partial with partner, country and process qualifications. SAP is capability_only because the read concerns SuccessFactors and on-premise tax-form display rather than the declared SAP S/4HANA filing boundary.
- Material gaps: Payroll-run, employee, gross-to-net, tax, reconciliation, batch-file, manifest, transfer and correlation identifiers, file schema, delivery response and common error contract remain unverified. S4-HCM-005, OFU-HCM-005 and WD-HCM-005 are each shared by five T5 records: employee self-service portal, leave and accrual administration, payroll accounting interface, payroll tax filing and workforce scheduling. Identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-005**: `capability_only`. SAP community material describes country-specific year-end tax-form generation, standard WebDynpro and UI5 services, SuccessFactors Employee Central display integration, and printing or downloading tax forms for filing.
    - Limit: Named SAP SuccessFactors and on-premise community material evidence is qualified against the generic declared system. The evidence displays existing forms through Employee Central and on-premise services; it does not establish SAP S/4HANA electronic filing to authorities or the declared batch-file contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Enabling the Country Specific Payroll Tax Form Integration in SuccessFactors Employee Central (i.e, Canada T4, US W-2, India Form -16): https://community.sap.com/t5/human-capital-management-blog-posts-by-members/enabling-the-country-specific-payroll-tax-form-integration-in/ba-p/13339638

  - **Oracle / OFU-HCM-005**: `partial`. Oracle describes connecting payroll partner solutions with Oracle Fusion Cloud HCM for tasks such as tax filing, configurable payroll integrations and connected services including tax filing, payments and compliance reporting.
    - Limit: Named Oracle Payroll product material evidence is qualified against the generic declared system. Partner and product-level evidence does not establish authority-specific file schemas, the declared batch direction, submission receipts or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **Workday / WD-HCM-005**: `partial`. Workday describes mapping earnings and deductions to year-end tax forms, generating and printing US forms, and launching a preconfigured tax-filing integration that sends annual tax data from Workday Payroll to a tax-filing service provider.
    - Limit: Named Workday Administrator Guide US year-end tax material evidence is qualified against the generic declared system. The evidence is US year-end and provider specific and does not establish a generic authority-filing batch-file contract or common receipt and error semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Steps: Set Up, Audit, and Print Year-End Tax Forms (USA): https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html

### Recruitment & Applicant Tracking

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-recruitment-applicant-tracking`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP HCM provider to internal-application consumer; located applicant-status, recruiting-suite and job-requisition evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Execute recruitment requisition and applicant tracking.
- Protocol and contract: SAP describes SuccessFactors applicant-status configuration. Oracle describes requisitions, candidates and hiring automation. Workday describes job requisitions and candidate movement. No common recruiting REST contract is established. No common Employee, candidate, requisition, time, schedule, shift and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: Oracle and Workday locate scoped recruiting capability. SAP locates a SuccessFactors configuration example only. None verifies one generic declared internal-application recruiting REST boundary identity.
- Corroboration: Oracle and Workday are partial with suite and process qualifications. SAP is capability_only because the read addresses SuccessFactors Recruiting rather than the declared SAP S/4HANA boundary.
- Material gaps: Employee, candidate, requisition, time, schedule, shift and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-007**: `capability_only`. SAP community material describes SuccessFactors Recruiting applicant statuses used to track candidate progress, status creation and modification, and adding internal or external candidates to job requisitions.
    - Limit: Named SAP SuccessFactors community material evidence is qualified against the generic declared system. The configuration example does not establish an SAP S/4HANA recruiting REST resource, applicant-tracking payload or common error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP SuccessFactors Recruiting- Applicant status configuration: https://community.sap.com/t5/human-capital-management-blog-posts-by-members/sap-successfactors-recruiting-applicant-status-configuration/ba-p/13510616

  - **Oracle / OFU-HCM-007**: `partial`. Oracle describes Oracle Fusion Cloud Recruiting and Recruiting Booster for candidate experience, talent pools, requisitions and offers, candidate communication, screening, interviews, offers, and automatic conversion of candidates to new hires.
    - Limit: Named Oracle Recruiting product material evidence is qualified against the generic declared system. Suite-level evidence does not establish the declared internal-application REST direction, common requisition and applicant resources, payloads or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Recruiting and Recruiting Booster: https://www.oracle.com/human-capital-management/recruiting/

  - **Workday / WD-HCM-007**: `partial`. Workday describes job requisitions for unfilled positions, moving candidates through the recruiting process, bulk candidate management, candidate-status workspaces, candidate movement tracking, notifications and requisition approval routing.
    - Limit: Named Workday Administrator Guide recruiting material evidence is qualified against the generic declared system. The evidence describes configuration and user processes rather than declared REST resources, common applicant payloads, idempotency or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Setup Considerations: Job Requisitions for Recruiting: https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html

### Time & Attendance

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-time-attendance`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP HCM provider to internal-application consumer; located external-time import, time-card and time-entry evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Record time and attendance data.
- Protocol and contract: SAP describes posting External Time Data to SuccessFactors and an import job. Oracle describes reporting worked time and absences on time cards. Workday describes multiple time-entry methods and batch web services for third-party time collection. No common REST contract is established. No common Employee, candidate, requisition, time, schedule, shift and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: Oracle and Workday locate scoped time capability. SAP locates a SuccessFactors third-party integration only. None verifies one generic declared internal-application time-and-attendance REST boundary identity.
- Corroboration: Oracle and Workday are partial with UI and batch-import qualifications. SAP is capability_only because the read addresses SuccessFactors Time Tracking rather than the declared SAP S/4HANA boundary.
- Material gaps: Employee, candidate, requisition, time, schedule, shift and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-004**: `capability_only`. SAP community material describes integrating third-party systems with SuccessFactors Time Tracking by posting External Time Data, processing an import job, creating employee time-sheet entries, and handling validation errors and admin alerts.
    - Limit: Named SAP SuccessFactors community material evidence is qualified against the generic declared system. The third-party SuccessFactors import flow does not establish an SAP S/4HANA time-and-attendance REST boundary or common request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SuccessFactors Time Tracking Integration Guide: https://community.sap.com/t5/human-capital-management-blog-posts-by-members/successfactors-time-tracking-integration-guide/ba-p/14298943

  - **Oracle / OFU-HCM-004**: `partial`. Oracle describes reporting worked time, managing current and existing time cards, reporting absences, requesting time changes, copying time-card data and printing saved or submitted time cards.
    - Limit: Named Oracle Fusion Cloud Time and Labor material evidence is qualified against the generic declared system. The evidence describes user time-card tasks rather than the declared internal-application REST direction, common time payload or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Using Time and Labor: https://docs.oracle.com/en/cloud/saas/human-resources/fautl/report-time-and-absences-with-time-cards.html

  - **Workday / WD-HCM-004**: `partial`. Workday describes calendar, high-volume, mobile, kiosk and mass time entry, worker check-in and check-out, time-clock history, approval, and web services that import time blocks or clock events from third-party collection systems in batches.
    - Limit: Named Workday Administrator Guide Time Tracking material evidence is qualified against the generic declared system. The evidence includes UI and batch-import channels and does not establish one declared REST request-response contract or common time-entry schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Reference: Time Entry Methods: https://doc.workday.com/admin-guide/en-us/human-capital-management/time-tracking/entering-and-correcting-time/references-entering-and-correcting-time/reference--time-entry-methods.html

### Workforce Scheduling

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-workforce-scheduling`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP HCM provider to internal-application consumer; located resource-planning, scheduling-suite and shift-optimization evidence does not verify one declared REST request-response direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Plans and publishes workforce schedules and shifts.
- Protocol and contract: SAP describes S/4HANA Resource Management and SAP Digital Manufacturing shift planning. Oracle describes workforce scheduling and labor optimization. Workday describes schedule generation, shift assignment and labor optimization. No common scheduling REST contract is established. No common Employee, candidate, requisition, time, schedule, shift and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. 
- Boundary identity: All three publishers locate scoped scheduling capability, but industry resource planning, suite functions and SKU-based optimization do not verify one generic declared internal-application REST boundary identity.
- Corroboration: All three publishers are partial. SAP evidence is manufacturing and consultant-resource specific, Oracle evidence is product-level, and Workday evidence depends on Scheduling and optional Labor Optimization SKUs.
- Material gaps: Employee, candidate, requisition, time, schedule, shift and correlation identifiers, REST resources, request and response schemas, idempotency and common errors remain unverified. S4-HCM-005, OFU-HCM-005 and WD-HCM-005 are each shared by five T5 records: employee self-service portal, leave and accrual administration, payroll accounting interface, payroll tax filing and workforce scheduling. Identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-005**: `partial`. SAP describes SAP S/4HANA Resource Management for consultant scheduling and SAP Digital Manufacturing for demand-based shift planning, resource assignment, shift profiles, capacity evaluation, shift optimization and generated shift schedules integrated with SuccessFactors.
    - Limit: Named SAP S/4HANA, Digital Manufacturing and SuccessFactors community material evidence is qualified against the generic declared system. The evidence is consultant and manufacturing specific and does not establish a generic workforce-scheduling REST resource, common shift payload or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Shift Planning in SAP Digital Manufacturing powered by SAP SuccessFactors: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/shift-planning-in-sap-digital-manufacturing-powered-by-sap-successfactors/ba-p/13562406

  - **Oracle / OFU-HCM-005**: `partial`. Oracle describes Workforce Scheduling and Optimization with rule-based schedule optimization, labor forecasting, shift management, best-fit worker selection, open-shift notifications, worker self-scheduling, shift swapping and scheduling compliance.
    - Limit: Named Oracle Workforce Scheduling product material evidence is qualified against the generic declared system. Product-level evidence does not establish the declared internal-application REST direction, common schedule and shift resources, payloads or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workforce Scheduling: https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

  - **Workday / WD-HCM-005**: `partial`. Workday describes Scheduling SKU schedule creation validated against business rules, regulations, availability, preferences and qualifications, customer-defined shift assignment, shift swapping, and optional Labor Optimization generation of schedules from labor demand.
    - Limit: Named Workday Administrator Guide Scheduling material evidence is qualified against the generic declared system. The evidence is SKU and industry specific and does not establish the declared REST resources, common scheduling payloads, idempotency or errors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Steps: Set Up Workday Scheduling and Labor Optimization: https://doc.workday.com/admin-guide/en-us/human-capital-management/workday-scheduling/scheduling-basics-and-tenant-setup/qpm1621282705940.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/HR_RENEWAL/afce3887f24a4196be61647cf08690e1/71ffdd5321e8424de10000000a174cb4.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faagp/how-payroll-run-results-are-calculated.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/HR_RENEWAL/06adad62b7ec4b3ab95aebce1026bd58/493ec2531bb9b44ce10000000a174cb4.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/23a/faagp/overview-of-retroactive-pay.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fauts/run-the-third-party-tax-filing-interface-for-the-us.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/successfactors-recruiting/setting-up-and-maintaining-sap-successfactors-recruiting/job-requisitions-in-sap-successfactors | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_SUCCESSFACTORS_RECRUITING/8477193265ea4172a1dda118505ca631/f3ab7eaab8024c4c98bf8dedaa5fb60f.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/talent-management/faush/overview-of-using-recruiting.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/api-recruiting-candidates.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/workday-education/en-us/course-manuals/recruiting-for-administrators/prospects-and-candidates.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/successfactors-employee-central/implementing-time-management-in-sap-successfactors/consolidated-time-recording-with-sap-s-4hana | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_SUCCESSFACTORS_WORKFORCE_SCHEDULING/6ce6047f3e2e483da9a92fb9140bef74/16171182cedd4343ad81298bc1afb187.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faiws/index.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/manage-workforce-schedule-edits.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/24a/faipc/retroactive-costing.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fauts/how-do-i-perform-tax-filing-through-third-parties.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/cd/E48434_01/doc.1118/e49591/F1006869AN195D8.htm | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faaus/how-payroll-run-results-are-calculated.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faipc/how-payroll-cost-results-are-calculated.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/24d/faagp/overview-of-retroactive-pay.html | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/22c/faipc/retroactive-costing.html | loading_only | The saved read is loading-only, a navigation shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/24d/falzi/third-party-periodic-tax-filing-extract.html | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/24a/falzi/third-party-tax-filing-interface-for-the-us.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/talent-management/faush/create-a-job-requisition.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/talent-management/faush/add-a-candidate-to-a-job-requisition.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faiws/overview-of-workforce-scheduling.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faiws/manage-workforce-schedules.html | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faiws/shifts-in-workforce-scheduling.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/webfolder/technetwork/tutorials/tutorial/cloud/r13/wn/payroll/releases/22B/22B-payroll-wn.htm | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/webfolder/technetwork/tutorials/tutorial/cloud/r13/wn/recruiting/releases/21D/21D-recruiting-wn.htm | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://www.oracle.com/webfolder/technetwork/tutorials/tutorial/cloud/workforce-scheduling/releases/24A/24A-workforce-scheduling-wn.htm | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/25b/falzi/run-the-third-party-tax-filing-interface-for-the-us.html | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/24a/faaus/payroll-calculation-reports-for-the-us.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/Recruiting__Recruiting_Job_Requisitions.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fauts/how-do-i-perform-tax-filing-through-a-third-party.pdf | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://www.oracle.com/a/ocom/docs/applications/hcm/workforce-scheduling.pdf | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://www.oracle.com/a/ocom/docs/applications/hcm/oracle-recruiting-cloud-ds.pdf | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/op-recruitingjobrequisitions-post.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/talent-management/20c/faush/job-requisitions.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |

## Source appendix

- https://community.sap.com/t5/human-capital-management-blog-posts-by-members/sap-successfactors-gross-up-solution/ba-p/13576446
- https://www.oracle.com/human-capital-management/payroll/
- https://doc.workday.com/admin-guide/en-us/payroll/payroll-processing/process-payroll/yrh1557269177666.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/retroactive-accounting-functionality-in-hcm-payroll-part-ii/ba-p/13523244
- https://doc.workday.com/admin-guide/en-us/payroll/payroll-and-accounting-results/correct-payroll-accounting-results/pay-accounting-reallocation/about-pay-accounting-reallocation.html
- https://community.sap.com/t5/human-capital-management-blog-posts-by-members/enabling-the-country-specific-payroll-tax-form-integration-in/ba-p/13339638
- https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html
- https://community.sap.com/t5/human-capital-management-blog-posts-by-members/sap-successfactors-recruiting-applicant-status-configuration/ba-p/13510616
- https://www.oracle.com/human-capital-management/recruiting/
- https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html
- https://community.sap.com/t5/human-capital-management-blog-posts-by-members/successfactors-time-tracking-integration-guide/ba-p/14298943
- https://docs.oracle.com/en/cloud/saas/human-resources/fautl/report-time-and-absences-with-time-cards.html
- https://doc.workday.com/admin-guide/en-us/human-capital-management/time-tracking/entering-and-correcting-time/references-entering-and-correcting-time/reference--time-entry-methods.html
- https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/shift-planning-in-sap-digital-manufacturing-powered-by-sap-successfactors/ba-p/13562406
- https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/
- https://doc.workday.com/admin-guide/en-us/human-capital-management/workday-scheduling/scheduling-basics-and-tenant-setup/qpm1621282705940.html

## Coverage and handoff

Coverage becomes 236 reviewed / 391 unreviewed / 708 vendor-source rows. T5 is 42/98 reviewed; enterprise-resource-planning-erp-system 42/98. Batch 37 should review the next 6 T5 records (goods receipt, invoice verification, material master data, mrp run, physical inventory, pricing conditions) after updated main and green CI are confirmed. S4-HCM-005, OFU-HCM-005 and WD-HCM-005 remain five-record identifier collisions requiring maintainer/owner review; no identifier was rewritten. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
