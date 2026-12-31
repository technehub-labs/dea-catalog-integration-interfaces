# CR-024 Tranche 5 batch 35 findings: ERP benefits, employee data, self-service, leave, organization and payroll accounting boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 35: benefits enrollment, employee master data, employee self-service portal, leave and accrual administration, organization assignment, and payroll accounting interface.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 16 partial / 2 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- SAP S4-HCM-008 and S4-HCM-005 leave rows are capability_only for different-product evidence. The other 16 rows are partial with explicit product, channel, UI, country, release or process qualifications. No exact_boundary claim is verified.
- S4-HCM-005, OFU-HCM-005 and WD-HCM-005 are each shared by five T5 records: employee self-service portal, leave and accrual administration, payroll accounting interface, payroll tax filing and workforce scheduling. Identifiers were not rewritten and maintainer/owner review remains required.
- 45 unavailable, truncated, loading-only, out-of-scope or otherwise excluded reads do not support claim text. The 20 selected complete first-party reads passed 60 normalized exact-phrase checks. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Benefits Enrollment

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-benefits-enrollment`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP HCM provider to internal-application consumer; located benefits API, open-enrollment and retirement-plan evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Manage benefits enrollment and eligibility.
- Protocol and contract: SAP describes near-real-time API exchange for U.S. Benefits Administration by Benefitfocus. Oracle describes guided and administrator open-enrollment processes. Workday describes retirement-plan enrollment and a bulk-loading web service. No common benefits REST contract is established. No common benefit-plan, eligibility, enrollment-event, employee and coverage identifiers, enrollment request schema, REST resource, response payload, idempotency rule or common error contract is established.
- Boundary identity: Oracle and Workday locate scoped benefits-enrollment capability. SAP locates a different SuccessFactors and Benefitfocus product integration only. None verifies one generic declared internal-application benefits boundary identity.
- Corroboration: Oracle and Workday are partial with process and retirement-plan qualifications. SAP is capability_only because the complete read addresses SAP SuccessFactors U.S. Benefits Administration by Benefitfocus rather than the declared SAP S/4HANA boundary.
- Material gaps: Eligibility semantics, plan and enrollment correlation, REST resources, payloads, idempotency, delivery responses and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-008**: `capability_only`. SAP describes preconfigured API integration for SAP U.S. Benefits Administration by Benefitfocus, near-real-time data transfer between Benefitfocus and SAP SuccessFactors, automated machine-to-machine exchange, and deduction-selection changes reflected within minutes.
    - Limit: Named SAP SuccessFactors and Benefitfocus community material evidence is qualified against the generic declared system. The evidence is U.S., Benefitfocus and SuccessFactors specific and does not establish an SAP S/4HANA benefits-enrollment REST resource or common contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP SuccessFactors U.S. Benefits Administration by Benefitfocus API integration: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/improve-your-benefits-data-exchange-with-an-api-approach/ba-p/13504430

  - **Oracle / OFU-HCM-008**: `partial`. Oracle describes a three-phase open-enrollment process, plan enrollment and coverage changes, eligibility activities, self-service guided elections, administrator-entered elections, enrollment verification and issue investigation.
    - Limit: Named Oracle Fusion Cloud HCM Benefits material evidence is qualified against the generic declared system. The evidence describes UI and administrator processes rather than the declared internal-application REST direction, common enrollment payload or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Using Benefits open enrollment overview: https://docs.oracle.com/en/cloud/saas/human-resources/facmb/overview-of-benefits-open-enrollment.html

  - **Workday / WD-HCM-008**: `partial`. Workday describes employee retirement-savings-plan enrollment, contribution allocation, open-enrollment and benefit-election events, and an Enroll in Retirement Savings Plans web service for bulk-loading multiple enrollment events.
    - Limit: Named Workday Administrator Guide material evidence is qualified against the generic declared system. The evidence is retirement-savings-plan specific and does not establish a generic benefits REST resource, eligibility model, common payload or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday Enroll Employees in Retirement Savings Plans: https://doc.workday.com/admin-guide/en-us/human-capital-management/benefits/set-up-employee-benefit-plans/dan1370797537772.html

### Employee Master Data

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-employee-master-data`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP HCM provider to internal-application consumer; located workforce APIs, worker loading and a current-worker GET example do not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Maintain employee master data records; Maintain wage types and valuation.
- Protocol and contract: SAP describes OData and SOAP workforce-replication services and employee mini-master loading. Oracle describes HCM Data Loader worker objects. Workday demonstrates a JSON GET request for the current worker. No common employee-master REST contract is established. No common worker, person, assignment, wage-type, valuation and validity identifiers, employee-master request schema, REST resource, response payload, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate employee or worker data capability, but SAP replication and import channels, Oracle file loading and a Workday current-worker example do not verify one generic declared internal-application boundary identity.
- Corroboration: All three publishers are partial. SAP evidence includes SOAP, SFTP and replication qualifications, Oracle evidence is file-loading based, and the Workday example reads only the viewing worker rather than maintaining the full declared dataset.
- Material gaps: Employee and wage-type semantics, valuation coverage, worker and assignment correlation, REST resources, payloads, idempotency, responses and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-001**: `partial`. SAP describes employee mini-master loading through SuccessFactors replication, CSV import and a public API. Its Human Resources API page lists OData and SOAP services, Replicate Basic Master Data for Workforce from External HR Systems, and WorkforcePersonMasterData.
    - Limit: Named SAP S/4HANA Cloud community and API material evidence is qualified against the generic declared system. The evidence includes replication, CSV, SFTP and SOAP channels and does not establish one declared REST request-response contract, wage-type valuation coverage or common error semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP employee mini-master maintenance and Human Resources APIs: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-employee-master-data-can-be-maintained-in-sap-s-4hana-cloud/ba-p/12857972; https://help.sap.com/docs/SAP_S4HANA_CLOUD/2de44e75f40842ca93e4b9195b1e5234/892084e83dec44cd88a6706d1804b1ff.html

  - **Oracle / OFU-HCM-001**: `partial`. Oracle describes the Worker object as including name, address and picture plus assignment, work relationship, contract, global transfer, tax reporting unit, working hours, and seniority details, with considerations for loading workers using HCM Data Loader.
    - Limit: Named Oracle Fusion Cloud HCM Data Loader material evidence is qualified against the generic declared system. File-based worker loading does not verify the declared REST direction or a common employee-master and wage-type valuation contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle HCM Data Loading Business Objects: https://docs.oracle.com/en/cloud/saas/human-resources/fahbo/overview-of-loading-workers.html

  - **Workday / WD-HCM-001**: `partial`. Workday demonstrates an orchestration step that sends a GET request to /common/v1/workers/me, returns the worker viewing the card, and uses JSON response data for manager status, full name and Workday ID values.
    - Limit: Named Workday Developer documentation evidence is qualified against the generic declared system. The example retrieves only the current viewing worker and creates display values, not employee master records. It does not establish the declared maintenance direction, wage types, valuation or common contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday Example: Get And Create Workday Employee Data: https://developer.workday.com/doc/mxj1630014392721.md

### Employee Self-Service Portal

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-employee-self-service-portal`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Internal ERP HCM provider to external-customer consumer; located My Paystubs OData integration and self-service UI evidence does not verify one declared external-customer REST request-response direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Serves employee self-service transactions and requests.
- Protocol and contract: SAP describes My Paystubs deployment, Cloud Connector tunnels and OData access. Oracle describes Redwood self-service pages for UK pensions and new-starter declarations. Workday describes a configurable ESS Time Management Hub. No common portal REST contract is established. No common employee, portal-session, self-service-request, payslip, pension, time-entry and correlation identifiers, request schema, REST resource, response payload, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate self-service capability, but backend UI integration, country-specific Redwood pages and a time-management hub do not verify one generic declared external-customer REST boundary identity.
- Corroboration: All three publishers are partial. SAP evidence is UI and tunnel specific, Oracle evidence is UK pensions and new-starter specific, and Workday evidence requires applicable time-tracking, scheduling or absence SKUs.
- Material gaps: Portal identity and session semantics, external-customer authorization, transaction coverage, REST resources, payloads, idempotency, responses and common errors remain unverified. S4-HCM-005, OFU-HCM-005 and WD-HCM-005 are each shared by five T5 records: employee self-service portal, leave and accrual administration, payroll accounting interface, payroll tax filing and workforce scheduling. Identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-005**: `partial`. SAP describes deploying Fiori app My Paystubs, establishing Cloud Integration and Cloud Connector tunnel connectivity, configuring destinations, and business-user authorization to call the My Paystubs OData service on SAP ERP On-Premise.
    - Limit: Named SAP SuccessFactors integration to SAP Business Suite material evidence is qualified against the generic declared system. The evidence concerns SAP ERP On-Premise UI integration and tunnels rather than the generic declared SAP S/4HANA external-customer REST portal contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Enabling Fiori App My Paystubs in SAP Cloud Integration: https://help.sap.com/docs/successfactors-employee-central-integration-to-business-suite/integrating-sap-erp-user-interface-with-sap-successfactors-employee-central/enabling-sap-fiori-app-my-paystubs-in-sap-cloud-integration

  - **Oracle / OFU-HCM-005**: `partial`. Oracle provides a playbook for Redwood employee self-service pages, covering UK pensions enrolment and new-starter declaration, profile-option configuration, employee tasks and submission behavior.
    - Limit: Named Oracle Fusion Cloud Human Resources UK playbook evidence is qualified against the generic declared system. The evidence is UK, pensions and new-starter specific and describes UI configuration rather than a common external-customer REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Configure Employee Self-Service Pages in Redwood for the United Kingdom: https://docs.oracle.com/en/cloud/saas/human-resources/fasuk/how-do-i-configure-employee-self-service-pages-in-redwood-for-the-united-kingdom.pdf

  - **Workday / WD-HCM-005**: `partial`. Workday describes a customizable Time Management Hub giving self-service workers a single point of access to time-management tasks and reports, with configurable announcements, labels, reports, dashboards, tasks and navigation.
    - Limit: Named Workday Administrator Guide material evidence is qualified against the generic declared system. The hub is time-management specific, requires an applicable SKU and does not establish the declared external-customer REST resource model or common contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday Steps: Set Up Employee Self-Service Time Management Hub: https://doc.workday.com/admin-guide/en-us/human-capital-management/time-tracking/time-management-hub/steps-set-up-employee-self-service-ess-time-manage.html

### Leave & Accrual Administration

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-leave-accrual-administration`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP HCM provider to internal-application consumer; located accrual rules, absence administration and balance processes do not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Administer leave requests and accrual balances.
- Protocol and contract: SAP describes SuccessFactors time-type accrual-proration rules. Oracle describes absence recording, enrollment, entitlement and balance processes. Workday describes pausing annual accruals for absent workers. No common leave REST contract is established. No common employee, absence, leave-type, accrual-plan, balance-period, entitlement and correlation identifiers, request schema, REST resource, response payload, idempotency rule or common error contract is established.
- Boundary identity: Oracle and Workday locate scoped leave and accrual capability. SAP locates a SuccessFactors rule example only. None verifies one generic declared internal-application leave boundary identity.
- Corroboration: Oracle and Workday are partial with UI, batch-process and absence-specific qualifications. SAP is capability_only because the complete read addresses SAP SuccessFactors Time Tracking rules rather than the declared SAP S/4HANA boundary.
- Material gaps: Leave-request and accrual semantics, plan and balance correlation, REST resources, payloads, idempotency, responses and common errors remain unverified. S4-HCM-005, OFU-HCM-005 and WD-HCM-005 are each shared by five T5 records: employee self-service portal, leave and accrual administration, payroll accounting interface, payroll tax filing and workforce scheduling. Identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-005**: `capability_only`. SAP community material describes recalculating annual leave accruals for different leave types, prorating balances when limits are crossed, and a SuccessFactors Time Tracking rule approach using absence quantities and time-type limits.
    - Limit: Named SAP SuccessFactors community material evidence is qualified against the generic declared system. The example is a SuccessFactors rule technique, not an SAP S/4HANA leave-administration API, and establishes no declared REST resource or common contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP SuccessFactors annual leave accrual recalculation rules: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/tips-and-tricks-best-practice-annual-leave-accrual-recalculation-based-on/ba-p/13730713

  - **Oracle / OFU-HCM-005**: `partial`. Oracle describes scheduling and recording absences, reviewing entitlements and balances, calculating accruals, adjusting plan balances, enrolling workers, and Calculate Accruals and Balances processing for active enrollments.
    - Limit: Named Oracle Fusion Cloud HCM Absence Management material evidence is qualified against the generic declared system. The evidence describes user tasks and background processes rather than the declared internal-application REST direction, common payload or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Overview of Using Absence Management: https://docs.oracle.com/en/cloud/saas/human-resources/fauam/overview-of-using-absence-management.html

  - **Workday / WD-HCM-005**: `partial`. Workday describes delaying annual time-off accruals for absent workers, processing accrual when workers return, and using the Accrual Date Paused if Worker is Absent calculation as an accrual-frequency override.
    - Limit: Named Workday Administrator Guide material evidence is qualified against the generic declared system. The evidence is annual-accrual and absence specific and does not establish leave-request REST resources, common balance payloads or error semantics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday FAQ: Pause Annual Time Off Accruals for Absent Workers: https://doc.workday.com/admin-guide/en-us/human-capital-management/absence/time-off/set-up-accruals-period-schedules-and-balances/srm1613492463730.html

### Organization Assignment

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-organization-assignment`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Internal ERP HCM provider to internal-application consumer; located organizational replication and assignment-maintenance evidence does not verify one declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Perform organizational assignment and reassignment.
- Protocol and contract: SAP describes employee and organizational-data replication to S/4HANA Cloud. Oracle describes worker assignments and assignment numbers. Workday describes changing worker and position organization assignments. No common assignment REST contract is established. No common worker, position, organization, assignment, reassignment-effective-date and correlation identifiers, request schema, REST resource, response payload, idempotency rule or common error contract is established.
- Boundary identity: All three publishers locate organization-assignment capability, but middleware replication, HR UI actions and business-process configuration do not verify one generic declared internal-application REST boundary identity.
- Corroboration: All three publishers are partial. SAP evidence is replication and middleware specific, Oracle evidence is UI and assignment-model based, and Workday evidence depends on configured organization types and business-process security.
- Material gaps: Assignment and reassignment semantics, effective dating, worker and organization correlation, REST resources, payloads, idempotency, responses and common errors remain unverified. The three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-006**: `partial`. SAP describes replicating employees, contingent workers and organizational data between SuccessFactors Employee Central and S/4HANA Cloud, including division, department and position data and replication-monitor status.
    - Limit: Named SAP S/4HANA Cloud integration community material evidence is qualified against the generic declared system. The evidence uses SAP Cloud Platform Integration and replication monitors rather than the declared REST direction and does not establish a common reassignment contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP S/4HANA Cloud integration with SuccessFactors Employee Central: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-cloud-integration-sap-successfactors-employee-central/ba-p/13386241

  - **Oracle / OFU-HCM-006**: `partial`. Oracle describes assignments covering job, position, pay, compensation, managers, working hours and location, HR and line-manager maintenance, primary assignments, assignment numbers and assignment status.
    - Limit: Named Oracle Fusion Cloud Global Human Resources material evidence is qualified against the generic declared system. The evidence describes UI maintenance and the assignment model rather than the declared REST request-response direction or common reassignment payload. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Global Human Resources assignments: https://docs.oracle.com/en/cloud/saas/human-resources/fawhr/assignments.html

  - **Workday / WD-HCM-006**: `partial`. Workday describes changing organization assignments for an individual worker or position, including business unit, company, cost center, custom staffing organization, fund, grant, program and region assignments.
    - Limit: Named Workday Administrator Guide material evidence is qualified against the generic declared system. The evidence is business-process and configuration based and does not establish the declared REST resources, common payload, idempotency or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday Steps: Change Organization Assignments for Worker: https://doc.workday.com/admin-guide/en-us/human-capital-management/staffing/organization-assignments/dan1370797385492.html

### Payroll Accounting Interface

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-human-capital-management-payroll-accounting-interface`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Internal ERP HCM provider to internal-application consumer; located payroll journal and accounting processes do not verify one declared file-transfer batch direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Enterprise Resource Planning (ERP) System: Posts gross-to-net payroll results to accounting.
- Protocol and contract: SAP describes payroll posting documents as journal entries through web services. Oracle describes transferring payroll costing results to Subledger Accounting and General Ledger. Workday describes generating payroll accounting entries during payroll processing. No common batch-file contract is established. No common payroll-run, costing-result, journal, ledger, accounting-period and correlation identifiers, batch-file schema, manifest, transfer protocol, posting response or common error contract is established.
- Boundary identity: All three publishers locate payroll-accounting capability, but web-service journal posting, subledger processes and automatic accounting-entry generation do not verify one generic declared internal-application file-transfer batch identity.
- Corroboration: All three publishers are partial. SAP evidence is SOAP and third-party specific, Oracle evidence is process based, and Workday evidence describes automatic entries rather than a declared batch-file interface.
- Material gaps: Gross-to-net correlation, accounting semantics, batch schemas, manifests, file transfer, posting responses and common errors remain unverified. S4-HCM-005, OFU-HCM-005 and WD-HCM-005 are each shared by five T5 records: employee self-service portal, leave and accrual administration, payroll accounting interface, payroll tax filing and workforce scheduling. Identifiers were not rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-HCM-005**: `partial`. SAP describes transferring payroll results from a third-party provider as posting documents and journal entries through web services, including a JournalEntryBulkCreateRequest example with payroll-posting header and account-assignment data.
    - Limit: Named SAP S/4HANA Cloud community material evidence is qualified against the generic declared system. The example is third-party and SOAP specific and does not establish the declared file-transfer batch direction, common gross-to-net schema or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP S/4HANA Cloud integration with a third-party payroll provider: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-integrate-sap-s-4hana-cloud-with-third-party-payroll-provider/ba-p/13368965

  - **Oracle / OFU-HCM-005**: `partial`. Oracle describes transferring payroll-run and payment costing results to Subledger Accounting, creating and reviewing draft journal entries, and creating, transferring and posting final journal entries to General Ledger.
    - Limit: Named Oracle Fusion Cloud Global Payroll Costing material evidence is qualified against the generic declared system. The evidence describes accounting processes rather than the declared file-transfer batch interface, common payload or posting-error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Distribute Payroll Accounting: https://docs.oracle.com/en/cloud/saas/human-resources/faipc/distribute-payroll-accounting.html

  - **Workday / WD-HCM-005**: `partial`. Workday describes account sets, posting rules and ledger types for payroll accounting, generating payroll accounting entries, automatically generating entries for on-cycle and off-cycle payroll results, and reviewing accounting results.
    - Limit: Named Workday Administrator Guide payroll material evidence is qualified against the generic declared system. Automatic accounting-entry generation and setup do not establish the declared file-transfer batch direction, external manifest, common gross-to-net schema or error contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Workday payroll accounting setup and payroll processing: https://doc.workday.com/admin-guide/en-us/payroll/payroll-accounting-setup/dan1370796935174.html; https://doc.workday.com/admin-guide/en-us/payroll/payroll-processing/process-payroll/dan1370796934594.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/successfactors-platform/sap-successfactors-api-reference-guide-odata-v2/benefitenrollment | loading_only | The saved read is loading-only, a JavaScript shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/api-benefit-enrollments.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://developer.workday.com/documentation/GUID-85e778b0-46ee-4156-95ad-2e523efc8e42-enHYPHENus/EnrollmentsRESTAPI | loading_only | The saved read is loading-only, a JavaScript shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/2de44e75f40842ca93e4b9195b1e5234/6233d1cf001a4f95a714c578b550d6d9.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/api-employees.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://developer.workday.com/documentation/mxj1630014392721/ExampleGetAndCreateWorkdayEmployeeData | loading_only | The saved read is loading-only, a JavaScript shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://developer.workday.com/llms.txt | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/op-benefitenrollments-enrollmentresultid-get.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/op-emps-get.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-import-employee-master-data-to-s-4hana-cloud-part-ii/ba-p/13379124 | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://help.sap.com/doc/41f647740269483eb9fde876244273a0/2605/en-US/SF_EC_ERP_UI_Int_ECS4HCM_en-US.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/admin-guide/en-us/human-capital-management/time-tracking/time-management-hub/reference-employee-self-service-ess-time-management-hub.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/op-absences-get.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/workday-education/en-us/course-manuals/absence-for-administrators/absence-management-administration.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/doc/b2bfe840544e4edcb2875accbcf39f57/2611/en-US/SF_EC_S4_EE_Data_Org_Assignm_HCI_en-US.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/op-emps-empsuniqid-child-assignments-assignmentsuniqid-patch.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://community.workday.com/sites/default/files/file-hosting/productionapi/Staffing/v15/Assign_Organization.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/6b39bd1d0e5e4099a5b65d835c29c696/5792333ddf3c47eaad4314b071dfd684.html | loading_only | The saved read is loading-only, a JavaScript shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/farws/op-payrolldefinitionslov-get.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://developer.workday.com/doc/GUID-26ab7e0b-5b02-47a5-a924-ce370a17d209.md | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/facmb/how-you-enroll-in-benefits.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fahdl/hcm-data-loader-data-and-zip-files.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/24d/fabca/create-absence-records.html | loading_only | The saved read contains navigation and an older-release notice but no readable absence-topic body. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/admin-guide/en-us/human-capital-management/benefits/enrollment-events-and-rules/dan1370797380474.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/admin-guide/en-us/human-capital-management/absence/time-off/set-up-time-off/dan1370797346658.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/sap-hcm-for-sap-s-4hana-2025/ba-p/14181762 | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/configuring-the-sap-successfactors-employee-master-data-and-organizational/bc-p/13430830 | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/successfactors-employee-central-integration-to-business-suite/replicating-employee-master-data-and-organizational-assignments-from-employee-central-to-sap-erp-hcm/replication-process-for-employee-master-data-and-organizational-assignments | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/successfactors-employee-central-integration-to-business-suite/replicating-employee-master-data-and-organizational-assignments-from-employee-central-to-sap-s-4hana-on-premise/introduction-to-employee-master-data-and-organizational-assignment-replication | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fahbo/guidelines-for-preparing-to-load-workers.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/facmb/set-up-and-process-an-open-enrollment-period.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://doc.workday.com/admin-guide/en-us/human-capital-management/absence/time-off/set-up-time-off/fec1580088837938.html | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fawhr/work-relationships.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fawhr/worker-types.html | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/faihm/hcm-data-loader.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fauam/using-absence-management.pdf | truncated | The saved read contains a truncation marker and is incomplete. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/20b/faiam/absence-processes.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://help.sap.com/docs/SAP_SUCCESSFACTORS_EMPLOYEE_CENTRAL_INTEGRATION_TO_SAP_BUSINESS_SUITE/df910a8580634dfcab67ed895f4264f6/a2593a81817c4bbeb2eecacb5f78e5e3.html | loading_only | The saved read is loading-only, a JavaScript shell or lacks a readable document body. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/25c/tutorial-hdl-create-new-hires/index.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fauam/options-for-the-calculate-accruals-and-balances-process.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fauam/how-can-i-calculate-accrual-balances-of-workers.html | unavailable_or_unusable | The saved read is blocked, empty, rejected or otherwise unusable. It supports no claim and no capability absence is inferred. |
| https://docs.oracle.com/en/cloud/saas/human-resources/fauam/absence-administration-tasks.html | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |
| https://developer.workday.com/doc/GUID-85e778b0-46ee-4156-95ad-2e523efc8e42-enHYPHENus.md | out_of_scope | The complete read concerns learning-course enrollments, not employee benefits enrollment. It supports no claim for this row and no capability absence is inferred. |
| https://developer.workday.com/documentation/GUID-85e778b0-46ee-4156-95ad-2e523efc8e42-enHYPHENus.md | out_of_scope | The complete read concerns learning-course enrollments, not employee benefits enrollment. It supports no claim for this row and no capability absence is inferred. |
| https://developer.workday.com/documentation/mxj1630014392721.md | not_selected | The saved full read is redundant, adjacent or unnecessary for the final claim set. It supports no claim in this batch and no capability absence is inferred. |

## Source appendix

- https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/improve-your-benefits-data-exchange-with-an-api-approach/ba-p/13504430
- https://docs.oracle.com/en/cloud/saas/human-resources/facmb/overview-of-benefits-open-enrollment.html
- https://doc.workday.com/admin-guide/en-us/human-capital-management/benefits/set-up-employee-benefit-plans/dan1370797537772.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-employee-master-data-can-be-maintained-in-sap-s-4hana-cloud/ba-p/12857972
- https://help.sap.com/docs/SAP_S4HANA_CLOUD/2de44e75f40842ca93e4b9195b1e5234/892084e83dec44cd88a6706d1804b1ff.html
- https://docs.oracle.com/en/cloud/saas/human-resources/fahbo/overview-of-loading-workers.html
- https://developer.workday.com/doc/mxj1630014392721.md
- https://help.sap.com/docs/successfactors-employee-central-integration-to-business-suite/integrating-sap-erp-user-interface-with-sap-successfactors-employee-central/enabling-sap-fiori-app-my-paystubs-in-sap-cloud-integration
- https://docs.oracle.com/en/cloud/saas/human-resources/fasuk/how-do-i-configure-employee-self-service-pages-in-redwood-for-the-united-kingdom.pdf
- https://doc.workday.com/admin-guide/en-us/human-capital-management/time-tracking/time-management-hub/steps-set-up-employee-self-service-ess-time-manage.html
- https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/tips-and-tricks-best-practice-annual-leave-accrual-recalculation-based-on/ba-p/13730713
- https://docs.oracle.com/en/cloud/saas/human-resources/fauam/overview-of-using-absence-management.html
- https://doc.workday.com/admin-guide/en-us/human-capital-management/absence/time-off/set-up-accruals-period-schedules-and-balances/srm1613492463730.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-s-4hana-cloud-integration-sap-successfactors-employee-central/ba-p/13386241
- https://docs.oracle.com/en/cloud/saas/human-resources/fawhr/assignments.html
- https://doc.workday.com/admin-guide/en-us/human-capital-management/staffing/organization-assignments/dan1370797385492.html
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-integrate-sap-s-4hana-cloud-with-third-party-payroll-provider/ba-p/13368965
- https://docs.oracle.com/en/cloud/saas/human-resources/faipc/distribute-payroll-accounting.html
- https://doc.workday.com/admin-guide/en-us/payroll/payroll-accounting-setup/dan1370796935174.html
- https://doc.workday.com/admin-guide/en-us/payroll/payroll-processing/process-payroll/dan1370796934594.html

## Coverage and handoff

Coverage becomes 230 reviewed / 397 unreviewed / 690 vendor-source rows. T5 is 36/98 reviewed; enterprise-resource-planning-erp-system 36/98. Batch 36 should review the next 6 T5 records (payroll calculation, payroll reconciliation, payroll tax filing, recruitment and applicant tracking, time and attendance, workforce scheduling) after updated main and green CI are confirmed. S4-HCM-005, OFU-HCM-005 and WD-HCM-005 remain five-record identifier collisions requiring maintainer/owner review; no identifier was rewritten. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
