# CR-024 T10 register batch 89 findings: records 193-198 in register order

Review date: 2027-01-02. Scope: T10 register batch 89.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 0 partial / 3 capability_only / 0 contradictory / 15 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Compensation Benchmarking

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-compensation-benchmarking`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Benchmarks compensation against market survey data.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common compensation benchmarking resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. WD-HCH-005 retains 6 global memberships across pinned interfaces; OFU-HCH-005 retains 6 global memberships across pinned interfaces; SFS-HCH-005 retains 6 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-005**: `unsupported`. The complete first-party Workday read was reviewed for Compensation Benchmarking and does not substantiate that scoped capability. Source-scope sentence: "Example: Open a requisition using guided steps that auto-populate job details, compensation, and supervisory organization, cutting setup time from 20 minutes to 5." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Compensation Benchmarking. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setup Considerations: Job Requisitions for Recruiting: https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html

  - **Oracle / OFU-HCH-005**: `unsupported`. The complete first-party Oracle read was reviewed for Compensation Benchmarking and does not substantiate that scoped capability. Source-scope sentence: "For payroll-relevant use cases, Manager Concierge Workspace can help managers act on connected compensation, performance, talent, and absence signals, My Help Workspace can help employees track open requests and find updates related to issues such as pay or HR service questions, and Contract Compliance Workspace can help teams monitor contract terms and policy changes, recommend next steps, and complete reviews, approvals, and updates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Compensation Benchmarking. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **SAP / SFS-HCH-005**: `unsupported`. The complete first-party SAP read was reviewed for Compensation Benchmarking and does not substantiate that scoped capability. Source-scope sentence: "Image 1: Determine rewards eligibility based on data from SAP SuccessFactors Employee Central** And, when it comes time to make pay decisions, compensation planners can view employee data from SAP SuccessFactors Employee Central on the compensation worksheet for more informed planning." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Compensation Benchmarking. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Compensation Package

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-compensation-package`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Create and maintain compensation packages; Run compensation review and merit cycle.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common compensation package resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-010**: `unsupported`. The complete first-party Workday read was reviewed for Compensation Package and does not substantiate that scoped capability. Source-scope sentence: "Example: Open a requisition using guided steps that auto-populate job details, compensation, and supervisory organization, cutting setup time from 20 minutes to 5." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Compensation Package. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setup Considerations: Job Requisitions for Recruiting: https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html

  - **Oracle / OFU-HCH-010**: `unsupported`. The complete first-party Oracle read was reviewed for Compensation Package and does not substantiate that scoped capability. Source-scope sentence: "For payroll-relevant use cases, Manager Concierge Workspace can help managers act on connected compensation, performance, talent, and absence signals, My Help Workspace can help employees track open requests and find updates related to issues such as pay or HR service questions, and Contract Compliance Workspace can help teams monitor contract terms and policy changes, recommend next steps, and complete reviews, approvals, and updates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Compensation Package. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **SAP / SFS-HCH-010**: `unsupported`. The complete first-party SAP read was reviewed for Compensation Package and does not substantiate that scoped capability. Source-scope sentence: "Image 1: Determine rewards eligibility based on data from SAP SuccessFactors Employee Central** And, when it comes time to make pay decisions, compensation planners can view employee data from SAP SuccessFactors Employee Central on the compensation worksheet for more informed planning." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Compensation Package. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Employee Records Administration

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-employee-records-administration`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Maintains employee master records.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common employee records administration resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. WD-HCH-005 retains 6 global memberships across pinned interfaces; OFU-HCH-005 retains 6 global memberships across pinned interfaces; SFS-HCH-005 retains 6 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-005**: `unsupported`. The complete first-party Workday read was reviewed for Employee Records Administration and does not substantiate that scoped capability. Source-scope sentence: "Access the relevant report to view employee wage and tax amounts to ensure that they're correct: * View W-2 Form Data * View US Territory Year End Form Data Security: These domains in the USA Payroll functional area: * *Process: Tax Filing/W-2s (Reports) - USA* * *Process: US Territory Year End Forms (Reports)* * *Reports: Pay Calculation Results for Worker (US Territory Year End Forms)* * Create year-end tax forms using the relevant task: * Create W-2 Forms * Create US Territory Year End Forms Except for U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Employee Records Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Set Up, Audit, and Print Year-End Tax Forms (USA): https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html

  - **Oracle / OFU-HCH-005**: `unsupported`. The complete first-party Oracle read was reviewed for Employee Records Administration and does not substantiate that scoped capability. Source-scope sentence: "This gives organizations a controlled operating model for payroll, where permissions, processing steps, and validation checkpoints help protect sensitive employee information, support appropriate access, and keep payroll administration consistent and auditable." Semantic review: Payroll administration and protection of employee information do not substantiate employee records administration. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Employee Records Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **SAP / SFS-HCH-005**: `unsupported`. The complete first-party SAP read was reviewed for Employee Records Administration and does not substantiate that scoped capability. Source-scope sentence: "Image 1: Determine rewards eligibility based on data from SAP SuccessFactors Employee Central** And, when it comes time to make pay decisions, compensation planners can view employee data from SAP SuccessFactors Employee Central on the compensation worksheet for more informed planning." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Employee Records Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Onboarding & Offboarding Workflow

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-onboarding-offboarding-workflow`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Orchestrates onboarding and offboarding workflows across systems.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common onboarding and offboarding workflow resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. WD-HCH-005 retains 6 global memberships across pinned interfaces; OFU-HCH-005 retains 6 global memberships across pinned interfaces; SFS-HCH-005 retains 6 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-005**: `unsupported`. The complete first-party Workday read was reviewed for Onboarding & Offboarding Workflow and does not substantiate that scoped capability. Source-scope sentence: "These assignments can include a: * Business unit * Company * Cost center * Custom staffing organization * Fund * Gift * Grant * Program * Region * Define the organization types that support staffing in the Maintain Organization Types report." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Onboarding & Offboarding Workflow. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Change Organization Assignments for Worker: https://doc.workday.com/admin-guide/en-us/human-capital-management/staffing/organization-assignments/dan1370797385492.html

  - **Oracle / OFU-HCH-005**: `unsupported`. The complete first-party Oracle read was reviewed for Onboarding & Offboarding Workflow and does not substantiate that scoped capability. Source-scope sentence: "### AI and automation * Yes, Oracle Fusion Cloud Product Lifecycle Management includes built-in AI capabilities that assist with product data management, compliance questions, manufacturer onboarding, workflow policy guidance, component replacement, product comparison, Product 360 context, and design-to-source work." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Onboarding & Offboarding Workflow. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Product Lifecycle Management software | Oracle: https://www.oracle.com/scm/product-lifecycle-management/

  - **SAP / SFS-HCH-005**: `unsupported`. The complete first-party SAP read was reviewed for Onboarding & Offboarding Workflow and does not substantiate that scoped capability. Source-scope sentence: "All community This category Blog Knowledge base Users Managed tags AI Search Enter a search word Turn off suggestions Enter a search word Turn off suggestions Enter a user name or rank Turn off suggestions Enter a search word Turn off suggestions Enter a search word Turn off suggestions cancel Turn on suggestions Showing results for Search instead for Did you mean: Success!" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Onboarding & Offboarding Workflow. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Organization & Position Management

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-organization-position-management`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Maintain organization hierarchy and cost centers; Maintain position control and organization hierarchy; Perform position management and vacancy control.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common organization and position management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-011**: `capability_only`. The saved first-party Workday source states: "Job requisitions for all staffing events in position management organizations or based on condition rules." This substantiates only the named product capability adjacent to Organization & Position Management, not the generic declared system boundary.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Organization & Position Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setup Considerations: Job Requisitions for Recruiting: https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html

  - **Oracle / OFU-HCH-011**: `unsupported`. The complete first-party Oracle read was reviewed for Organization & Position Management and does not substantiate that scoped capability. Source-scope sentence: "It enables you to: • Change the screen layout and analytics to suit your role and objectives • Tailor supplier, organization, resource, geography, and product hierarchies to match your business segments • Add your own custom measures to capture unique data sources • Perform proprietary calculations • Build alternate plans Understand Cross Supply Chain Linkages Predefined worksheets offer familiar spreadsheet-like views, along with specialized tools to review resource utilization, material pegging, and reference data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Organization & Position Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Fusion Cloud Supply Planning: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-supply-planning-cloud-ds.pdf

  - **SAP / SFS-HCH-011**: `unsupported`. The complete first-party SAP read was reviewed for Organization & Position Management and does not substantiate that scoped capability. Source-scope sentence: "All community This category Blog Knowledge base Users Managed tags AI Search Enter a search word Turn off suggestions Enter a search word Turn off suggestions Enter a user name or rank Turn off suggestions Enter a search word Turn off suggestions Enter a search word Turn off suggestions cancel Turn on suggestions Showing results for Search instead for Did you mean: Success!" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Organization & Position Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Payroll Calculation

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-payroll-calculation`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Execute payroll calculation for worker populations; Execute payroll flow calculation and disbursement.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common payroll calculation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unsupported; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-004**: `capability_only`. The saved first-party Workday source states: "If you want updated payroll results continually throughout the pay period, consider enabling the continuous payroll calculation feature: * Access the initiating task from the *Pay Cycle Event* business process." This substantiates only the named product capability adjacent to Payroll Calculation, not the generic declared system boundary.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Payroll Calculation. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Process Payroll: https://doc.workday.com/admin-guide/en-us/payroll/payroll-processing/process-payroll/dan1370796934594.html

  - **Oracle / OFU-HCH-004**: `capability_only`. The saved first-party Oracle source states: "For example, if you submit a QuickPay process for a person, the Transfer to Subledger Accounting process creates journal entries for each costing result generated by the payroll calculation and payment process." This substantiates only the named product capability adjacent to Payroll Calculation, not the generic declared system boundary.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Payroll Calculation. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Administering Global Payroll Costing: https://docs.oracle.com/en/cloud/saas/human-resources/faipc/distribute-payroll-accounting.html

  - **SAP / SFS-HCH-004**: `unsupported`. The complete first-party SAP read was reviewed for Payroll Calculation and does not substantiate that scoped capability. Source-scope sentence: "Once compensation changes have been reviewed and approved, the final pay increases and bonus payouts are automatically updated in SAP SuccessFactors Employee Central to the corresponding pay component for payroll processing." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Payroll Calculation. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html
- https://www.oracle.com/human-capital-management/payroll/
- https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394
- https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html
- https://doc.workday.com/admin-guide/en-us/human-capital-management/staffing/organization-assignments/dan1370797385492.html
- https://www.oracle.com/scm/product-lifecycle-management/
- https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-supply-planning-cloud-ds.pdf
- https://doc.workday.com/admin-guide/en-us/payroll/payroll-processing/process-payroll/dan1370796934594.html
- https://docs.oracle.com/en/cloud/saas/human-resources/faipc/distribute-payroll-accounting.html

## Coverage and handoff

Coverage becomes 546 reviewed / 81 unreviewed / 1638 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 in progress 62/71; T10 in progress 11/73. Batch 90 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
