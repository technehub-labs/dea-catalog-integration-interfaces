# CR-024 Tranche 5 batch 41 findings: ERP WIP, variance and project management boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 41: WIP and variance calculation, milestone billing, project collaboration, cost planning, definition, and portfolio reporting.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 15 partial / 3 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- WIP & Variance Calculation completes the exact three-record membership review of S4-PP-012, OFU-PP-012 and D3-PP-012 across Production Scheduling Board, Shop Floor Data Collection, and this boundary. No identifier was rewritten and maintainer/owner review remains required.
- S4-PS-003, OFU-PS-003 and D3-PS-003 remain shared by Project Collaboration, Project Portfolio Reporting, and Project Progress Analysis. The first two memberships are reviewed here and the third remains for batch 42; identifiers are preserved exactly and no collision is treated as approval.
- Oracle E-Business Suite WIP evidence is capability_only for the declared Fusion reference. Oracle suite-level collaboration and project-plan evidence is capability_only for Project Collaboration and Project Definition because those reads do not address the specific declared operations. No absence is inferred from excluded reads.
- The Oracle Fusion Cloud Project Management product read supports four separately qualified rows. SAP milestone evidence is limited to service sales, and Microsoft portfolio evidence is project-level rather than portfolio-level. Reused claims and product mappings remain explicit reviewer qualifications.

## Record assessments

### WIP & Variance Calculation

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-production-planning-wip-variance-calculation`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located wip & variance calculation evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Production Planning sub-system of a Enterprise Resource Planning (ERP) System: Calculate variances for order settlement; Calculate work in process (WIP).
- Protocol and contract: SAP, Oracle and Microsoft locate scoped wip & variance calculation capability through named product, API, suite or application evidence. No common file-transfer batch contract is established. Common wip & variance calculation identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped wip & variance calculation capability. None verifies one generic declared internal-analyst file-transfer batch boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation); OFU-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation); D3-PP-012 has 3 T5 records (production-planning-production-scheduling-board, production-planning-shop-floor-data-collection, production-planning-wip-variance-calculation). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PP-012**: `partial`. SAP describes period-close WIP and variance calculation for production orders, followed by settlement postings that capitalize WIP and record production variances.
    - Limit: The named S/4HANA Cloud accounting article does not establish the declared internal-analyst file-transfer batch direction, a common extract file, or a shared settlement-result schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: The Differences between Traditional and Event-based WIP and Variance Calculation: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/the-differences-between-traditional-and-event-based-wip-and-variance/ba-p/13539406

  - **Oracle / OFU-PP-012**: `capability_only`. Oracle E-Business Suite Work in Process describes production-cost tracking, WIP valuation reporting, and standard-cost adjustment variances.
    - Limit: The complete read is for Oracle E-Business Suite Release 12.1, not the declared Oracle Fusion Cloud Applications reference, and does not verify order settlement or the declared file-transfer batch contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Work in Process User's Guide: https://docs.oracle.com/cd/E18727_01/doc.121/e13678/T228107T228120.htm

  - **Microsoft / D3-PP-012**: `partial`. Microsoft describes periodic backflush costing that values WIP, calculates production variances, and runs all production flows for a legal entity in one batch run.
    - Limit: The Lean manufacturing production-flow evidence does not establish production-order settlement, the declared internal-analyst file-transfer direction, or a common batch-file and error contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Backflush costing - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/backflush-costing

### Milestone Billing

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-milestone-billing`.
- Declared boundary: `file-transfer` / `external-customer` / `batch`; Declared consumer class external-customer; located milestone billing evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Perform milestone billing to customer.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped milestone billing capability through named product, API, suite or application evidence. No common file-transfer batch contract is established. Common milestone billing identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped milestone billing capability. None verifies one generic declared external-customer file-transfer batch boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-008**: `partial`. SAP describes milestone billing through billing plans on service-sales order items, formal milestone acceptance, and an end-to-end OData API flow.
    - Limit: The service-sales API guide is not evidence for the declared external-customer file-transfer batch direction or a common project-milestone billing file. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Milestone Billing for Service Sales in SAP S/4HANA Cloud: A Complete API-First Guide: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/milestone-billing-for-service-sales-in-sap-s-4hana-cloud-a-complete-api/ba-p/14398083

  - **Oracle / OFU-PS-008**: `partial`. Oracle describes contract milestones tracked through work planning to billing, with stakeholder approval enabling the billing event for invoicing and revenue recognition.
    - Limit: The Fusion Project Management datasheet does not establish the declared external-customer file-transfer batch direction, file manifest, or common billing-response schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Billing and Revenue: https://www.oracle.com/a/ocom/docs/applications/erp/billing-and-revenue-ds.pdf

  - **Microsoft / D3-PS-008**: `partial`. Microsoft describes milestone billing rules that invoice the full project-milestone amount when reached and generate a project invoice proposal from the billing rules.
    - Limit: The project-contract documentation does not establish the declared external-customer file-transfer batch direction or a common milestone-billing payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Project contracts: https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-contracts

### Project Collaboration

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-collaboration`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located project collaboration evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Coordinates project documents, tasks and approvals.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped project collaboration capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common project collaboration identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped project collaboration capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis); OFU-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis); D3-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-003**: `partial`. SAP describes project document management, task and issue management, team authorizations, and automated review and approval across internal and external stakeholders.
    - Limit: The SAP Project and Resource Management article does not establish one declared internal-application REST request-response resource or common collaboration payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Reduce project cycle time using collaboration capabilities in SAP Project and Resource Management: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/reduce-project-cycle-time-using-collaboration-capabilities-in-sap-project/ba-p/13804367

  - **Oracle / OFU-PS-003**: `capability_only`. Oracle describes collaborative project planning and scheduling within its connected Fusion Cloud Project Management offering.
    - Limit: The suite-level read does not address the declared coordination of project documents, tasks and approvals, so it does not verify that specific boundary capability or REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management | Oracle: https://www.oracle.com/erp/project-management/

  - **Microsoft / D3-PS-003**: `partial`. Microsoft describes project-team collaboration on documents, calendars, conversations, notebooks, and people through Microsoft 365 Groups.
    - Limit: The Project Service evidence covers documents and communication but not the full declared task-and-approval contract or an internal-application REST direction. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Collaborate with your project team members with Microsoft 365 Groups: https://learn.microsoft.com/en-us/dynamics365/project-operations/psa/collaborate-project-team-members-office-365-groups

### Project Cost Planning

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-cost-planning`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located project cost planning evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Execute project cost planning and budgeting.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped project cost planning capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common project cost planning identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped project cost planning capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-002**: `partial`. SAP describes WBS elements as planning and cost-control objects, high-level cost planning through Easy Cost Planning or manual entry, and time recording for project cost tracking and budget control.
    - Limit: The time-recording article does not establish the complete declared cost-planning and budgeting operation, internal-application REST direction, or common planning schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Time Recording in SAP Project System with CATS (1) -Time Recording to WBS Elements: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/time-recording-in-sap-project-system-with-cats-1-time-recording-to-wbs-elements/ba-p/14288923

  - **Oracle / OFU-PS-002**: `partial`. Oracle describes simplified project planning, budgeting, and forecasting with real-time visibility into project progress and controls over project costs.
    - Limit: The product-page evidence does not establish the declared internal-application REST request-response resources or a common cost-plan and budget payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management | Oracle: https://www.oracle.com/erp/project-management/

  - **Microsoft / D3-PS-002**: `partial`. Microsoft describes project budgets across phases and tasks, budget creation and approval, and automatic updates of consumption, forecasts, and budget-versus-actual variances.
    - Limit: The budget-management overview does not establish the declared internal-application REST direction or common cost-planning resources and schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Project budget management overview: https://learn.microsoft.com/en-us/dynamics365/project-operations/pro/budget/projectbudgetmanagement

### Project Definition

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-definition`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located project definition evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Create project definition and work breakdown structure.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped project definition capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common project definition identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped project definition capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 1 capability_only, 2 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-001**: `partial`. SAP describes creating WBS elements for existing enterprise projects from Excel through the Enterprise Project OData API with OAuth authentication.
    - Limit: The named API example creates WBS elements for existing projects and does not establish the full project-definition operation or one generic internal-application REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create WBS from Excel via Enterprise Project API with OAuth Authentication: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/create-wbs-from-excel-via-enterprise-project-api-with-oauth-authentication/ba-p/13969861

  - **Oracle / OFU-PS-001**: `capability_only`. Oracle describes tools for building and executing project plans with collaborative planning and scheduling.
    - Limit: The suite-level read does not expressly address creation of a project definition and work breakdown structure, so it does not verify that specific boundary capability or REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management | Oracle: https://www.oracle.com/erp/project-management/

  - **Microsoft / D3-PS-001**: `partial`. Microsoft describes creating a project schedule by breaking work into tasks and building a hierarchy of summary and leaf tasks in the work breakdown structure.
    - Limit: The scheduling documentation does not establish creation of the parent project definition, the declared internal-application REST direction, or a common WBS payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Create a work breakdown structure: https://learn.microsoft.com/en-us/dynamics365/project-operations/project-management/create-wbs

### Project Portfolio Reporting

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-portfolio-reporting`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located project portfolio reporting evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Reports project portfolio health and delivery status.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped project portfolio reporting capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common project portfolio reporting identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped project portfolio reporting capability. None verifies one generic declared internal-analyst rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis); OFU-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis); D3-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-003**: `partial`. SAP describes project tracking and reporting through WBS milestones, clearer project progress and status reporting, and aggregated or non-aggregated project-cost views.
    - Limit: The release article addresses project-level cost and milestone reporting rather than a verified portfolio-health API for internal analysts. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Enterprise Portfolio and Project Management in SAP S/4HANA Cloud Public Edition 2502: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/enterprise-portfolio-and-project-management-in-sap-s-4hana-cloud-public/ba-p/14001257

  - **Oracle / OFU-PS-003**: `partial`. Oracle describes programs that organize related projects, executive views of progress, profitability and performance, and automated exception-based program-health alerts.
    - Limit: The product page does not establish the declared internal-analyst REST request-response direction or a common portfolio-health and delivery-status schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management | Oracle: https://www.oracle.com/erp/project-management/

  - **Microsoft / D3-PS-003**: `partial`. Microsoft describes project-health summaries based on cost and effort, overall RAG status, and schedule and cost performance fields derived from tracking variances.
    - Limit: The project-status page is project-level rather than portfolio-level evidence and does not establish the declared internal-analyst REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand project status: https://learn.microsoft.com/en-us/dynamics365/project-operations/project-management/understand-project-status

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://help.sap.com/docs/SAP_S4HANA_CLOUD/4032610758dc437089f0c28320eec93f/cb0ab01671784066aee9da2a11096c23.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26a/fapma/cost-accounting-for-manufacturing-work-orders.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/production-order-cost-analysis | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/10aab6531de6b64ce10000000a174cb4.html | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/d6c1ceb7e0074cd1a8f28dad8a1a649c/58445675a73240e6bdef0772aa9298e2.html | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://docs.oracle.com/en/cloud/saas/project-management/20b/oapem/project-plan-tasks-and-schedule.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://learn.microsoft.com/en-us/dynamics365/project-operations/welcome-to-project-operations | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4dd8cb7b1c484b4b93af84d00f60fdb8/a1e600518c19c557e10000000a44176d.html | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/4dd8cb7b1c484b4b93af84d00f60fdb8/0f73bb53707db44ce10000000a174cb4.html | loading_only | The saved read contains loading shells rather than document-body evidence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/how-to-restrict-wbs-budget-distribution-in-cpm-financial-planning/ba-p/14332506 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/project-management/21d/oapjf/project-budgets-and-forecasts.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/project-management/20b/oapex/project-management-configuration.html | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://docs.oracle.com/en/cloud/saas/readiness/scm/25d/inv25d/25D-inventory-wn-f40556.htm | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |

## Source appendix

- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/the-differences-between-traditional-and-event-based-wip-and-variance/ba-p/13539406
- https://docs.oracle.com/cd/E18727_01/doc.121/e13678/T228107T228120.htm
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/cost-management/backflush-costing
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/milestone-billing-for-service-sales-in-sap-s-4hana-cloud-a-complete-api/ba-p/14398083
- https://www.oracle.com/a/ocom/docs/applications/erp/billing-and-revenue-ds.pdf
- https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-contracts
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/reduce-project-cycle-time-using-collaboration-capabilities-in-sap-project/ba-p/13804367
- https://www.oracle.com/erp/project-management/
- https://learn.microsoft.com/en-us/dynamics365/project-operations/psa/collaborate-project-team-members-office-365-groups
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/time-recording-in-sap-project-system-with-cats-1-time-recording-to-wbs-elements/ba-p/14288923
- https://learn.microsoft.com/en-us/dynamics365/project-operations/pro/budget/projectbudgetmanagement
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/create-wbs-from-excel-via-enterprise-project-api-with-oauth-authentication/ba-p/13969861
- https://learn.microsoft.com/en-us/dynamics365/project-operations/project-management/create-wbs
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/enterprise-portfolio-and-project-management-in-sap-s-4hana-cloud-public/ba-p/14001257
- https://learn.microsoft.com/en-us/dynamics365/project-operations/project-management/understand-project-status

## Coverage and handoff

Coverage becomes 266 reviewed / 361 unreviewed / 798 vendor-source rows. T5 is 72/98 reviewed; enterprise-resource-planning-erp-system 72/98. Batch 42 should review the next 6 T5 records (project procurement integration, project progress analysis, project resource planning, project settlement, billing document, contract and scheduling agreement) after updated main and green CI are confirmed. 6 shared identifiers retain their exact preflight memberships (membership sizes [3]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
