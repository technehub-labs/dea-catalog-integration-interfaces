# CR-024 Tranche 5 batch 42 findings: ERP project procurement, progress, resources, settlement and sales boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 42: project procurement integration, progress analysis, resource planning, project settlement, billing document, and contract and scheduling agreement.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 16 partial / 2 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- S4-PS-003, OFU-PS-003 and D3-PS-003 complete their exact three-record membership review across Project Collaboration, Project Portfolio Reporting, and Project Progress Analysis. No identifier was rewritten and maintainer/owner review remains required.
- The other 15 batch identifiers have one T5 membership in the saved preflight. All 18 identifiers remain distinct within this batch; shared membership is not treated as approval.
- Oracle settlement and contract rows are capability_only because the complete datasheet supports adjacent project-cost, capital-asset and contract-billing capability rather than the specific declared operations. Excluded, truncated and unavailable reads support no claim and imply no absence.
- The Oracle Fusion Cloud Project Management datasheet supports five separately qualified rows. Reused progress reads and all product mappings remain explicit reviewer qualifications against generic declared systems.

## Record assessments

### Project Procurement Integration

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-procurement-integration`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located project procurement integration evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Manage project procurement integration.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped project procurement integration capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common project procurement integration identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped project procurement integration capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-006**: `partial`. SAP describes project-based procurement through account assignment category Q in Manage Purchase Contract, including WBS elements and GL accounts, alongside purchase-order approval workflows.
    - Limit: The S/4HANA Cloud 2508 release article does not establish the declared internal-application REST request-response direction or a common project-procurement resource and payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Sourcing & Procurement in SAP S/4HANA Cloud Public Edition 2508: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sourcing-amp-procurement-in-sap-s-4hana-cloud-public-edition-2508/ba-p/14175706

  - **Oracle / OFU-PS-006**: `partial`. Oracle describes a project-centric procure-to-pay flow across Purchasing, Payables, Expenses, Accounting and Control, and General Ledger, with project costs captured from purchase requisitions and purchase orders.
    - Limit: The Fusion Project Management datasheet does not establish the declared internal-application REST request-response direction or a common procurement-integration schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management: https://www.oracle.com/a/ocom/docs/applications/erp/oracle-project-mgt-family-ds.pdf

  - **Microsoft / D3-PS-006**: `partial`. Microsoft describes project purchase orders for materials and procurement categories, attribution to a project, and recording invoiced costs against that project.
    - Limit: The project-purchase-order UI evidence does not establish the declared internal-application REST direction, common resources, or request and response schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Order materials and services for a project using project purchase orders: https://learn.microsoft.com/en-us/dynamics365/project-operations/procurement/non-stocked-materials-project-purchase-orders

### Project Progress Analysis

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-progress-analysis`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located project progress analysis evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Confirm project activities and milestones; Perform project progress analysis.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped project progress analysis capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common project progress analysis identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped project progress analysis capability. None verifies one generic declared internal-analyst rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. Identifier membership is preserved exactly: S4-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis); OFU-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis); D3-PS-003 has 3 T5 records (project-management-project-collaboration, project-management-project-portfolio-reporting, project-management-project-progress-analysis). No identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-003**: `partial`. SAP describes project tracking and reporting through WBS milestones, clearer progress and status reporting, and aggregated or non-aggregated project-cost views.
    - Limit: The release article addresses project-level reporting rather than a verified activity-and-milestone analysis API for internal analysts. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Enterprise Portfolio and Project Management in SAP S/4HANA Cloud Public Edition 2502: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/enterprise-portfolio-and-project-management-in-sap-s-4hana-cloud-public/ba-p/14001257

  - **Oracle / OFU-PS-003**: `partial`. Oracle describes programs that organize related projects, executive views of progress, profitability and performance, and automated exception-based program-health alerts.
    - Limit: The product page does not establish confirmation of project activities and milestones or the declared internal-analyst REST request-response contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management | Oracle: https://www.oracle.com/erp/project-management/

  - **Microsoft / D3-PS-003**: `partial`. Microsoft describes project-health summaries based on cost and effort, overall status, and schedule and cost performance fields derived from tracking variances.
    - Limit: The project-status page does not establish activity and milestone confirmation or the declared internal-analyst REST direction and common analysis schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Understand project status: https://learn.microsoft.com/en-us/dynamics365/project-operations/project-management/understand-project-status

### Project Resource Planning

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-resource-planning`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located project resource planning evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Execute resource and capacity planning for projects.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped project resource planning capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common project resource planning identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped project resource planning capability. None verifies one generic declared internal-application rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-007**: `partial`. SAP describes PPM capacity planning for internal effort, conversion of capacity demand into financial values, and detailed capacity planning on Project System WBS elements or network activities.
    - Limit: The PPM and Project System integration article includes report-based and batch integration and does not establish one declared internal-application REST request-response resource or common capacity-planning payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP PPM Financial and Capacity Planning Integration with Project System: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-ppm-financial-and-capacity-planning-integration-with-project-system/ba-p/14496309

  - **Oracle / OFU-PS-007**: `partial`. Oracle describes resource management that optimizes deployment and utilization, places best-fit resources on projects, and uses resource scheduling to reduce unassigned resources.
    - Limit: The suite datasheet does not establish the declared internal-application REST request-response direction or common resource and capacity schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management: https://www.oracle.com/a/ocom/docs/applications/erp/oracle-project-mgt-family-ds.pdf

  - **Microsoft / D3-PS-007**: `partial`. Microsoft describes determining and reserving project resources, role-based engagement schedules and cost estimates, life-cycle resource requirements, and resource-capacity synchronization.
    - Limit: The resourcing overview does not establish the declared internal-application REST request-response direction or a common resource-planning contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Project resourcing home page: https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-resourcing

### Project Settlement

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-project-management-project-settlement`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located project settlement evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Project Management sub-system of a Enterprise Resource Planning (ERP) System: Run project settlement to receivers.
- Protocol and contract: SAP and Microsoft locate scoped project-settlement and financial-closure evidence; Oracle provides adjacent project-cost and capital-asset evidence. No common file-transfer batch contract is established. Common project settlement identifiers, file-transfer resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: SAP and Microsoft locate scoped settlement capability, while Oracle's selected read is limited to adjacent project-cost evidence. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: The three rows comprise 2 partial and 1 capability_only, with named product, release and application qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-PS-005**: `partial`. SAP describes settlement distribution rules that allocate portions of cost to receivers, mass processing of many objects in one run, and sender credit and receiver debit postings.
    - Limit: The S/4HANA Cloud settlement article does not establish the declared internal-application file-transfer direction, a common batch file, manifest, or delivery-response schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Project Settlement in S/4HANA Cloud Public Edition: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/project-settlement-in-s-4hana-cloud-public-edition/ba-p/13692866

  - **Oracle / OFU-PS-005**: `capability_only`. Oracle describes project-cost capture from purchase requisitions, purchase orders, supplier invoices and inventory movements, plus capital-asset building, managing, capitalizing and billing flows.
    - Limit: The selected datasheet does not address project settlement to receivers, so it supports only adjacent cost capability and not the declared file-transfer batch contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management: https://www.oracle.com/a/ocom/docs/applications/erp/oracle-project-mgt-family-ds.pdf

  - **Microsoft / D3-PS-005**: `partial`. Microsoft describes transferring investment-project actual costs to Finance and using revenue-recognition elimination to move project costs to ledger or fixed-asset accounts.
    - Limit: The investment-project financial-closure evidence does not establish the declared internal-application file-transfer batch direction or a common settlement-file and error contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Investment Projects in Dynamics 365 Project operations integrated with ERP: https://learn.microsoft.com/en-us/dynamics365/project-operations/project-accounting/project-operations-investment-project

### Billing Document

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-billing-document`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located billing document evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Create billing document; Process returns and credit memo requests.
- Protocol and contract: SAP, Oracle and Microsoft locate scoped billing document capability through named product, API, suite or application evidence. No common rest-api request-response contract is established. Common billing document identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped billing document capability. None verifies one generic declared external-customer rest-api request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, API or UI qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-005**: `partial`. SAP describes synchronous inbound OData simulation APIs for credit memo requests, debit memo requests and customer returns, with related APIs available to create the simulated documents.
    - Limit: The simulation evidence explicitly does not save the simulated document and does not establish billing-document creation, the declared external-customer direction, or one common REST payload. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Simulation API for Returns/CMR/DMR: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/simulation-api-for-returns-cmr-dmr/ba-p/13570929

  - **Oracle / OFU-SD-005**: `partial`. Oracle describes prompt project-client invoicing, contract-based billing, review and adjustment of unbilled transactions, and control over contract terms, rates, limits and invoice generation.
    - Limit: The datasheet does not establish returns and credit-memo processing or the declared external-customer REST request-response direction and common billing-document schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management: https://www.oracle.com/a/ocom/docs/applications/erp/oracle-project-mgt-family-ds.pdf

  - **Microsoft / D3-SD-005**: `partial`. Microsoft describes credit notes for project invoices, correction reasons, and automatic references to original invoices for free-text, customer and project credit notes.
    - Limit: The credit-note layout and correction evidence does not establish the full billing-document operation, declared external-customer REST direction, or common request and response schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: References to original invoices in credit notes - Finance | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/original-invoice-numbers-credit-notes

### Contract & Scheduling Agreement

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-sales-order-management-contract-scheduling-agreement`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located contract & scheduling agreement evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Sales Order Management sub-system of a Enterprise Resource Planning (ERP) System: Manage contract and scheduling agreement releases; Manage rebate and settlement agreements.
- Protocol and contract: SAP locates sales-scheduling-agreement API evidence and Microsoft locates rebate-agreement evidence; Oracle provides adjacent contract-billing evidence. No common REST request-response contract is established. Common contract & scheduling agreement identifiers, rest-api resources or batch-file manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: The publishers locate different parts of the declared contract and agreement boundary, with Oracle limited to adjacent contract-billing capability. None verifies one generic declared internal-application REST boundary identity.
- Corroboration: The three rows comprise 2 partial and 1 capability_only, with named product, release and application qualifications.
- Material gaps: Common boundary identifiers, resources or file manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SAP / S4-SD-015**: `partial`. SAP describes a Sales Scheduling Agreement API with header, item, delivery-schedule and schedule-line entities, create, retrieve, update and delete operations, and error messages in responses.
    - Limit: The sales-scheduling-agreement API article does not establish rebate and settlement agreements or one generic internal-application REST contract across the full declared boundary. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Issues related to Sales Scheduling Agreement - API: https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/issues-related-to-sales-scheduling-agreement-api/ba-p/12843179

  - **Oracle / OFU-SD-015**: `capability_only`. Oracle describes project contract-based billing with control over client contract terms, rates, limits, and when and how to generate invoices and recognize revenue.
    - Limit: The selected read does not address scheduling-agreement releases or rebate and settlement agreements, so it supports only adjacent contract-billing capability and not the declared REST contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Project Management: https://www.oracle.com/a/ocom/docs/applications/erp/oracle-project-mgt-family-ds.pdf

  - **Microsoft / D3-SD-015**: `partial`. Microsoft describes rebate contracts, deals and agreements, batch-generated rebate transactions, and workflows to manage, review and approve agreements.
    - Limit: The rebate-management evidence does not establish contract and scheduling-agreement releases or the declared internal-application REST request-response direction and common schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Rebate management module overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/rebate-management/rebate-management-overview

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/purchase-requisition-integration-in-sap-s-4hana-service-service-orders/ba-p/13471790 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/settlements-management-in-s-4-hana/ba-p/13341119 | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://learn.microsoft.com/en-us/dynamics365/project-operations/psa/actuals | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sourcing-procurement-in-sap-s-4hana-cloud-public-edition-2302/ba-p/13553440 | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/settlements-management-in-s-4-hana/bc-p/13341157 | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/cd/E48434_01/doc.1118/e49620/F1087458AN13DB8.htm | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-contracts | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/what-s-new-in-scheduling-agreements-sap-s-4hana-cloud-2308/ba-p/13568806 | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/configuration-steps-settlement-management-in-s-4-hana/ba-p/13385945 | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |
| https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-members/s-4-condition-contract-management-purchasing/ba-p/13457426 | truncated | The saved read is truncated and cannot support a complete claim or imply absence. |

## Source appendix

- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sourcing-amp-procurement-in-sap-s-4hana-cloud-public-edition-2508/ba-p/14175706
- https://www.oracle.com/a/ocom/docs/applications/erp/oracle-project-mgt-family-ds.pdf
- https://learn.microsoft.com/en-us/dynamics365/project-operations/procurement/non-stocked-materials-project-purchase-orders
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/enterprise-portfolio-and-project-management-in-sap-s-4hana-cloud-public/ba-p/14001257
- https://www.oracle.com/erp/project-management/
- https://learn.microsoft.com/en-us/dynamics365/project-operations/project-management/understand-project-status
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/sap-ppm-financial-and-capacity-planning-integration-with-project-system/ba-p/14496309
- https://learn.microsoft.com/en-us/dynamics365/project-operations/prod-pma/project-resourcing
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/project-settlement-in-s-4hana-cloud-public-edition/ba-p/13692866
- https://learn.microsoft.com/en-us/dynamics365/project-operations/project-accounting/project-operations-investment-project
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/simulation-api-for-returns-cmr-dmr/ba-p/13570929
- https://learn.microsoft.com/en-us/dynamics365/finance/accounts-receivable/original-invoice-numbers-credit-notes
- https://community.sap.com/t5/enterprise-resource-planning-blog-posts-by-sap/issues-related-to-sales-scheduling-agreement-api/ba-p/12843179
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/rebate-management/rebate-management-overview

## Coverage and handoff

Coverage becomes 272 reviewed / 355 unreviewed / 816 vendor-source rows. T5 is 78/98 reviewed; enterprise-resource-planning-erp-system 78/98. Batch 43 should review the next 6 T5 records (credit limit check, customer master and pricing data, delivery and picking, intercompany sales, output determination, pricing determination) after updated main and green CI are confirmed. 3 shared identifiers retain their exact preflight memberships (membership sizes [3]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
