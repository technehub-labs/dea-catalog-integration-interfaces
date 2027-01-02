# CR-024 T10 register batch 97 findings: records 241-246 in register order

Review date: 2027-01-02. Scope: T10 register batch 97.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 1 capability_only / 0 contradictory / 11 unsupported / 6 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Roadmap

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-roadmap`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Serves roadmap timelines across initiatives.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common roadmap resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. JR-ITP-003 retains 4 global memberships across pinned interfaces; AZB-ITP-003 retains 4 global memberships across pinned interfaces; GLB-ITP-003 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-003**: `unsupported`. The complete first-party Atlassian read was reviewed for Roadmap and does not substantiate that scoped capability. Source-scope sentence: "Yes No It wasn't accurate It wasn't clear It wasn't relevant Provide feedback about this article #### In this section * Automation basics #### Related content * Get started with Jira automation * Administer Jira automation * Get started with Jira automation * Jira Data Center automation * Automation For Jira (A4J) Data Center - The ultimate troubleshooting guide * Create Jira automation flows for service request management * Automate work in Jira * Create and configure Jira automation rules * What is Legacy automation?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Roadmap. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-003**: `unsupported`. The complete first-party Microsoft read was reviewed for Roadmap and does not substantiate that scoped capability. Source-scope sentence: "### Bug queries Open a shared query or use the query editor to create useful bug queries, such as the following options: * Active bugs by priority (`State <> Done` or `State <> Closed`) * In Progress bugs (`State = Committed` or `State = Active`) * Bugs to fix for a target release (`Tags Contains RTM`) * Recent bugs, such as bugs opened in the last three weeks (`Created Date > @Today-21`) When you have the queries of interest to your team, create status or trend charts." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Roadmap. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Define, capture, triage, and manage bugs in Azure Boards - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops

  - **GitLab / GLB-ITP-003**: `unavailable`. No complete readable correctly scoped first-party source was saved for Roadmap; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Roadmap. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Saved-Search Index

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-saved-search-index`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Index issues for saved-search queries.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common saved-search index resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-005**: `unsupported`. The complete first-party Atlassian read was reviewed for Saved-Search Index and does not substantiate that scoped capability. Source-scope sentence: "Yes No It wasn't accurate It wasn't clear It wasn't relevant Provide feedback about this article #### In this section * Automation basics #### Related content * Get started with Jira automation * Administer Jira automation * Get started with Jira automation * Jira Data Center automation * Automation For Jira (A4J) Data Center - The ultimate troubleshooting guide * Create Jira automation flows for service request management * Automate work in Jira * Create and configure Jira automation rules * What is Legacy automation?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Saved-Search Index. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Saved-Search Index and does not substantiate that scoped capability. Source-scope sentence: "Documentation index: https://learn.microsoft.com/llms.txt Read in EnglishEdit * * * * * * Note Access to this page requires authorization." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Saved-Search Index. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Set work item automation rules - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/automate-work-item-state-transitions?view=azure-devops

  - **GitLab / GLB-ITP-005**: `unavailable`. No complete readable correctly scoped first-party source was saved for Saved-Search Index; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Saved-Search Index. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Webhook Event

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-webhook-event`.
- Declared boundary: `message-topic` / `internal-machine` / `event-push`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Emit webhook events to listeners.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common webhook event resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-008**: `unsupported`. The complete first-party Atlassian read was reviewed for Webhook Event and does not substantiate that scoped capability. Source-scope sentence: "Triggers will listen for events in Jira, such as when an issue is created or when a field value is changed." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Webhook Event. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-008**: `unsupported`. The complete first-party Microsoft read was reviewed for Webhook Event and does not substantiate that scoped capability. Source-scope sentence: "Learn more Reading mode disabled * * * ## Additional resources Training Module Explore Azure Automation with DevOps - Training Learn how to implement Azure Automation with DevOps using runbooks, webhooks, and PowerShell workflows." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Webhook Event. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Set work item automation rules - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/automate-work-item-state-transitions?view=azure-devops

  - **GitLab / GLB-ITP-008**: `unavailable`. No complete readable correctly scoped first-party source was saved for Webhook Event; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Webhook Event. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Workflow Transition

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-workflow-transition`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Validate workflow transitions and conditions.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common workflow transition resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-002**: `unsupported`. The complete first-party Atlassian read was reviewed for Workflow Transition and does not substantiate that scoped capability. Source-scope sentence: "Ask the community Automation lets you focus on the work that matters, removing the need to perform manual, repetitive tasks by allowing your teams to automate their processes and workflows." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Workflow Transition. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-002**: `unsupported`. The complete first-party Microsoft read was reviewed for Workflow Transition and does not substantiate that scoped capability. Source-scope sentence: "## Next step Use templates to add and update work items ## Related content * Forecast your product backlog * Update your Taskboard Reading mode disabled * * * ## Additional resources Training Learning path DevOps foundations for the transition to agentic DevOps - Training Draft prerequisite inventory of existing modules, copied without content changes." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Workflow Transition. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Define, capture, triage, and manage bugs in Azure Boards - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops

  - **GitLab / GLB-ITP-002**: `unavailable`. No complete readable correctly scoped first-party source was saved for Workflow Transition; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Workflow Transition. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Asset Lifecycle

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-asset-lifecycle`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Manage asset assignment and lifecycle.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common asset lifecycle resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 1 unsupported, 1 unavailable; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-010**: `unavailable`. No complete readable correctly scoped first-party source was saved for Asset Lifecycle; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for Asset Lifecycle. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-010**: `capability_only`. The saved first-party BMC Software source states: "This is a simple example of a service model that will help understand the role of all components that go into making the entire asset lifecycle work." This substantiates only the named product capability adjacent to Asset Lifecycle, not the generic declared system boundary.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for Asset Lifecycle. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-010**: `unsupported`. The complete first-party Atlassian read was reviewed for Asset Lifecycle and does not substantiate that scoped capability. Source-scope sentence: "## Get started with Assets Discovery Here are some pages to get you started: * System requirements * Install Assets Discovery * Update Assets Discovery * Assets Discovery tutorial: starting from scratch * Set up Assets Discovery * Set up Assets Discovery Collector * Set up Assets Discovery Agent * Data collected by Assets Discovery * Import data into Jira Service Management * What are patterns?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Asset Lifecycle. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets Discovery | Atlassian Support | Atlassian Documentation: https://support.atlassian.com/jira-service-management-cloud/docs/asset-discovery-knowledge-base/

### Change Advisory

- Interface: `dea:integration-interface-it-service-management-itsm-platform-it-service-management-change-advisory`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the IT Service Management sub-system of a IT Service Management (ITSM) Platform: Detect change request scheduling conflicts; Route change approvals via CAB workflow.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common change advisory resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **ServiceNow / SNW-ITSM-003**: `unavailable`. No complete readable correctly scoped first-party source was saved for Change Advisory; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named ServiceNow evidence is qualified against the generic declared system reference for Change Advisory. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html

  - **BMC Software / BMC-ITSM-003**: `unsupported`. The complete first-party BMC Software read was reviewed for Change Advisory and does not substantiate that scoped capability. Source-scope sentence: "The following image roughly shows a representation of the IT Service Management environment: After a functioning system has been established then considerations for keeping the CMDB updated from the IT Environment will need to be made.For example, every time that Apache JAMES is updated, are Change Coordinators required to update all of the CI details for the servers and software?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named BMC Software evidence is qualified against the generic declared system reference for Change Advisory. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Asset lifecycle - Helix Documentation: https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle

  - **Atlassian / ATL-ITSM-003**: `unsupported`. The complete first-party Atlassian read was reviewed for Change Advisory and does not substantiate that scoped capability. Source-scope sentence: "Import the data automatically into Assets and use Jira to relate Incidents, Problems and Change Requests to all your CIs." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Change Advisory. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assets - ServiceNow Integration | Jira Service Management Data Center 11.3 | Atlassian Documentation: https://confluence.atlassian.com/spaces/SERVICEDESKSERVER/pages/1528531093/Assets+-+ServiceNow+Integration

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.gitlab.com/user/project/wiki/wiki_for_planning/ | wrong_product | No required product-variant phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://www.servicenow.com/community/itom-forum/cmdb-correlation-in-the-event-management/m-p/2498348 | user_generated | Global source-authority exclusion matched: servicenow.com/community Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.gitlab.com/tutorials/scrum_events/ | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://mynow.servicenow.com/now/best-practices/assets/cmdb-lifecycle-stage-and-status | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.servicenow.com/bundle/paris-it-service-management/page/product/problem-management/concept/c_GatherProblemData.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.servicenow.com/bundle/sandiego-security-management/page/product/security-incident-response/task/manual-si-creation-catalog.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |

## Source appendix

- https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html
- https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops
- https://docs.gitlab.com/tutorials/scrum_events/
- https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/automate-work-item-state-transitions?view=azure-devops
- https://docs.servicenow.com/bundle/london-it-service-management/page/product/incident-management/concept/incident-management-process.html
- https://docs.bmc.com/xwiki/bin/view/Service-Management/IT-Service-Management/BMC-Helix-CMDB/ac233/Getting-started/Best-practices-for-BMC-Helix-CMDB/Asset-lifecycle
- https://support.atlassian.com/jira-service-management-cloud/docs/asset-discovery-knowledge-base/
- https://confluence.atlassian.com/spaces/SERVICEDESKSERVER/pages/1528531093/Assets+-+ServiceNow+Integration

## Coverage and handoff

Coverage becomes 594 reviewed / 33 unreviewed / 1782 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 complete 71/71; T10 in progress 50/73. Batch 98 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
