# CR-024 T10 register batch 98 findings: records 247-252 in register order

Review date: 2027-01-02. Scope: T10 register batch 98.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 0 capability_only / 0 contradictory / 12 unsupported / 6 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### CMDB Discovery

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-cmdb-discovery`.
- Declared boundary: `event-stream` / `internal-machine` / `streaming`; Declared consumer class internal-machine; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Discover configuration items into CMDB; Map service dependencies via automated discovery.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common cmdb discovery resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-005**: `unavailable`. No complete readable correctly scoped first-party source was saved for CMDB Discovery; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for CMDB Discovery. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-005**: `unsupported`. The complete first-party BMC Software read was reviewed for CMDB Discovery and does not substantiate that scoped capability. Source-scope sentence: "Assuming that the information has been entered for each of our example CIs by an employee, we're going to look at the following CIs on their lifecycle: | CI | Details | | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | | ### Computer System - Server001 | Once the computer system is saved in the CMDB, it goes through all of the processing that all other CIs would, including Normalization and Reconciliation." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for CMDB Discovery. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-005**: `unsupported`. The complete first-party Atlassian read was reviewed for CMDB Discovery and does not substantiate that scoped capability. Source-scope sentence: "## Get started with Assets Discovery Here are some pages to get you started: * System requirements * Install Assets Discovery * Update Assets Discovery * Assets Discovery tutorial: starting from scratch * Set up Assets Discovery * Set up Assets Discovery Collector * Set up Assets Discovery Agent * Data collected by Assets Discovery * Import data into Jira Service Management * What are patterns?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for CMDB Discovery. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets Discovery | Atlassian Support | Atlassian Documentation: https://support.atlassian.com/jira-service-management-cloud/docs/asset-discovery-knowledge-base/

### Event Correlation

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-event-correlation`.
- Declared boundary: `event-stream` / `internal-machine` / `streaming`; Declared consumer class internal-machine; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Correlate ITOM events into alerts.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common event correlation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-012**: `unavailable`. No complete readable correctly scoped first-party source was saved for Event Correlation; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for Event Correlation. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-012**: `unsupported`. The complete first-party BMC Software read was reviewed for Event Correlation and does not substantiate that scoped capability. Source-scope sentence: "Assuming that the information has been entered for each of our example CIs by an employee, we're going to look at the following CIs on their lifecycle: | CI | Details | | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | | ### Computer System - Server001 | Once the computer system is saved in the CMDB, it goes through all of the processing that all other CIs would, including Normalization and Reconciliation." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for Event Correlation. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-012**: `unsupported`. The complete first-party Atlassian read was reviewed for Event Correlation and does not substantiate that scoped capability. Source-scope sentence: "## Get started with Assets Discovery Here are some pages to get you started: * System requirements * Install Assets Discovery * Update Assets Discovery * Assets Discovery tutorial: starting from scratch * Set up Assets Discovery * Set up Assets Discovery Collector * Set up Assets Discovery Agent * Data collected by Assets Discovery * Import data into Jira Service Management * What are patterns?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Event Correlation. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets Discovery | Atlassian Support | Atlassian Documentation: https://support.atlassian.com/jira-service-management-cloud/docs/asset-discovery-knowledge-base/

### Incident Management

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-incident-management`.
- Declared boundary: `rest-api` / `mixed` / `request-response`; Declared consumer class mixed; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Create and triage incident records; Escalate major incidents to stakeholders.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common incident management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-001**: `unavailable`. No complete readable correctly scoped first-party source was saved for Incident Management; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for Incident Management. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-001**: `unsupported`. The complete first-party BMC Software read was reviewed for Incident Management and does not substantiate that scoped capability. Source-scope sentence: "The following image shows a sample incident for this example: Based on the example, the following image shows the relationship between CIs and service models: After the Incident is created, if you proceed to open the **Email** service in Asset Management, you'll now see our new incident as a **Related Item** allowing all users to more carefully track the usages of their assets." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for Incident Management. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-001**: `unsupported`. The complete first-party Atlassian read was reviewed for Incident Management and does not substantiate that scoped capability. Source-scope sentence: "Import the data automatically into Assets and use Jira to relate Incidents, Problems and Change Requests to all your CIs." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Incident Management. It does not establish the declared rest-api mixed request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets - ServiceNow Integration | Jira Service Management Data Center 11.3 | Atlassian Documentation: https://confluence.atlassian.com/spaces/SERVICEDESKSERVER/pages/1528531093/Assets+-+ServiceNow+Integration

### Incident SLA

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-incident-sla`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Evaluate incident SLA timers and breach.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common incident sla resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-007**: `unavailable`. No complete readable correctly scoped first-party source was saved for Incident SLA; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for Incident SLA. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-007**: `unsupported`. The complete first-party BMC Software read was reviewed for Incident SLA and does not substantiate that scoped capability. Source-scope sentence: "The following image shows a sample incident for this example: Based on the example, the following image shows the relationship between CIs and service models: After the Incident is created, if you proceed to open the **Email** service in Asset Management, you'll now see our new incident as a **Related Item** allowing all users to more carefully track the usages of their assets." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for Incident SLA. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-007**: `unsupported`. The complete first-party Atlassian read was reviewed for Incident SLA and does not substantiate that scoped capability. Source-scope sentence: "Import the data automatically into Assets and use Jira to relate Incidents, Problems and Change Requests to all your CIs." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Incident SLA. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets - ServiceNow Integration | Jira Service Management Data Center 11.3 | Atlassian Documentation: https://confluence.atlassian.com/spaces/SERVICEDESKSERVER/pages/1528531093/Assets+-+ServiceNow+Integration

### Knowledge Suggestion

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-knowledge-suggestion`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Suggest knowledge articles to agents.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common knowledge suggestion resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-008**: `unavailable`. No complete readable correctly scoped first-party source was saved for Knowledge Suggestion; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for Knowledge Suggestion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-008**: `unsupported`. The complete first-party BMC Software read was reviewed for Knowledge Suggestion and does not substantiate that scoped capability. Source-scope sentence: "Assuming that the information has been entered for each of our example CIs by an employee, we're going to look at the following CIs on their lifecycle: | CI | Details | | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | | ### Computer System - Server001 | Once the computer system is saved in the CMDB, it goes through all of the processing that all other CIs would, including Normalization and Reconciliation." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for Knowledge Suggestion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-008**: `unsupported`. The complete first-party Atlassian read was reviewed for Knowledge Suggestion and does not substantiate that scoped capability. Source-scope sentence: "## Get started with Assets Discovery Here are some pages to get you started: * System requirements * Install Assets Discovery * Update Assets Discovery * Assets Discovery tutorial: starting from scratch * Set up Assets Discovery * Set up Assets Discovery Collector * Set up Assets Discovery Agent * Data collected by Assets Discovery * Import data into Jira Service Management * What are patterns?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Knowledge Suggestion. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets Discovery | Atlassian Support | Atlassian Documentation: https://support.atlassian.com/jira-service-management-cloud/docs/asset-discovery-knowledge-base/

### Performance Analytics KPI

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-performance-analytics-kpi`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Calculate performance analytics KPIs.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common performance analytics kpi resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. SNW-ITSM-013 retains 4 global memberships across pinned interfaces; BMC-ITSM-013 retains 4 global memberships across pinned interfaces; ATL-ITSM-013 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-013**: `unavailable`. No complete readable correctly scoped first-party source was saved for Performance Analytics KPI; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for Performance Analytics KPI. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-013**: `unsupported`. The complete first-party BMC Software read was reviewed for Performance Analytics KPI and does not substantiate that scoped capability. Source-scope sentence: "Assuming that the information has been entered for each of our example CIs by an employee, we're going to look at the following CIs on their lifecycle: | CI | Details | | ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------- | | ### Computer System - Server001 | Once the computer system is saved in the CMDB, it goes through all of the processing that all other CIs would, including Normalization and Reconciliation." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for Performance Analytics KPI. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-013**: `unsupported`. The complete first-party Atlassian read was reviewed for Performance Analytics KPI and does not substantiate that scoped capability. Source-scope sentence: "Object hash settings * Commands executed by Assets Discovery * Best practices and FAQs * Troubleshooting Assets Discovery * Assets Discovery release notes * Assets Discovery update notes * Data Center Assets and integrations This site uses cookies to improve your browsing experience, perform analytics and research, and conduct advertising." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Performance Analytics KPI. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets Discovery | Atlassian Support | Atlassian Documentation: https://support.atlassian.com/jira-service-management-cloud/docs/asset-discovery-knowledge-base/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.servicenow.com/community/itom-forum/cmdb-correlation-in-the-event-management/m-p/2498348 | user_generated | Global source-authority exclusion matched: servicenow.com/community Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://mynow.servicenow.com/now/best-practices/assets/cmdb-lifecycle-stage-and-status | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.servicenow.com/bundle/paris-it-service-management/page/product/problem-management/concept/c_GatherProblemData.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.servicenow.com/bundle/sandiego-security-management/page/product/security-incident-response/task/manual-si-creation-catalog.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |

## Source appendix

- https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html
- https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle
- https://support.atlassian.com/jira-service-management-cloud/docs/asset-discovery-knowledge-base/
- https://confluence.atlassian.com/spaces/SERVICEDESKSERVER/pages/1528531093/Assets+-+ServiceNow+Integration

## Coverage and handoff

Coverage becomes 600 reviewed / 27 unreviewed / 1800 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 complete 71/71; T10 in progress 56/73. Batch 99 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
