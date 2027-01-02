# CR-024 T8 register batch 83 findings: records 157-162 in register order

Review date: 2027-01-02. Scope: T8 register batch 83.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 16 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Patient Admission Discharge Transfer

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-patient-admission-discharge-transfer`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Admit, discharge and transfer patient (ADT).
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common patient admission discharge transfer resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-001**: `unsupported`. The complete first-party Epic Systems read was reviewed for Patient Admission Discharge Transfer and does not substantiate that scoped capability. Source-scope sentence: "## Sign Up to Access Epic on FHIR is a free resource for developers who create apps for use by patients and healthcare organizations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Patient Admission Discharge Transfer. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-001**: `unsupported`. The complete first-party Oracle Health read was reviewed for Patient Admission Discharge Transfer and does not substantiate that scoped capability. Source-scope sentence: "Overview The AllergyIntolerance resource provides the clinical assessment of a patient's allergy or intolerance when exposed to a specific substance, or class of substance, including information about the adverse reaction." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Patient Admission Discharge Transfer. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-001**: `unsupported`. The complete first-party MEDITECH read was reviewed for Patient Admission Discharge Transfer and does not substantiate that scoped capability. Source-scope sentence: "Patient Education at Discharge To close the loop and provide departing or discharged patients with proper instructions regarding their medications, the MEDITECH system gives organizations the ability to assemble a packet of information for patients to take home with them." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Patient Admission Discharge Transfer. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-091: https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf

### Pharmacy Verification

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-pharmacy-verification`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Verify pharmacist medication orders.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common pharmacy verification resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle Health / OH-CHP-006**: `unsupported`. The complete first-party Oracle Health read was reviewed for Pharmacy Verification and does not substantiate that scoped capability. Source-scope sentence: "“CareAware CareView and CareAware Patient Flow enabled us to use and see COVID attributes, so not only did the floor clinicians look at their CareView board and know which patients were positive and which were pending, but radiology, environmental services (EVS), patient transport, and other team members knew patients’ status, in the moment.” Having near real-time information helped teams at The University of Tennessee Medical Center make critical patient flow decisions at any time of day, to maintain bed availability for their community." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Pharmacy Verification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: The University of Tennessee Medical Center optimizes patient throughput and resources: https://www.oracle.com/customers/university-of-tennessee-medical-center/

  - **Epic Systems / EP-CHP-006**: `unsupported`. The complete first-party Epic Systems read was reviewed for Pharmacy Verification and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Pharmacy Verification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **MEDITECH / MDT-CHP-006**: `unsupported`. The complete first-party MEDITECH read was reviewed for Pharmacy Verification and does not substantiate that scoped capability. Source-scope sentence: "As is the case with the eMAR, medications can be documented on PoC either manually or utilizing scanning functionality via MEDITECH’s Bedside Verification (BV)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Pharmacy Verification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Point of Care/Bedside Verification (BV): https://home.meditech.com/en/d/newmeditech/pages/pointofcarebmv.htm

### Population Health Registry

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-population-health-registry`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Declared consumer class internal-analyst; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Stratify populations into population health registries.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common population health registry resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle Health / OH-CHP-004**: `unsupported`. The complete first-party Oracle Health read was reviewed for Population Health Registry and does not substantiate that scoped capability. Source-scope sentence: "After redesigning and automating patient throughput processes in Capacity Management, The University of Tennessee Medical Center logistics center experienced a 51% reduction of hours worked.\[1\] This included a drop from 116 to 56 hours per day.** Capacity Management’s proximity- and rule-driven dispatching algorithm helped the logistics center dispatch team members (transport and EVS) effectively and efficiently based on the prioritized needs of the health system." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Population Health Registry. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: The University of Tennessee Medical Center optimizes patient throughput and resources: https://www.oracle.com/customers/university-of-tennessee-medical-center/

  - **Epic Systems / EP-CHP-004**: `unsupported`. The complete first-party Epic Systems read was reviewed for Population Health Registry and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Population Health Registry. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **MEDITECH / MDT-CHP-004**: `unsupported`. The complete first-party MEDITECH read was reviewed for Population Health Registry and does not substantiate that scoped capability. Source-scope sentence: "Beyond enhancing patient safety and operational efficiency, this system will serve as the digital foundation for long-term innovation and scalable, data-driven care across our network." **Pat Cronin** CIO UPMC Ireland Ireland "By connecting every part of the patient journey through a single, secure electronic health record, we are creating a system that is safer, faster, and more efficient." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Population Health Registry. It does not establish the declared file-transfer internal-analyst batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: MEDITECH in the UK and Ireland: https://home.meditech.com/en/d/uk/pages/epr.htm

### Radiology Scheduling

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-radiology-scheduling`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Schedule radiology imaging orders.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common radiology scheduling resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-007**: `unsupported`. The complete first-party Epic Systems read was reviewed for Radiology Scheduling and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Radiology Scheduling. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-007**: `unsupported`. The complete first-party Oracle Health read was reviewed for Radiology Scheduling and does not substantiate that scoped capability. Source-scope sentence: "This code may be for a substance or pharmaceutical product that is considered responsible for the adverse reaction risk (for example, Latex), an allergy or intolerance condition (for example, Latex allergy), or a negated or excluded code for a specific substance or class (for example, No latex allergy) or a general or categorical negated statement (for example, No known allergy, No known drug allergies)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Radiology Scheduling. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-007**: `unsupported`. The complete first-party MEDITECH read was reviewed for Radiology Scheduling and does not substantiate that scoped capability. Source-scope sentence: "This investment ensures that our clinicians and staff have access to the tools and information they need to deliver access to care to communities across the island of Ireland.** This is another step in delivering life-changing medicine together." **Eamonn Fitzgerald** Managing Director UPMC Ireland Ireland "From a patient point of view, **\[Expanse\] has definitely improved safety**, because you have all the information there when it's needed." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Radiology Scheduling. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: MEDITECH in the UK and Ireland: https://home.meditech.com/en/d/uk/pages/departmentalsystems.htm

### Appointment Self-Scheduling

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-patient-engagement-population-health-appointment-self-scheduling`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Patient Engagement & Population Health sub-system of a Electronic Health Record (EHR) System: Lets patients schedule and manage appointments online.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common appointment self-scheduling resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unsupported; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EP-PEH-001 retains 4 global memberships across pinned interfaces; OH-PEH-001 retains 4 global memberships across pinned interfaces; MDT-PEH-001 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-PEH-001**: `capability_only`. The saved first-party Epic Systems source states: "Decision Support Guide patients and schedulers to the appointment that’s the best fit with intelligent decision support that takes into account guardrails like sequencing, clinical needs, patient preferences, and provider attributes Decision Support details → Patient Self-Scheduling New and existing patients can schedule appointments online-with or without a MyChart account." This substantiates only the named product capability adjacent to Appointment Self-Scheduling, not the generic declared system boundary.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Appointment Self-Scheduling. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Appointment Scheduling | Epic: https://www.epic.com/software/appointment-scheduling/

  - **Oracle Health / OH-PEH-001**: `unsupported`. The complete first-party Oracle Health read was reviewed for Appointment Self-Scheduling and does not substantiate that scoped capability. Source-scope sentence: "It includes secure messaging between the patient and clinician, direct-book appointment scheduling, the ability to view, download, and transmit lab results, prescription refills, and patient education resources." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Appointment Self-Scheduling. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Health Patient Portal: https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf

  - **MEDITECH / MDT-PEH-001**: `capability_only`. The saved first-party MEDITECH source states: "## Meet patients wherever they are with familiar, easy-to-use technology With solutions like the **MyHealth** patient portal and Expanse Patient Connect, patients benefit from: * ### Self-service appointment management Minimize friction and reduce office wait times by scheduling appointments and completing pre-visit questionnaires online when and where it is most convenient for them." This substantiates only the named product capability adjacent to Appointment Self-Scheduling, not the generic declared system boundary.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Appointment Self-Scheduling. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Empowerment: https://ehr.meditech.com/ehr-solutions/patient-empowerment

### Care Team Messaging

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-patient-engagement-population-health-care-team-messaging`.
- Declared boundary: `message-topic` / `internal-application` / `event-push`; Declared consumer class internal-application; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Service contract of the Patient Engagement & Population Health sub-system of a Electronic Health Record (EHR) System: Coordinates secure messages between patients and care teams.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common care team messaging resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EP-PEH-001 retains 4 global memberships across pinned interfaces; OH-PEH-001 retains 4 global memberships across pinned interfaces; MDT-PEH-001 retains 4 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-PEH-001**: `unsupported`. The complete first-party Epic Systems read was reviewed for Care Team Messaging and does not substantiate that scoped capability. Source-scope sentence: "Patient Financial Experience details → MyChart Bedside Patients in the hospital use MyChart Bedside for real-time access to their health information, care plan, members of their care team, education, and more." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Care Team Messaging. It does not establish the declared message-topic internal-application event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Experience | Epic: https://www.epic.com/software/patient-experience/

  - **Oracle Health / OH-PEH-001**: `unsupported`. The complete first-party Oracle Health read was reviewed for Care Team Messaging and does not substantiate that scoped capability. Source-scope sentence: "Meet patients where they are The Oracle Health Patient Portal enables people to access education, receive appointment reminders, and have the ability to communicate with their clinical care team." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Care Team Messaging. It does not establish the declared message-topic internal-application event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Oracle Health Patient Portal: https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf

  - **MEDITECH / MDT-PEH-001**: `unsupported`. The complete first-party MEDITECH read was reviewed for Care Team Messaging and does not substantiate that scoped capability. Source-scope sentence: "#### Stay Informed During Hospital Admissions The current stay dashboard provides real-time updates on surgical status, patient room/location, and assigned care team, allowing caregivers and family members to check in from anywhere." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Care Team Messaging. It does not establish the declared message-topic internal-application event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Patient Empowerment: https://ehr.meditech.com/ehr-solutions/patient-empowerment

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.oracle.com/webfolder/community/oraclehealth/roadmaps/3241348418ClinicalOperations.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://fhir.epic.com/
- https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html
- https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf
- https://www.oracle.com/customers/university-of-tennessee-medical-center/
- https://home.meditech.com/en/d/newmeditech/pages/pointofcarebmv.htm
- https://home.meditech.com/en/d/uk/pages/epr.htm
- https://home.meditech.com/en/d/uk/pages/departmentalsystems.htm
- https://www.epic.com/software/appointment-scheduling/
- https://www.oracle.com/a/ocom/docs/industries/healthcare/patient-portal-solution-brief.pdf
- https://ehr.meditech.com/ehr-solutions/patient-empowerment
- https://www.epic.com/software/patient-experience/

## Coverage and handoff

Coverage becomes 510 reviewed / 117 unreviewed / 1530 vendor-source rows. Tranche status: T7 in progress 86/93; T8 in progress 25/48; T9 in progress 54/71; T10 in progress 3/73. Batch 84 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
