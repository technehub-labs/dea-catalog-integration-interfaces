# CR-024 T10 register batch 96 findings: records 235-240 in register order

Review date: 2027-01-02. Scope: T10 register batch 96.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 10 unsupported / 6 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Automation Rule

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-automation-rule`.
- Declared boundary: `message-topic` / `internal-machine` / `event-push`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Trigger automation rules on events.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common automation rule resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-006**: `capability_only`. The saved first-party Atlassian source states: "Learn how to run rules as another user ### Rule status You can view the status of an automation rule to identify if the rule is currently active or not." This substantiates only the named product capability adjacent to Automation Rule, not the generic declared system boundary.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Automation Rule. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-006**: `capability_only`. The saved first-party Microsoft source states: "## Use AI to automate work item state transitions You can use AI assistance through the Azure DevOps MCP Server to help you configure and troubleshoot work item automation rules." This substantiates only the named product capability adjacent to Automation Rule, not the generic declared system boundary.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Automation Rule. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Set work item automation rules - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/automate-work-item-state-transitions?view=azure-devops

  - **GitLab / GLB-ITP-006**: `unavailable`. No complete readable correctly scoped first-party source was saved for Automation Rule; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Automation Rule. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Board & Sprint Planning

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-board-sprint-planning`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Calculate sprint scope and burndown on boards; Rank backlog items for prioritization.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common board and sprint planning resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. JR-ITP-003 retains 4 global memberships across pinned interfaces; AZB-ITP-003 retains 4 global memberships across pinned interfaces; GLB-ITP-003 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-003**: `unsupported`. The complete first-party Atlassian read was reviewed for Board & Sprint Planning and does not substantiate that scoped capability. Source-scope sentence: "Yes No It wasn't accurate It wasn't clear It wasn't relevant Provide feedback about this article #### In this section * Automation basics #### Related content * Get started with Jira automation * Administer Jira automation * Get started with Jira automation * Jira Data Center automation * Automation For Jira (A4J) Data Center - The ultimate troubleshooting guide * Create Jira automation flows for service request management * Automate work in Jira * Create and configure Jira automation rules * What is Legacy automation?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Board & Sprint Planning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-003**: `unsupported`. The complete first-party Microsoft read was reviewed for Board & Sprint Planning and does not substantiate that scoped capability. Source-scope sentence: "For more information, see the following articles: * Add columns to your board * Customize a sprint Taskboard * Query changes to a board ### Automate bug reassignment based on workflow state Add custom rules to your Bug work item type to automate actions." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Board & Sprint Planning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Define, capture, triage, and manage bugs in Azure Boards - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops

  - **GitLab / GLB-ITP-003**: `unavailable`. No complete readable correctly scoped first-party source was saved for Board & Sprint Planning; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Board & Sprint Planning. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Cross-Issue Link

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-cross-issue-link`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Links issues across projects for dependency tracking.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common cross-issue link resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. JR-ITP-003 retains 4 global memberships across pinned interfaces; AZB-ITP-003 retains 4 global memberships across pinned interfaces; GLB-ITP-003 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-003**: `unsupported`. The complete first-party Atlassian read was reviewed for Cross-Issue Link and does not substantiate that scoped capability. Source-scope sentence: "This means that when using automation, actions often need to apply not only to the source issue that triggered the rule, but also to any issues that are related to the source issue." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Cross-Issue Link. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-003**: `unsupported`. The complete first-party Microsoft read was reviewed for Cross-Issue Link and does not substantiate that scoped capability. Source-scope sentence: "Bug work items include all the standard work item features plus: * **Flexible tracking options** - each team chooses whether to track bugs as requirements or as tasks * **Test tool integration** - capture bugs directly from Test Runner and the Test & Feedback extension * **Cross-service linking** - link bugs to builds, releases, commits, and pull requests For an overview of standard work item features, see About work items and work item types." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Cross-Issue Link. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Define, capture, triage, and manage bugs in Azure Boards - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops

  - **GitLab / GLB-ITP-003**: `unavailable`. No complete readable correctly scoped first-party source was saved for Cross-Issue Link; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Cross-Issue Link. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Issue Creation

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-issue-creation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Create issues with project field schemes.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common issue creation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-001**: `unsupported`. The complete first-party Atlassian read was reviewed for Issue Creation and does not substantiate that scoped capability. Source-scope sentence: "This means that when using automation, actions often need to apply not only to the source issue that triggered the rule, but also to any issues that are related to the source issue." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Issue Creation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-001**: `unsupported`. The complete first-party Microsoft read was reviewed for Issue Creation and does not substantiate that scoped capability. Source-scope sentence: "To change tag creation permissions, set the **Create tag definition** permission at the project level." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Issue Creation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Define, capture, triage, and manage bugs in Azure Boards - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops

  - **GitLab / GLB-ITP-001**: `unavailable`. No complete readable correctly scoped first-party source was saved for Issue Creation; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Issue Creation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Permission Scheme

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-permission-scheme`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Enforce permission schemes on projects.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common permission scheme resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-004**: `unsupported`. The complete first-party Atlassian read was reviewed for Permission Scheme and does not substantiate that scoped capability. Source-scope sentence: "For example, if your rule includes a *Comment issue* action, then the rule actor must have the Add comment permission, otherwise the rule will result in an error." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Permission Scheme. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Get started with Jira automation | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html

  - **Microsoft / AZB-ITP-004**: `unsupported`. The complete first-party Microsoft read was reviewed for Permission Scheme and does not substantiate that scoped capability. Source-scope sentence: "Permissions** | To configure work item automation rules for your team: Team Administrator role or member of the **Project Administrators** group." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Permission Scheme. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Set work item automation rules - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/automate-work-item-state-transitions?view=azure-devops

  - **GitLab / GLB-ITP-004**: `unavailable`. No complete readable correctly scoped first-party source was saved for Permission Scheme; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Permission Scheme. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

### Project Template

- Interface: `dea:integration-interface-issue-tracking-platform-issue-tracking-planning-project-template`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Issue Tracking & Planning sub-system of a Issue Tracking Platform: Provides project templates and configuration schemes.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common project template resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. JR-ITP-003 retains 4 global memberships across pinned interfaces; AZB-ITP-003 retains 4 global memberships across pinned interfaces; GLB-ITP-003 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Atlassian / JR-ITP-003**: `unsupported`. The complete first-party Atlassian read was reviewed for Project Template and does not substantiate that scoped capability. Source-scope sentence: "Your rule can run across: * a **Single project** * a selection of **Multiple projects** * **all projects** in your Jira instance * Whether or not to **Allow rule trigger.** * **Allow rule trigger** to specify whether or not actions in a rule can trigger other rules." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Atlassian evidence is qualified against the generic declared system reference for Project Template. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Create and edit Jira automation rules | Automation for Jira Cloud and Data Center | Atlassian Documentation: https://confluence.atlassian.com/automation/create-and-edit-jira-automation-rules-1141480599.html

  - **Microsoft / AZB-ITP-003**: `unsupported`. The complete first-party Microsoft read was reviewed for Project Template and does not substantiate that scoped capability. Source-scope sentence: "Access levels | \- Project member **To add new tags or follow pull requests**: At least **Basic** **To view or follow work items**: At least **Stakeholder** **To send emails with work items**: Must be a member of the **Contributors** group | Note * Assign **Stakeholder** access to members who want to review progress and discuss work items but don't contribute to code." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Project Template. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Define, capture, triage, and manage bugs in Azure Boards - Azure Boards: https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops

  - **GitLab / GLB-ITP-003**: `unavailable`. No complete readable correctly scoped first-party source was saved for Project Template; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named GitLab evidence is qualified against the generic declared system reference for Project Template. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.gitlab.com/tutorials/scrum_events/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.gitlab.com/user/project/wiki/wiki_for_planning/ | wrong_product | No required product-variant phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |
| https://docs.gitlab.com/tutorials/scrum_events/ | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |

## Source appendix

- https://confluence.atlassian.com/automation/get-started-with-jira-automation-993924596.html
- https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/automate-work-item-state-transitions?view=azure-devops
- https://docs.gitlab.com/tutorials/scrum_events/
- https://learn.microsoft.com/en-us/azure/devops/boards/backlogs/manage-bugs?view=azure-devops
- https://confluence.atlassian.com/automation/create-and-edit-jira-automation-rules-1141480599.html

## Coverage and handoff

Coverage becomes 588 reviewed / 39 unreviewed / 1764 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 complete 71/71; T10 in progress 44/73. Batch 97 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
