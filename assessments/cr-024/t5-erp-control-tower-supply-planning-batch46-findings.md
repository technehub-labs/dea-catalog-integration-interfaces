# CR-024 Tranche 5 batch 46 findings: ERP supply-chain control-tower and supply-planning boundaries

Review date: 2026-12-31. Scope: ERP Tranche 5 batch 46: supply chain control tower and supply planning.

## Scope and method

This batch reviews 2 pinned interface records and 6 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 98 pinned T5 interfaces, 294 external-reference rows and 243 unique identifiers. The batch contains 6 vendor rows but 6 unique declared identifiers. Ratings are 6 partial / 0 capability_only / 0 contradictory / 0 unsupported / 0 unavailable / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- OFU-SCM-001, S4-SCM-001 and D3-SCM-001 complete their four-record collision review across Demand Signal Collaboration (batch 44), Order Orchestration and Supplier Collaboration Portal (batch 45), and Supply Chain Control Tower (this batch). No identifier was rewritten; maintainer/owner review remains required and owner decisions remain not_decided.
- OFU-SCM-006, S4-SCM-006 and D3-SCM-006 are unique in the 98-record T5 preflight; no identifier was rewritten.
- SAP SCCT evidence is for SAP IBP and explicitly says SCCT is not middleware; Microsoft control-tower evidence is a dated composable-vision blog with preview references; Oracle control-tower evidence is planning-centric. These limitations do not imply capability absence.
- Oracle Supply Planning evidence includes plan monitoring and planned-order release or file export but not the full declared collect-and-plan file-transfer boundary; SAP MRP Live and Microsoft master planning evidence likewise do not establish that common boundary.

## Record assessments

### Supply Chain Control Tower

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-supply-chain-management-supply-chain-control-tower`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located control-tower evidence does not verify one declared REST request-response provider-consumer direction..
- Pinned offering: Service contract of the Supply Chain Management sub-system of a Enterprise Resource Planning (ERP) System: Monitors end-to-end supply chain exceptions and KPIs.
- Protocol and contract: Oracle, SAP and Microsoft locate scoped monitoring, visibility or exception-handling capability through named planning, IBP, Supply Chain Center or Insights, and Dynamics 365 evidence. No common REST request-response contract is established. Common control-tower resource identifiers, exception and KPI schemas, request and response payloads, alert acknowledgements, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped supply-chain monitoring or visibility capability. None verifies one generic declared internal-analyst REST request-response boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite, preview or conceptual qualifications.
- Material gaps: Common boundary resources, exception and KPI payloads, alert responses, idempotency and common errors remain unverified. OFU-SCM-001, S4-SCM-001 and D3-SCM-001 each retain four T5 memberships; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-SCM-001**: `partial`. Oracle Supply Chain Planning describes embedded real-time analytics, exceptions at a glance, guided resolution, and plan outputs that manage supply chain execution end-to-end.
    - Limit: The named Oracle Supply Chain Planning solution brief is planning-centric evidence. It does not verify a dedicated control-tower REST resource, the declared internal-analyst request-response direction, or a common exception and KPI schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Supply Chain Planning - Solution brief | Oracle: https://www.oracle.com/a/ocom/docs/applications/scm/oracle-supply-chain-planning-solution-brief.pdf

  - **SAP / S4-SCM-001**: `partial`. SAP Supply Chain Control Tower, part of SAP IBP, describes supply-chain monitoring with Intelligent Visibility, alerts, dashboards, custom alerts and contextual navigation to systems including S/4HANA.
    - Limit: The named SAP IBP Supply Chain Control Tower evidence does not establish the generic SAP S/4HANA declared system boundary. The source explicitly says SCCT is not middleware, and it does not verify the declared internal-analyst REST contract or common exception and KPI payloads. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: SAP Supply Chain Control Tower | SAP Help Portal: https://help.sap.com/docs/SUPPORT_CONTENT/sibp/3354621926.html

  - **Microsoft / D3-SCM-001**: `partial`. Microsoft describes Dynamics 365 supply-chain solutions providing real-time end-to-end visibility, control-tower concepts, disruption sensing, and a shared service assembled from multiple products.
    - Limit: The dated 2021 Microsoft thought-leadership blog describes a composable vision and refers to preview functionality. It does not establish current-release behavior, one declared internal-analyst REST request-response boundary, or common exception and KPI schemas. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Enhance visibility with Dynamics 365 digital supply chain solutions - Microsoft Dynamics 365 Blog: https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2021/11/17/enhance-visibility-with-dynamics-365-digital-supply-chain-solutions/

### Supply Planning

- Interface: `dea:integration-interface-enterprise-resource-planning-erp-system-supply-chain-management-supply-planning`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located supply-planning evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Supply Chain Management sub-system of a Enterprise Resource Planning (ERP) System: Run supply planning collect and plan cycle.
- Protocol and contract: Oracle, SAP and Microsoft locate scoped supply-planning, MRP Live or master-planning capability through named product and release evidence. No common file-transfer batch contract is established. Common planning-collection files, plan-run manifests, request and response schemas, delivery responses, idempotency and common errors remain unverified.
- Boundary identity: All three publishers locate scoped supply-planning capability. None verifies one generic declared internal-application file-transfer batch boundary identity.
- Corroboration: The three rows comprise 3 partial, with named product, release, suite or application qualifications.
- Material gaps: Common collection files, boundary identifiers, plan manifests, payload schemas, delivery responses, idempotency and common errors remain unverified. All three SCM-006 target identifiers are unique in the 98-record T5 preflight; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle / OFU-SCM-006**: `partial`. Oracle Fusion Cloud Supply Planning describes plan-performance monitoring, material and resource exception detection, planned-order release, and export of planned orders and changes as a file.
    - Limit: The dated 2022 Oracle Supply Planning data sheet supports scoped planning and planned-order file export, but not the full declared collect-and-plan cycle, internal-application file-transfer batch direction, or a common batch manifest and payload contract. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle Fusion Cloud Supply Planning: https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-supply-planning-cloud-ds.pdf

  - **SAP / S4-SCM-006**: `partial`. SAP S/4HANA MRP Live documentation describes scoped planning runs, automatic scheduling at regular intervals, net-change or regenerative planning, and execution with displayed results.
    - Limit: The named SAP S/4HANA on-premise MRP Live guidance supports material requirements planning runs, not the full declared supply-planning collect-and-plan cycle or generic file-transfer batch boundary. It does not establish a common collection file, plan manifest or payload schema. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Carrying Out MRP Live | SAP Help Portal: https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/fc978151e191e44fe10000000a44176d.html

  - **Microsoft / D3-SCM-006**: `partial`. Microsoft Dynamics 365 master planning documentation describes multiple master plans, recurring plan runs, planning parameters, planned orders and fulfillment-date calculation.
    - Limit: The named Microsoft Dynamics 365 master-planning guidance supports plan runs and planned-order behavior, but not the full declared collect-and-plan cycle, internal-application file-transfer batch direction, or common collection files and manifests. Named product, release and conceptual evidence is qualified against the generic declared system. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Master plans overview - Supply Chain Management | Dynamics 365: https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://learn.microsoft.com/en-us/dynamics365/intelligent-order-management/overview | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/planning-optimization/plan-filters | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-planning-architecture | not_selected | A complete alternate read was not selected; it supports no claim in this batch and implies no absence. |
| https://learn.microsoft.com/en-us/supply-chain-platform/supply-chain-center/overview/capabilities | loading_only | The saved read returned a generic Microsoft Learn landing page rather than the requested document body; it supports no claim and implies no absence. |
| https://learn.microsoft.com/en-us/supply-chain-platform/supply-chain-center/use/kpis | loading_only | The saved read returned a generic Microsoft Learn landing page rather than the requested KPI document body; it supports no claim and implies no absence. |
| https://learn.microsoft.com/en-us/supply-chain-platform/supply-chain-center/use/module-library | unavailable_or_unusable | The saved read is unavailable, blocked, empty or otherwise unusable for claim support. |
| https://www.oracle.com/scm/supply-chain-command-center/ | not_selected | A complete alternate conceptual read was not selected; it supports no claim in this batch and implies no absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faspf/overview-of-plan-exceptions.html | unavailable_or_unusable | The saved read returned no readable content and supports no claim or absence inference. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/26c/fausp/business-flows-for-supply-planning.html | unavailable_or_unusable | The saved read returned no readable content and supports no claim or absence inference. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/fausp/using-supply-planning.pdf | truncated | The saved read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/fausp/using-supply-planning.pdf | truncated | The saved read is explicitly truncated and cannot support a complete claim or imply absence. |
| https://community.sap.com/t5/supply-chain-management-blog-posts-by-sap/intelligent-visibility-with-sap-supply-chain-control-tower/ba-p/13440502 | not_selected | A complete alternate SAP Community read was not selected because the SAP Help Portal read is used; it supports no claim and implies no absence. |
| https://blogs.sap.com/2021/11/18/managing-supply-chain-disruptions-intelligently-with-sap-supply-chain-control-tower/ | unavailable_or_unusable | The saved read reports a network failure and supports no claim or absence inference. |
| https://www.sap.com/resources/supply-chain-control-tower | unavailable_or_unusable | The saved read is blocked or has no readable document body and supports no claim or absence inference. |
| https://www.sap.com/products/scm/integrated-business-planning/features/supply-chain-visibility.html | unavailable_or_unusable | The saved read is blocked or has no readable document body and supports no claim or absence inference. |
| https://learning.sap.com/courses/mastering-the-main-features-and-function-in-sap-supply-chain-control-tower/providing-transparency-with-intelligent-visibility | unavailable_or_unusable | The saved read is blocked or has no readable document body and supports no claim or absence inference. |

## Source appendix

- https://www.oracle.com/a/ocom/docs/applications/scm/oracle-supply-chain-planning-solution-brief.pdf
- https://help.sap.com/docs/SUPPORT_CONTENT/sibp/3354621926.html
- https://www.microsoft.com/en-us/dynamics-365/blog/business-leader/2021/11/17/enhance-visibility-with-dynamics-365-digital-supply-chain-solutions/
- https://www.oracle.com/a/ocom/docs/applications/supply-chain-management/oracle-supply-planning-cloud-ds.pdf
- https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/fe39e10a9a864a8f8dc9537704f0fa13/fc978151e191e44fe10000000a44176d.html
- https://learn.microsoft.com/en-us/dynamics365/supply-chain/master-planning/master-plans

## Coverage and handoff

Coverage becomes 292 reviewed / 335 unreviewed / 876 vendor-source rows. T5 is 98/98 reviewed; enterprise-resource-planning-erp-system 98/98. Authorized T5 scope is complete. Do not start batch 47 or T6. 3 shared identifiers retain their exact preflight memberships (membership sizes [4]); no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
