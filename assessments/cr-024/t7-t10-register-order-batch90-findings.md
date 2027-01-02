# CR-024 T10 register batch 90 findings: records 199-204 in register order

Review date: 2027-01-02. Scope: T10 register batch 90.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 5 capability_only / 0 contradictory / 10 unsupported / 3 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 7 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Payroll Costing Interface

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-payroll-costing-interface`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Transfer payroll costing to ledger.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common payroll costing interface resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. OFU-HCM-008 retains 2 global memberships across pinned interfaces; WD-HCM-008 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-HCM-008**: `capability_only`. The saved first-party Oracle source states: "It also supports payroll costing and reporting workflows that help teams review results, track balances, manage complex pay events more consistently, give leaders clearer visibility into workforce costs, and provide employees with payroll outputs such as payslips and statements of earnings." This substantiates only the named product capability adjacent to Payroll Costing Interface, not the generic declared system boundary.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Payroll Costing Interface. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **Workday / WD-HCM-008**: `capability_only`. The saved first-party Workday source states: "You can use pay accounting reallocations when retroactive costing allocation changes require accounting updates across multiple payroll results or workers." This substantiates only the named product capability adjacent to Payroll Costing Interface, not the generic declared system boundary.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Payroll Costing Interface. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: About Pay Accounting Reallocation: https://doc.workday.com/admin-guide/en-us/payroll/payroll-and-accounting-results/correct-payroll-accounting-results/pay-accounting-reallocation/about-pay-accounting-reallocation.html

  - **SAP / SFS-HCM-008**: `unavailable`. No complete readable correctly scoped first-party source was saved for Payroll Costing Interface; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Payroll Costing Interface. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core

### Payroll Self-Service

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-payroll-self-service`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Serves payslips and pay statements to workers.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common payroll self-service resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. WD-HCH-005 retains 6 global memberships across pinned interfaces; OFU-HCH-005 retains 6 global memberships across pinned interfaces; SFS-HCH-005 retains 6 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-005**: `unsupported`. The complete first-party Workday read was reviewed for Payroll Self-Service and does not substantiate that scoped capability. Source-scope sentence: "Access the relevant report to view employee wage and tax amounts to ensure that they're correct: * View W-2 Form Data * View US Territory Year End Form Data Security: These domains in the USA Payroll functional area: * *Process: Tax Filing/W-2s (Reports) - USA* * *Process: US Territory Year End Forms (Reports)* * *Reports: Pay Calculation Results for Worker (US Territory Year End Forms)* * Create year-end tax forms using the relevant task: * Create W-2 Forms * Create US Territory Year End Forms Except for U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Payroll Self-Service. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Set Up, Audit, and Print Year-End Tax Forms (USA): https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html

  - **Oracle / OFU-HCH-005**: `capability_only`. The saved first-party Oracle source states: "This lets organizations standardize payroll operations where Oracle provides payroll coverage while also connecting to third-party providers and maintaining a more unified payroll experience, reporting model, and employee self-service experience across countries, which is especially valuable when fragmented country-by-country systems make consistency, compliance, and visibility harder to manage." This substantiates only the named product capability adjacent to Payroll Self-Service, not the generic declared system boundary.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Payroll Self-Service. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **SAP / SFS-HCH-005**: `unsupported`. The complete first-party SAP read was reviewed for Payroll Self-Service and does not substantiate that scoped capability. Source-scope sentence: "Once compensation changes have been reviewed and approved, the final pay increases and bonus payouts are automatically updated in SAP SuccessFactors Employee Central to the corresponding pay component for payroll processing." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Payroll Self-Service. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Performance & Goal Management

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-performance-goal-management`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Execute talent review meeting processing; Run performance and talent review calibration; Run performance goal management cycles.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common performance and goal management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. OFU-HCM-006 retains 2 global memberships across pinned interfaces; WD-HCM-006 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-HCM-006**: `unsupported`. The complete first-party Oracle read was reviewed for Performance & Goal Management and does not substantiate that scoped capability. Source-scope sentence: "For payroll-relevant use cases, Manager Concierge Workspace can help managers act on connected compensation, performance, talent, and absence signals, My Help Workspace can help employees track open requests and find updates related to issues such as pay or HR service questions, and Contract Compliance Workspace can help teams monitor contract terms and policy changes, recommend next steps, and complete reviews, approvals, and updates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Performance & Goal Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **Workday / WD-HCM-006**: `unsupported`. The complete first-party Workday read was reviewed for Performance & Goal Management and does not substantiate that scoped capability. Source-scope sentence: "Security: These domains in the USA Payroll functional area: * *Process: Tax Filing/W2s (Reports) - USA* * *Process: US Territory Year End Forms (Reports)* * Identify employees with year-end form errors before a print run: Access the relevant report: * View W-2 Errors * View US Territory Year End Form Errors If desired, use the Error Type field to filter the report to improve performance." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Performance & Goal Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Set Up, Audit, and Print Year-End Tax Forms (USA): https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html

  - **SAP / SFS-HCM-006**: `unavailable`. No complete readable correctly scoped first-party source was saved for Performance & Goal Management; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Performance & Goal Management. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core

### Security Group Provisioning

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-security-group-provisioning`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Provision security group membership.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common security group provisioning resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-012**: `unsupported`. The complete first-party Workday read was reviewed for Security Group Provisioning and does not substantiate that scoped capability. Source-scope sentence: "When using the Configure Optional Fields task for job requisitions and confidential job requisitions, you can set these fields as nonenterable for some or all security groups: * Additional Job Description * Job Description * Job Description Summary Example: You can enable recruiters to edit job descriptions while managers can only view them." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Security Group Provisioning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Setup Considerations: Job Requisitions for Recruiting: https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html

  - **Oracle / OFU-HCH-012**: `unsupported`. The complete first-party Oracle read was reviewed for Security Group Provisioning and does not substantiate that scoped capability. Source-scope sentence: "Request a demo * ### PwC advances finance processes with Oracle Fusion Cloud and AI Read the PwC story * ### Avis Budget Group gains AI-powered automation with Oracle Cloud Read the Avis Budget story * ### Wendy’s serves quality customer and employee experiences with Oracle Read the Wendy's story * ### Heathrow prepares to expand by unifying HR and Finance Read the Heathrow story #### Plan, reason, and execute across project planning and financial control * Simplify planning, budgeting, and forecasting in one connected system with real-time visibility into project progress." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Security Group Provisioning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Fusion Cloud Project Management | Oracle: https://www.oracle.com/erp/project-management/

  - **SAP / SFS-HCH-012**: `unsupported`. The complete first-party SAP read was reviewed for Security Group Provisioning and does not substantiate that scoped capability. Source-scope sentence: "All community This category Blog Knowledge base Users Managed tags AI Search Enter a search word Turn off suggestions Enter a search word Turn off suggestions Enter a user name or rank Turn off suggestions Enter a search word Turn off suggestions Enter a search word Turn off suggestions cancel Turn on suggestions Showing results for Search instead for Did you mean: Success!" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Security Group Provisioning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Skills & Certification

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-skills-certification`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Maintain skills and certification profiles.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common skills and certification resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Workday / WD-HCH-008**: `unsupported`. The complete first-party Workday read was reviewed for Skills & Certification and does not substantiate that scoped capability. Source-scope sentence: "With Labor Optimization, Workday generates the entire structure of the schedule, determining exactly how many shifts are required and exactly when those shifts should begin and end based on customer-provided labor demand while at the same time balancing shift assignments with worker availability, preferences, and skills to generate optimized schedules." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Skills & Certification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Steps: Set Up Workday Scheduling and Labor Optimization: https://doc.workday.com/admin-guide/en-us/human-capital-management/workday-scheduling/scheduling-basics-and-tenant-setup/qpm1621282705940.html

  - **Oracle / OFU-HCH-008**: `capability_only`. The saved first-party Oracle source states: "##### Certification compliance Staff the right people with a single cloud solution that keeps information about employee skills, competencies, and certifications up to date." This substantiates only the named product capability adjacent to Skills & Certification, not the generic declared system boundary.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Skills & Certification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Workforce Scheduling: https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/

  - **SAP / SFS-HCH-008**: `unsupported`. The complete first-party SAP read was reviewed for Skills & Certification and does not substantiate that scoped capability. Source-scope sentence: "All community This category Blog Knowledge base Users Managed tags AI Search Enter a search word Turn off suggestions Enter a search word Turn off suggestions Enter a user name or rank Turn off suggestions Enter a search word Turn off suggestions Enter a search word Turn off suggestions cancel Turn on suggestions Showing results for Search instead for Did you mean: Success!" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Skills & Certification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Better Together: The Benefits of Using SAP SuccessFactors Compensation with SAP SuccessFactors Employee Central: https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394

### Statutory Compliance Records

- Interface: `dea:integration-interface-human-capital-management-hcm-system-human-capital-management-statutory-compliance-records`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Human Capital Management sub-system of a Human Capital Management (HCM) System: Manage statutory compliance records; Process payroll tax update maintenance.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common statutory compliance records resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 1 unsupported, 1 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-HCM-010**: `capability_only`. The saved first-party Oracle source states: "### Security and governance * Oracle Payroll supports audit and compliance controls through built-in validation, reconciliation, reporting, and balance tracking that help payroll teams verify results, support statutory obligations, and maintain clear records of how payroll was processed." This substantiates only the named product capability adjacent to Statutory Compliance Records, not the generic declared system boundary.
    - Limit: The named Oracle evidence is qualified against the generic declared system reference for Statutory Compliance Records. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Payroll software | Oracle: https://www.oracle.com/human-capital-management/payroll/

  - **Workday / WD-HCM-010**: `unsupported`. The complete first-party Workday read was reviewed for Statutory Compliance Records and does not substantiate that scoped capability. Source-scope sentence: "## Statutory Reporting In addition to standard reports, Workday provides these tools to create statutory reports: * The Report Writer for customizing standard reports." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Workday evidence is qualified against the generic declared system reference for Statutory Compliance Records. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Concept: Financial Reporting: https://doc.workday.com/admin-guide/en-us/financial-management/financial-accounting/financial-reporting/dan1370797220616.html?toc=2.19.2

  - **SAP / SFS-HCM-010**: `unavailable`. No complete readable correctly scoped first-party source was saved for Statutory Compliance Records; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named SAP evidence is qualified against the generic declared system reference for Statutory Compliance Records. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/doc/26f80335aa5a405bbe3c6522ed562bcd/2305/en-US/Performance_and_Goal_Management_in_SAP_SuccessFactors_Test_Script_Legacy_3KB.pdf | truncated | The saved first-party candidate is truncated and supports no claim or absence inference. |
| https://help.sap.com/docs/SAP_SUCCESSFACTORS_PERFORMANCE_AND_GOALS | loading_only | The saved first-party candidate is loading only and supports no claim or absence inference. |
| https://help.sap.com/docs/successfactors-performance-and-goals/implementing-and-managing-performance-management/performance-and-goals | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://help.sap.com/doc/4c01541f1c7b4a3495e98a5b32d94a78/2011/en-US/SAP_SuccessFactors_Metric_Packs_Overview.pdf | truncated | The saved first-party candidate is truncated and supports no claim or absence inference. |

## Source appendix

- https://www.oracle.com/human-capital-management/payroll/
- https://doc.workday.com/admin-guide/en-us/payroll/payroll-and-accounting-results/correct-payroll-accounting-results/pay-accounting-reallocation/about-pay-accounting-reallocation.html
- https://help.sap.com/docs/successfactors-employee-central-payroll/sap-best-practices-for-sap-successfactors-employee-central-payroll-based-on-sap-human-capital-management-for-sap-s-4hana-c5d964eb275f4d67956508b58ab78dd8/absence-processing-core
- https://doc.workday.com/admin-guide/en-us/payroll/year-end-tax-reporting/year-end-tax-reporting-usa-/year-end-tax-forms-usa-/dan1370796910461.html
- https://community.sap.com/t5/human-capital-management-blog-posts-by-sap/better-together-the-benefits-of-using-sap-successfactors-compensation-with/ba-p/13541394
- https://doc.workday.com/admin-guide/en-us/human-capital-management/recruiting/job-requisitions-for-recruiting/fsn1558961997264.html
- https://www.oracle.com/erp/project-management/
- https://doc.workday.com/admin-guide/en-us/human-capital-management/workday-scheduling/scheduling-basics-and-tenant-setup/qpm1621282705940.html
- https://www.oracle.com/human-capital-management/workforce-management/workforce-scheduling/
- https://doc.workday.com/admin-guide/en-us/financial-management/financial-accounting/financial-reporting/dan1370797220616.html?toc=2.19.2

## Coverage and handoff

Coverage becomes 552 reviewed / 75 unreviewed / 1656 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 in progress 62/71; T10 in progress 17/73. Batch 91 should review those next 6 records after updated main and green CI are confirmed. 7 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
