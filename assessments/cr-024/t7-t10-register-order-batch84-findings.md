# CR-024 T8 register batch 84 findings: records 163-168 in register order

Review date: 2027-01-02. Scope: T8 register batch 84.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 1 capability_only / 0 contradictory / 17 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 6 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Patient Education Content

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-patient-engagement-population-health-patient-education-content`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Patient Engagement & Population Health sub-system of a Electronic Health Record (EHR) System: Delivers patient education content through the portal.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common patient education content resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EP-PEH-001 retains 4 global memberships across pinned interfaces; OH-PEH-001 retains 4 global memberships across pinned interfaces; MDT-PEH-001 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-PEH-001**: `unsupported`. The complete first-party Epic Systems read was reviewed for Patient Education Content and does not substantiate that scoped capability. Source-scope sentence: "Patient Financial Experience details → MyChart Bedside Patients in the hospital use MyChart Bedside for real-time access to their health information, care plan, members of their care team, education, and more." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Patient Education Content. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Experience | Epic: https://www.epic.com/software/patient-experience/

  - **Oracle Health / OH-PEH-001**: `unsupported`. The complete first-party Oracle Health read was reviewed for Patient Education Content and does not substantiate that scoped capability. Source-scope sentence: "It includes secure messaging between the patient and clinician, direct-book appointment scheduling, the ability to view, download, and transmit lab results, prescription refills, and patient education resources." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Patient Education Content. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Health Patient Portal: https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf

  - **MEDITECH / MDT-PEH-001**: `unsupported`. The complete first-party MEDITECH read was reviewed for Patient Education Content and does not substantiate that scoped capability. Source-scope sentence: "## Meet patients wherever they are with familiar, easy-to-use technology With solutions like the **MyHealth** patient portal and Expanse Patient Connect, patients benefit from: * ### Self-service appointment management Minimize friction and reduce office wait times by scheduling appointments and completing pre-visit questionnaires online when and where it is most convenient for them." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Patient Education Content. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Empowerment: https://ehr.meditech.com/ehr-solutions/patient-empowerment

### Patient Portal Messaging

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-patient-engagement-population-health-patient-portal-messaging`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Patient Engagement & Population Health sub-system of a Electronic Health Record (EHR) System: Deliver patient portal secure messaging.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common patient portal messaging resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EP-PEH-001 retains 4 global memberships across pinned interfaces; OH-PEH-001 retains 4 global memberships across pinned interfaces; MDT-PEH-001 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-PEH-001**: `unsupported`. The complete first-party Epic Systems read was reviewed for Patient Portal Messaging and does not substantiate that scoped capability. Source-scope sentence: "Read the full article from HealthLeaders Media → Skip the Call: Patients Use Two-Way Texts to Schedule Visits and Pay Bills Rush uses Epic’s Hello World for two-way text messaging so patients can reschedule visits, accept earlier appointment offers, and pay bills by text." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Patient Portal Messaging. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Experience | Epic: https://www.epic.com/software/patient-experience/

  - **Oracle Health / OH-PEH-001**: `unsupported`. The complete first-party Oracle Health read was reviewed for Patient Portal Messaging and does not substantiate that scoped capability. Source-scope sentence: "2 Solution Brief / Oracle Health Patient Portal / Version 2.1 1671707978_Oracle Health Patient Portal Solution Brief_v5_July2023 Copyright© 2023 Oracle and/or its affiliates Consumer Experience | Digital Front Door" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Patient Portal Messaging. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Health Patient Portal: https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf

  - **MEDITECH / MDT-PEH-001**: `unsupported`. The complete first-party MEDITECH read was reviewed for Patient Portal Messaging and does not substantiate that scoped capability. Source-scope sentence: "## Meet patients wherever they are with familiar, easy-to-use technology With solutions like the **MyHealth** patient portal and Expanse Patient Connect, patients benefit from: * ### Self-service appointment management Minimize friction and reduce office wait times by scheduling appointments and completing pre-visit questionnaires online when and where it is most convenient for them." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Patient Portal Messaging. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Empowerment: https://ehr.meditech.com/ehr-solutions/patient-empowerment

### Patient Questionnaire & E-Visit

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-patient-engagement-population-health-patient-questionnaire-e-visit`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Patient Engagement & Population Health sub-system of a Electronic Health Record (EHR) System: Triage patient questionnaires and e-visits.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common patient questionnaire and e-visit resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-PEH-003**: `unsupported`. The complete first-party Epic Systems read was reviewed for Patient Questionnaire & E-Visit and does not substantiate that scoped capability. Source-scope sentence: "Read the full article from HealthLeaders Media → Skip the Call: Patients Use Two-Way Texts to Schedule Visits and Pay Bills Rush uses Epic’s Hello World for two-way text messaging so patients can reschedule visits, accept earlier appointment offers, and pay bills by text." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Patient Questionnaire & E-Visit. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Experience | Epic: https://www.epic.com/software/patient-experience/

  - **Oracle Health / OH-PEH-003**: `unsupported`. The complete first-party Oracle Health read was reviewed for Patient Questionnaire & E-Visit and does not substantiate that scoped capability. Source-scope sentence: "2 Solution Brief / Oracle Health Patient Portal / Version 2.1 1671707978_Oracle Health Patient Portal Solution Brief_v5_July2023 Copyright© 2023 Oracle and/or its affiliates Consumer Experience | Digital Front Door" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Patient Questionnaire & E-Visit. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Health Patient Portal: https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf

  - **MEDITECH / MDT-PEH-003**: `capability_only`. The saved first-party MEDITECH source states: "## Meet patients wherever they are with familiar, easy-to-use technology With solutions like the **MyHealth** patient portal and Expanse Patient Connect, patients benefit from: * ### Self-service appointment management Minimize friction and reduce office wait times by scheduling appointments and completing pre-visit questionnaires online when and where it is most convenient for them." This substantiates only the named product capability adjacent to Patient Questionnaire & E-Visit, not the generic declared system boundary.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Patient Questionnaire & E-Visit. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Empowerment: https://ehr.meditech.com/ehr-solutions/patient-empowerment

### Population Health Registry Update

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-patient-engagement-population-health-population-health-registry-update`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Patient Engagement & Population Health sub-system of a Electronic Health Record (EHR) System: Update population health registries.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common population health registry update resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-PEH-002**: `unsupported`. The complete first-party Epic Systems read was reviewed for Population Health Registry Update and does not substantiate that scoped capability. Source-scope sentence: "Remote Patient Monitoring details → Share Everywhere Share Everywhere gives patients the ability to provide a one-time, web-based view of their health record to any provider with internet access, ensuring continuity of care wherever patients go." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Population Health Registry Update. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Experience | Epic: https://www.epic.com/software/patient-experience/

  - **Oracle Health / OH-PEH-002**: `unsupported`. The complete first-party Oracle Health read was reviewed for Population Health Registry Update and does not substantiate that scoped capability. Source-scope sentence: "Improve engagement with your population As consumers continue to expect more from a health system, is your organization poised to meet your population’s needs?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Population Health Registry Update. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Health Patient Portal: https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf

  - **MEDITECH / MDT-PEH-002**: `unsupported`. The complete first-party MEDITECH read was reviewed for Population Health Registry Update and does not substantiate that scoped capability. Source-scope sentence: "Staff and patients love it." > > Angela Soliday, MSN, RN-BC > > Director of Information Services * * * ## Drive a deeper connection to patient health and wellness With Expanse Patient Connect, you can reach specific members of your patient population through their preferred channel, manage chronic diseases, and promote wellness with actionable messages to pre-selected patients." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Population Health Registry Update. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Expanse Patient Connect: https://ehr.meditech.com/ehr-solutions/expanse-patient-connect

### Charge Capture

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-charge-capture`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Captures billable charges at the point of care.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common charge capture resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EP-RVC-003 retains 3 global memberships across pinned interfaces; OH-RVC-003 retains 3 global memberships across pinned interfaces; WYS-RVC-003 retains 3 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-003**: `unsupported`. The complete first-party Epic Systems read was reviewed for Charge Capture and does not substantiate that scoped capability. Source-scope sentence: "Current integrations include * AMERISOURCE BERGEN * Cardinal Health WaveMark * CenterX * Change Healthcare * COVERMYMEDS * Fred IT Group * McKesson * Morris & Dickson * Optum * OptumRx (Catamaran) * Relay Health * Rx Linc * SURESCRIPTS ### Outgoing Health Care Claims for Institutional, Professional, and Dental Services read the spec This outgoing batch interface sends insurance claim information to payers and intermediary systems using industry standard ANSI ASC X12N 837 transactions (institutional, professional and dental)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Charge Capture. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-003**: `unsupported`. The complete first-party Oracle Health read was reviewed for Charge Capture and does not substantiate that scoped capability. Source-scope sentence: "Tell us how to improve * © Oracle * About Oracle * Contact Us * * Products & Services * Terms of Use & Privacy * Cookie Preferences * Ad Choices * * © Oracle" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Charge Capture. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-003**: `unsupported`. The complete first-party Waystar read was reviewed for Charge Capture and does not substantiate that scoped capability. Source-scope sentence: "Check out the success stories below to see just a few examples.** 99.4% clean claim rate for Preferred Home Health Care & Nursing Services Read story $10M in payment lift for Piedmont Read story 98.16% payer acceptance rate for CPA Lab Read story 50% cut in costs for Cincinnati Children’s Watch story 1% average claim denial rate for Healthcare Provider Solutions Read story 44% fewer claims touched manually by Sadler Health Center Read story ## Access a world of possibility in one platform When you work with Waystar, you get more than just a top-rated clearinghouse and expert support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Charge Capture. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

### Charge Routing

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-charge-routing`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Route charges from clinical activities to billing.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common charge routing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-002**: `unsupported`. The complete first-party Epic Systems read was reviewed for Charge Routing and does not substantiate that scoped capability. Source-scope sentence: "Current integrations include * AMERISOURCE BERGEN * Cardinal Health WaveMark * CenterX * Change Healthcare * COVERMYMEDS * Fred IT Group * McKesson * Morris & Dickson * Optum * OptumRx (Catamaran) * Relay Health * Rx Linc * SURESCRIPTS ### Outgoing Health Care Claims for Institutional, Professional, and Dental Services read the spec This outgoing batch interface sends insurance claim information to payers and intermediary systems using industry standard ANSI ASC X12N 837 transactions (institutional, professional and dental)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Charge Routing. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-002**: `unsupported`. The complete first-party Oracle Health read was reviewed for Charge Routing and does not substantiate that scoped capability. Source-scope sentence: "Tell us how to improve * © Oracle * About Oracle * Contact Us * * Products & Services * Terms of Use & Privacy * Cookie Preferences * Ad Choices * * © Oracle" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Charge Routing. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-002**: `unsupported`. The complete first-party Waystar read was reviewed for Charge Routing and does not substantiate that scoped capability. Source-scope sentence: "Check out the success stories below to see just a few examples.** 99.4% clean claim rate for Preferred Home Health Care & Nursing Services Read story $10M in payment lift for Piedmont Read story 98.16% payer acceptance rate for CPA Lab Read story 50% cut in costs for Cincinnati Children’s Watch story 1% average claim denial rate for Healthcare Provider Solutions Read story 44% fewer claims touched manually by Sadler Health Center Read story ## Access a world of possibility in one platform When you work with Waystar, you get more than just a top-rated clearinghouse and expert support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Charge Routing. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://forums.oracle.com/ords/r/apexds/community/q?question=bulk-data-retrieval-of-chargeitem-resources-6686 | user_generated | Global source-authority exclusion matched: forums.oracle.com Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://www.epic.com/software/patient-experience/
- https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf
- https://ehr.meditech.com/ehr-solutions/patient-empowerment
- https://ehr.meditech.com/ehr-solutions/expanse-patient-connect
- https://open.epic.com/Financial/Claims
- https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html
- https://www.waystar.com/our-platform/claim-management/claim-manager/

## Coverage and handoff

Coverage becomes 516 reviewed / 111 unreviewed / 1548 vendor-source rows. Tranche status: T7 in progress 86/93; T8 in progress 31/48; T9 in progress 54/71; T10 in progress 3/73. Batch 85 should review those next 6 records after updated main and green CI are confirmed. 6 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
