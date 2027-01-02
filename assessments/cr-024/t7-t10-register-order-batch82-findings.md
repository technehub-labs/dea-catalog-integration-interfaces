# CR-024 T8 register batch 82 findings: records 151-156 in register order

Review date: 2027-01-02. Scope: T8 register batch 82.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 16 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- All 18 batch identifiers are unique across the pinned interface population.

## Record assessments

### Computerized Provider Order Entry

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-computerized-provider-order-entry`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Enter clinical orders via CPOE; Execute clinical order sets and care plans.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common computerized provider order entry resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-002**: `unsupported`. The complete first-party Epic Systems read was reviewed for Computerized Provider Order Entry and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Computerized Provider Order Entry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-002**: `unsupported`. The complete first-party Oracle Health read was reviewed for Computerized Provider Order Entry and does not substantiate that scoped capability. Source-scope sentence: "Sign up for an Oracle Account Sign in to my Account ##### Sign in to Cloud Access your cloud dashboard, manage orders, and more." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Computerized Provider Order Entry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-002**: `capability_only`. The saved first-party MEDITECH source states: "Consultant Ordering of Medications/CPOE MEDITECH's Computerized Provider Order Management (CPOE) capabilities are designed to maximize patient safety and minimize the possibility of error during medication order entry." This substantiates only the named product capability adjacent to Computerized Provider Order Entry, not the generic declared system boundary.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Computerized Provider Order Entry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-091: https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf

### Device & Monitor Integration

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-device-monitor-integration`.
- Declared boundary: `event-stream` / `internal-machine` / `streaming`; Declared consumer class internal-machine; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Integrate device and monitor data streams.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common device and monitor integration resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle Health / OH-CHP-007**: `unsupported`. The complete first-party Oracle Health read was reviewed for Device & Monitor Integration and does not substantiate that scoped capability. Source-scope sentence: "##### EHR integration for quick insights Oracle Health Clinical Operations Whiteboard integrates with our EHR to automatically populate events and orders, enabling care teams with a consolidated view of relevant patient details to help support timely, informed decisions." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Device & Monitor Integration. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Health System Operations | Oracle Health: https://www.oracle.com/health/clinical-operations/systems-operations/

  - **Epic Systems / EP-CHP-007**: `unsupported`. The complete first-party Epic Systems read was reviewed for Device & Monitor Integration and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Device & Monitor Integration. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **MEDITECH / MDT-CHP-007**: `unsupported`. The complete first-party MEDITECH read was reviewed for Device & Monitor Integration and does not substantiate that scoped capability. Source-scope sentence: "For more information about our collaborative solutions, please contact: **ACS MediHealth** David Dean, President Office (Local): 1-770-751-1177 Toll Free: 1-800-488-3304, Ext: 115 Email: djdean@acs-ebiz.com ACS MediHealth Device Information **The Steve Holmes Group LLC** Steve Holmes, CEO Office: 1-508-536-5612 Email: steve@steveholmesgroup.com The Steve Holmes Group LLC Website **Who can you contact at MEDITECH with questions?** Send us a message to learn more about our Point of Care solution." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Device & Monitor Integration. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Point of Care/Bedside Verification (BV): https://home.meditech.com/en/d/newmeditech/pages/pointofcarebmv.htm

### Electronic Prescription

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-electronic-prescription`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Transmit electronic prescriptions (Rx).
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common electronic prescription resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-003**: `unsupported`. The complete first-party Epic Systems read was reviewed for Electronic Prescription and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Electronic Prescription. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-003**: `unsupported`. The complete first-party Oracle Health read was reviewed for Electronic Prescription and does not substantiate that scoped capability. Source-scope sentence: "This code may be for a substance or pharmaceutical product that is considered responsible for the adverse reaction risk (for example, Latex), an allergy or intolerance condition (for example, Latex allergy), or a negated or excluded code for a specific substance or class (for example, No latex allergy) or a general or categorical negated statement (for example, No known allergy, No known drug allergies)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Electronic Prescription. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-003**: `unsupported`. The complete first-party MEDITECH read was reviewed for Electronic Prescription and does not substantiate that scoped capability. Source-scope sentence: "Beyond enhancing patient safety and operational efficiency, this system will serve as the digital foundation for long-term innovation and scalable, data-driven care across our network." **Pat Cronin** CIO UPMC Ireland Ireland "By connecting every part of the patient journey through a single, secure electronic health record, we are creating a system that is safer, faster, and more efficient." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Electronic Prescription. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: MEDITECH in the UK and Ireland: https://home.meditech.com/en/d/uk/pages/departmentalsystems.htm

### Laboratory Order & Result

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-laboratory-order-result`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Process laboratory orders and result resultables.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common laboratory order and result resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-006**: `unsupported`. The complete first-party Epic Systems read was reviewed for Laboratory Order & Result and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Laboratory Order & Result. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-006**: `unsupported`. The complete first-party Oracle Health read was reviewed for Laboratory Order & Result and does not substantiate that scoped capability. Source-scope sentence: "Sign up for an Oracle Account Sign in to my Account ##### Sign in to Cloud Access your cloud dashboard, manage orders, and more." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Laboratory Order & Result. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-006**: `unsupported`. The complete first-party MEDITECH read was reviewed for Laboratory Order & Result and does not substantiate that scoped capability. Source-scope sentence: "All interaction checking performed during the ordering process can be repeated in Pharmacy, including checks for drug and allergy interactions, drug dosage calculations, incompatibilities, duplicate medication orders, and checks against the patient's most recent lab results." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Laboratory Order & Result. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-091: https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf

### Master Patient Index

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-master-patient-index`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Index records in enterprise master patient index (EMPI).
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common master patient index resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-012**: `unsupported`. The complete first-party Epic Systems read was reviewed for Master Patient Index and does not substantiate that scoped capability. Source-scope sentence: "## Sign Up to Access Epic on FHIR is a free resource for developers who create apps for use by patients and healthcare organizations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Master Patient Index. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-012**: `unsupported`. The complete first-party Oracle Health read was reviewed for Master Patient Index and does not substantiate that scoped capability. Source-scope sentence: "Overview The AllergyIntolerance resource provides the clinical assessment of a patient's allergy or intolerance when exposed to a specific substance, or class of substance, including information about the adverse reaction." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Master Patient Index. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-012**: `unsupported`. The complete first-party MEDITECH read was reviewed for Master Patient Index and does not substantiate that scoped capability. Source-scope sentence: "This investment ensures that our clinicians and staff have access to the tools and information they need to deliver access to care to communities across the island of Ireland.** This is another step in delivering life-changing medicine together." **Eamonn Fitzgerald** Managing Director UPMC Ireland Ireland "From a patient point of view, **\[Expanse\] has definitely improved safety**, because you have all the information there when it's needed." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Master Patient Index. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: MEDITECH in the UK and Ireland: https://home.meditech.com/en/d/uk/pages/departmentalsystems.htm

### Medication Administration

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-medication-administration`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Administer medications with barcode verification (BCMA); Execute closed-loop medication administration; Verify pharmacy dispensing and IV checks.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common medication administration resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-004**: `unsupported`. The complete first-party Epic Systems read was reviewed for Medication Administration and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Medication Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-004**: `unsupported`. The complete first-party Oracle Health read was reviewed for Medication Administration and does not substantiate that scoped capability. Source-scope sentence: "Consumers can supply the negation codes (No known allergy (situation))(`716186003`) or No Known Medication Allergies (`409137002`) as long as the patient's profile contains no other active allergies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Medication Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-004**: `capability_only`. The saved first-party MEDITECH source states: "EDITECH's complete, closed loop medication management solution goes beyond stand-alone CPOE, medication reconciliation, and medication administration solutions and provides the tight integration required to efficiently circumvent medication errors during all phases of the medication management process." This substantiates only the named product capability adjacent to Medication Administration, not the generic declared system boundary.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Medication Administration. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-091: https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.oracle.com/webfolder/community/oraclehealth/roadmaps/3241348418ClinicalOperations.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://fhir.epic.com/
- https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html
- https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf
- https://www.oracle.com/health/clinical-operations/systems-operations/
- https://home.meditech.com/en/d/newmeditech/pages/pointofcarebmv.htm
- https://home.meditech.com/en/d/uk/pages/departmentalsystems.htm

## Coverage and handoff

Coverage becomes 504 reviewed / 123 unreviewed / 1512 vendor-source rows. Tranche status: T7 in progress 86/93; T8 in progress 19/48; T9 in progress 54/71; T10 in progress 3/73. Batch 83 should review those next 6 records after updated main and green CI are confirmed. All 18 batch identifiers are unique across the pinned interface population. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
