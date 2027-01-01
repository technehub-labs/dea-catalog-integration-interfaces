# CR-024 T8 register batch 57 findings: records 1-6 in register order

Review date: 2027-01-02. Scope: T8 register batch 57.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 16 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.
- Batch 56's earlier do-not-start-T7 handoff is superseded by the user's 2027-01-02 authorization for all remaining T7-T10 reviews.

## Record assessments

### Claim Assignment & Routing

- Interface: `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-assignment-routing`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Claims Intake & Adjudication sub-system of a Claims Management System: Assign claim handler by workload rules.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common claim assignment and routing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. GW-CC-002 retains 2 global memberships across pinned interfaces; DCT-CC-002 retains 2 global memberships across pinned interfaces; SPN-CC-002 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Guidewire Software / GW-CC-002**: `unsupported`. The complete first-party Guidewire Software read was reviewed for Claim Assignment & Routing and does not substantiate that scoped capability. Source-scope sentence: "## Assignment options An activity can be assigned through Cloud API in the following ways: * To a specific group and user in that group * To a specific group only (and then ClaimCenter uses assignment rules to select a user in that group) * To a specific group and queue * To the claim owner * By re-running the activity assignment rules * This can be appropriate if you have modified the activity since the last time assignment rules were run and the modification might affect who the activity would be assigned to." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Guidewire Software evidence is qualified against the generic declared system reference for Claim Assignment & Routing. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assigning activities: https://docs.guidewire.com/cloud/cc/202511/cloudapibf/cloudAPI/topics/141-Framework/01_activities/c_assigning-activities.html

  - **Duck Creek Technologies / DCT-CC-002**: `capability_only`. The saved first-party Duck Creek Technologies source states: "## About Claimatic Claimatic is a SaaS-based intelligent automated claims triage, routing, and assignment technology that instantly matches claims with optimal internal and external claims handling resources." This substantiates only the named product capability adjacent to Claim Assignment & Routing, not the generic declared system boundary.
    - Limit: The named Duck Creek Technologies evidence is qualified against the generic declared system reference for Claim Assignment & Routing. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Partner: Claimatic - Duck Creek: https://www.duckcreek.com/partner/claimatic/

  - **Sapiens International / SPN-CC-002**: `unsupported`. The complete first-party Sapiens International read was reviewed for Claim Assignment & Routing and does not substantiate that scoped capability. Source-scope sentence: "## Benefits: * Automated data collection and claim assignment results in lower expenses and settlement costs * Incorporates predictive models for initial severity assessment and automated fraud detection * Vigorous case management and loss prevention functionality * Automated workload balancing ### Seamless Efficiency Claims automation with configurable dashboards and an intuitive UI that improve claimant and adjuster experiences." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sapiens International evidence is qualified against the generic declared system reference for Claim Assignment & Routing. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Insurance Claims Management & Automation Software | Sapiens: https://sapiens.com/us/property-and-casualty/claimspro/

### Claim Closure & Coding

- Interface: `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-closure-coding`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Claims Intake & Adjudication sub-system of a Claims Management System: Close claims with outcome and cause coding.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common claim closure and coding resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Guidewire Software / GW-CC-007**: `unsupported`. The complete first-party Guidewire Software read was reviewed for Claim Closure & Coding and does not substantiate that scoped capability. Source-scope sentence: "## Assignment options An activity can be assigned through Cloud API in the following ways: * To a specific group and user in that group * To a specific group only (and then ClaimCenter uses assignment rules to select a user in that group) * To a specific group and queue * To the claim owner * By re-running the activity assignment rules * This can be appropriate if you have modified the activity since the last time assignment rules were run and the modification might affect who the activity would be assigned to." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Guidewire Software evidence is qualified against the generic declared system reference for Claim Closure & Coding. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assigning activities: https://docs.guidewire.com/cloud/cc/202511/cloudapibf/cloudAPI/topics/141-Framework/01_activities/c_assigning-activities.html

  - **Duck Creek Technologies / DCT-CC-007**: `unsupported`. The complete first-party Duck Creek Technologies read was reviewed for Claim Closure & Coding and does not substantiate that scoped capability. Source-scope sentence: "Read the News LEADER Leader in the Magic Quadrant for SaaS P&C Insurance Core Platforms, North America, 2025 Luminary Luminary in North America with two XCelent Awards in Advanced Technology and Breadth of Functionality Leader Core transformations Leader Strategic insights Leader Leader in AI Enabled Claims Core Products ## The Core Systems Powering P&C Insurance Connect claims, policy, billing, payments, and data to improve visibility, accelerate decisions, and simplify operations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Duck Creek Technologies evidence is qualified against the generic declared system reference for Claim Closure & Coding. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Management Software & Insurance Claims Management System | Duck Creek: https://www.duckcreek.com/product/claims-management-software/

  - **Sapiens International / SPN-CC-007**: `unsupported`. The complete first-party Sapiens International read was reviewed for Claim Closure & Coding and does not substantiate that scoped capability. Source-scope sentence: "## Benefits: * Automated data collection and claim assignment results in lower expenses and settlement costs * Incorporates predictive models for initial severity assessment and automated fraud detection * Vigorous case management and loss prevention functionality * Automated workload balancing ### Seamless Efficiency Claims automation with configurable dashboards and an intuitive UI that improve claimant and adjuster experiences." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sapiens International evidence is qualified against the generic declared system reference for Claim Closure & Coding. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Insurance Claims Management & Automation Software | Sapiens: https://sapiens.com/us/property-and-casualty/claimspro/

### Claim Exposure & Coverage Evaluation

- Interface: `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-exposure-coverage-evaluation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Claims Intake & Adjudication sub-system of a Claims Management System: Record claim exposures and coverage evaluation.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common claim exposure and coverage evaluation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Guidewire Software / GW-CC-006**: `unsupported`. The complete first-party Guidewire Software read was reviewed for Claim Exposure & Coverage Evaluation and does not substantiate that scoped capability. Source-scope sentence: "Command** ```java GET /common/v1/activities/cc:301/assignees ``` Java **Response** ```java { "count": 16, "data": [ { "attributes": { "autoAssign": true, "name": "Use automated assignment" } }, { "attributes": { "claimOwner": true, "name": "Claim/Exposure Owner" } }, { "attributes": { "groupId": "demo_sample:31", "name": "Sue Smith (Auto1 - TeamA)", "userId": "demo_sample:2" } }, { "attributes": { "groupId": "demo_sample:31", "name": "Andy Applegate (Auto1 - TeamA)", "userId": "demo_sample:1" } }, ..." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Guidewire Software evidence is qualified against the generic declared system reference for Claim Exposure & Coverage Evaluation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assigning activities: https://docs.guidewire.com/cloud/cc/202511/cloudapibf/cloudAPI/topics/141-Framework/01_activities/c_assigning-activities.html

  - **Duck Creek Technologies / DCT-CC-006**: `unsupported`. The complete first-party Duck Creek Technologies read was reviewed for Claim Exposure & Coverage Evaluation and does not substantiate that scoped capability. Source-scope sentence: "Read the News LEADER Leader in the Magic Quadrant for SaaS P&C Insurance Core Platforms, North America, 2025 Luminary Luminary in North America with two XCelent Awards in Advanced Technology and Breadth of Functionality Leader Core transformations Leader Strategic insights Leader Leader in AI Enabled Claims Core Products ## The Core Systems Powering P&C Insurance Connect claims, policy, billing, payments, and data to improve visibility, accelerate decisions, and simplify operations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Duck Creek Technologies evidence is qualified against the generic declared system reference for Claim Exposure & Coverage Evaluation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Management Software & Insurance Claims Management System | Duck Creek: https://www.duckcreek.com/product/claims-management-software/

  - **Sapiens International / SPN-CC-006**: `unsupported`. The complete first-party Sapiens International read was reviewed for Claim Exposure & Coverage Evaluation and does not substantiate that scoped capability. Source-scope sentence: "## Benefits: * Identify and prevent fraud and reduce claims leakage * Gather and track data, documents and activities * Store all case-related information and communications in a central repository ### CAT Management Proactive management of exposure and responsive service to policyholders in catastrophic events." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sapiens International evidence is qualified against the generic declared system reference for Claim Exposure & Coverage Evaluation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Insurance Claims Management & Automation Software | Sapiens: https://sapiens.com/us/property-and-casualty/claimspro/

### Claim Fraud Detection

- Interface: `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-fraud-detection`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Claims Intake & Adjudication sub-system of a Claims Management System: Screens claims for fraud indicators before adjudication.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common claim fraud detection resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. GW-CC-002 retains 2 global memberships across pinned interfaces; DCT-CC-002 retains 2 global memberships across pinned interfaces; SPN-CC-002 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Guidewire Software / GW-CC-002**: `unsupported`. The complete first-party Guidewire Software read was reviewed for Claim Fraud Detection and does not substantiate that scoped capability. Source-scope sentence: "## Assignment options An activity can be assigned through Cloud API in the following ways: * To a specific group and user in that group * To a specific group only (and then ClaimCenter uses assignment rules to select a user in that group) * To a specific group and queue * To the claim owner * By re-running the activity assignment rules * This can be appropriate if you have modified the activity since the last time assignment rules were run and the modification might affect who the activity would be assigned to." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Guidewire Software evidence is qualified against the generic declared system reference for Claim Fraud Detection. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assigning activities: https://docs.guidewire.com/cloud/cc/202511/cloudapibf/cloudAPI/topics/141-Framework/01_activities/c_assigning-activities.html

  - **Duck Creek Technologies / DCT-CC-002**: `unsupported`. The complete first-party Duck Creek Technologies read was reviewed for Claim Fraud Detection and does not substantiate that scoped capability. Source-scope sentence: "Read the News LEADER Leader in the Magic Quadrant for SaaS P&C Insurance Core Platforms, North America, 2025 Luminary Luminary in North America with two XCelent Awards in Advanced Technology and Breadth of Functionality Leader Core transformations Leader Strategic insights Leader Leader in AI Enabled Claims Core Products ## The Core Systems Powering P&C Insurance Connect claims, policy, billing, payments, and data to improve visibility, accelerate decisions, and simplify operations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Duck Creek Technologies evidence is qualified against the generic declared system reference for Claim Fraud Detection. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Management Software & Insurance Claims Management System | Duck Creek: https://www.duckcreek.com/product/claims-management-software/

  - **Sapiens International / SPN-CC-002**: `capability_only`. The saved first-party Sapiens International source states: "## Benefits: * Automated data collection and claim assignment results in lower expenses and settlement costs * Incorporates predictive models for initial severity assessment and automated fraud detection * Vigorous case management and loss prevention functionality * Automated workload balancing ### Seamless Efficiency Claims automation with configurable dashboards and an intuitive UI that improve claimant and adjuster experiences." This substantiates only the named product capability adjacent to Claim Fraud Detection, not the generic declared system boundary.
    - Limit: The named Sapiens International evidence is qualified against the generic declared system reference for Claim Fraud Detection. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Insurance Claims Management & Automation Software | Sapiens: https://sapiens.com/us/property-and-casualty/claimspro/

### Claim Payment Issuance

- Interface: `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-payment-issuance`.
- Declared boundary: `file-transfer` / `external-customer` / `batch`; Declared consumer class external-customer; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Claims Intake & Adjudication sub-system of a Claims Management System: Issue claim payments via EFT or check.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common claim payment issuance resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Guidewire Software / GW-CC-004**: `unsupported`. The complete first-party Guidewire Software read was reviewed for Claim Payment Issuance and does not substantiate that scoped capability. Source-scope sentence: "## Assignment options An activity can be assigned through Cloud API in the following ways: * To a specific group and user in that group * To a specific group only (and then ClaimCenter uses assignment rules to select a user in that group) * To a specific group and queue * To the claim owner * By re-running the activity assignment rules * This can be appropriate if you have modified the activity since the last time assignment rules were run and the modification might affect who the activity would be assigned to." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Guidewire Software evidence is qualified against the generic declared system reference for Claim Payment Issuance. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assigning activities: https://docs.guidewire.com/cloud/cc/202511/cloudapibf/cloudAPI/topics/141-Framework/01_activities/c_assigning-activities.html

  - **Duck Creek Technologies / DCT-CC-004**: `unsupported`. The complete first-party Duck Creek Technologies read was reviewed for Claim Payment Issuance and does not substantiate that scoped capability. Source-scope sentence: "Read the News LEADER Leader in the Magic Quadrant for SaaS P&C Insurance Core Platforms, North America, 2025 Luminary Luminary in North America with two XCelent Awards in Advanced Technology and Breadth of Functionality Leader Core transformations Leader Strategic insights Leader Leader in AI Enabled Claims Core Products ## The Core Systems Powering P&C Insurance Connect claims, policy, billing, payments, and data to improve visibility, accelerate decisions, and simplify operations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Duck Creek Technologies evidence is qualified against the generic declared system reference for Claim Payment Issuance. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Management Software & Insurance Claims Management System | Duck Creek: https://www.duckcreek.com/product/claims-management-software/

  - **Sapiens International / SPN-CC-004**: `unsupported`. The complete first-party Sapiens International read was reviewed for Claim Payment Issuance and does not substantiate that scoped capability. Source-scope sentence: "## Benefits: * Automated data collection and claim assignment results in lower expenses and settlement costs * Incorporates predictive models for initial severity assessment and automated fraud detection * Vigorous case management and loss prevention functionality * Automated workload balancing ### Seamless Efficiency Claims automation with configurable dashboards and an intuitive UI that improve claimant and adjuster experiences." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sapiens International evidence is qualified against the generic declared system reference for Claim Payment Issuance. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Insurance Claims Management & Automation Software | Sapiens: https://sapiens.com/us/property-and-casualty/claimspro/

### Claim Reserve Estimation

- Interface: `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-reserve-estimation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Claims Intake & Adjudication sub-system of a Claims Management System: Estimate and maintain claim reserves.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common claim reserve estimation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Guidewire Software / GW-CC-003**: `unsupported`. The complete first-party Guidewire Software read was reviewed for Claim Reserve Estimation and does not substantiate that scoped capability. Source-scope sentence: "## Assignment options An activity can be assigned through Cloud API in the following ways: * To a specific group and user in that group * To a specific group only (and then ClaimCenter uses assignment rules to select a user in that group) * To a specific group and queue * To the claim owner * By re-running the activity assignment rules * This can be appropriate if you have modified the activity since the last time assignment rules were run and the modification might affect who the activity would be assigned to." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Guidewire Software evidence is qualified against the generic declared system reference for Claim Reserve Estimation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Assigning activities: https://docs.guidewire.com/cloud/cc/202511/cloudapibf/cloudAPI/topics/141-Framework/01_activities/c_assigning-activities.html

  - **Duck Creek Technologies / DCT-CC-003**: `unsupported`. The complete first-party Duck Creek Technologies read was reviewed for Claim Reserve Estimation and does not substantiate that scoped capability. Source-scope sentence: "Read the News LEADER Leader in the Magic Quadrant for SaaS P&C Insurance Core Platforms, North America, 2025 Luminary Luminary in North America with two XCelent Awards in Advanced Technology and Breadth of Functionality Leader Core transformations Leader Strategic insights Leader Leader in AI Enabled Claims Core Products ## The Core Systems Powering P&C Insurance Connect claims, policy, billing, payments, and data to improve visibility, accelerate decisions, and simplify operations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Duck Creek Technologies evidence is qualified against the generic declared system reference for Claim Reserve Estimation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Management Software & Insurance Claims Management System | Duck Creek: https://www.duckcreek.com/product/claims-management-software/

  - **Sapiens International / SPN-CC-003**: `unsupported`. The complete first-party Sapiens International read was reviewed for Claim Reserve Estimation and does not substantiate that scoped capability. Source-scope sentence: "## Benefits: * Automated data collection and claim assignment results in lower expenses and settlement costs * Incorporates predictive models for initial severity assessment and automated fraud detection * Vigorous case management and loss prevention functionality * Automated workload balancing ### Seamless Efficiency Claims automation with configurable dashboards and an intuitive UI that improve claimant and adjuster experiences." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Sapiens International evidence is qualified against the generic declared system reference for Claim Reserve Estimation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Insurance Claims Management & Automation Software | Sapiens: https://sapiens.com/us/property-and-casualty/claimspro/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://docs.guidewire.com/cloud/cc/202511/cloudapibf/cloudAPI/topics/141-Framework/01_activities/c_assigning-activities.html
- https://www.duckcreek.com/partner/claimatic/
- https://sapiens.com/us/property-and-casualty/claimspro/
- https://www.duckcreek.com/product/claims-management-software/

## Coverage and handoff

Coverage becomes 354 reviewed / 273 unreviewed / 1062 vendor-source rows. Tranche status: T7 not started 0/93; T8 in progress 7/48; T9 in progress 2/71; T10 in progress 3/73. Batch 58 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
