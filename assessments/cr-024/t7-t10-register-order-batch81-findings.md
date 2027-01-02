# CR-024 T7+T8 register batch 81 findings: records 145-150 in register order

Review date: 2027-01-02. Scope: T7+T8 register batch 81.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 3 capability_only / 0 contradictory / 15 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- All 18 batch identifiers are unique across the pinned interface population.

## Record assessments

### Subscription Message Delivery

- Interface: `dea:integration-interface-e-commerce-platform-composable-commerce-api-subscription-message-delivery`.
- Declared boundary: `message-topic` / `internal-machine` / `event-subscribe`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-subscribe provider-consumer direction..
- Pinned offering: Aggregated service contract of the Composable Commerce API sub-system of a E-Commerce Platform: Deliver subscription messages to queues.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-subscribe contract is established. Common subscription message delivery resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-subscribe boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **commercetools / CT-CCA-007**: `unsupported`. The complete first-party commercetools read was reviewed for Subscription Message Delivery and does not substantiate that scoped capability. Source-scope sentence: "### How Subscriptions work When you create a Subscription with a specific message type and a Destination, notifications are delivered to that Destination whenever the corresponding event occurs." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named commercetools evidence is qualified against the generic declared system reference for Subscription Message Delivery. It does not establish the declared message-topic internal-machine event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: API extensibility | APIs: https://docs.commercetools.com/api/api-extensibility-overview

  - **Salesforce / SF-CCA-007**: `unsupported`. The complete first-party Salesforce read was reviewed for Subscription Message Delivery and does not substantiate that scoped capability. Source-scope sentence: "CartCalculate currently supports the following set of cart and checkout operations: * AddItemToCart * EditCartItem * DeleteCartItem * AddCoupon * DeleteCoupon * StartCheckout * PatchCheckout (address, set delivery method) Calculates inventory for cart and checkout based on the inventory service." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Subscription Message Delivery. It does not establish the declared message-topic internal-machine event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Salesforce Developers: https://developer.salesforce.com/docs/commerce/salesforce-commerce/guide/available-extensions.html

  - **Adobe / ADB-CCA-007**: `unsupported`. The complete first-party Adobe read was reviewed for Subscription Message Delivery and does not substantiate that scoped capability. Source-scope sentence: "Restart download ### ### Access token ### Developer Console Project ### Credential details Client ID (x-api-key) Organization ID (x-gw-ims-org-id) Manage on Developer Console Need another credential Restart and create a new credential ### OAuth server-to-server credential This credential allows you to use industry standard OAuth2.0 libraries to generate access tokens using the OAuth 2.0 client credentials grant type." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Adobe evidence is qualified against the generic declared system reference for Subscription Message Delivery. It does not establish the declared message-topic internal-machine event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Data Ingestion API Reference (REST): https://developer.adobe.com/commerce/services/reference/rest/

### Tax Category

- Interface: `dea:integration-interface-e-commerce-platform-composable-commerce-api-tax-category`.
- Declared boundary: `rest-api` / `external-customer` / `request-response`; Declared consumer class external-customer; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Composable Commerce API sub-system of a E-Commerce Platform: Apply tax categories to line items.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common tax category resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **commercetools / CT-CCA-006**: `capability_only`. The saved first-party commercetools source states: "}], "customLineItems": [{ "totalPrice": { "currencyCode": "USD", "centAmount": 1000 }, "id": "3a6c26f8-1809-474b-b113-7f06147567b3", "name": { "en": "Mandatory Insurance for Items above $500" }, "money": { "currencyCode": "USD", "centAmount": 1000 }, "slug": "mandatory-insurance", "quantity": 1, "discountedPricePerQuantity": [], "taxCategory": { "typeId": "tax-category", "id": "af6532f2-2f74-4e0d-867f-cc9f6d0b7c5a" } }], ..." This substantiates only the named product capability adjacent to Tax Category, not the generic declared system boundary.
    - Limit: The named commercetools evidence is qualified against the generic declared system reference for Tax Category. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Implement an API Extension | Guides: https://docs.commercetools.com/guides/extensions

  - **Salesforce / SF-CCA-006**: `unsupported`. The complete first-party Salesforce read was reviewed for Tax Category and does not substantiate that scoped capability. Source-scope sentence: "Base Apex class**: CartExtension.TaxCartCalculator * **Extension point name**: Commerce\_Domain\_Tax\_CartCalculator * **Namespace**: `CartExtension`." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Salesforce evidence is qualified against the generic declared system reference for Tax Category. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Salesforce Developers: https://developer.salesforce.com/docs/commerce/salesforce-commerce/guide/available-extensions.html

  - **Adobe / ADB-CCA-006**: `unsupported`. The complete first-party Adobe read was reviewed for Tax Category and does not substantiate that scoped capability. Source-scope sentence: "Restart download ### ### Access token ### Developer Console Project ### Credential details Client ID (x-api-key) Organization ID (x-gw-ims-org-id) Manage on Developer Console Need another credential Restart and create a new credential ### OAuth server-to-server credential This credential allows you to use industry standard OAuth2.0 libraries to generate access tokens using the OAuth 2.0 client credentials grant type." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Adobe evidence is qualified against the generic declared system reference for Tax Category. It does not establish the declared rest-api external-customer request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Data Ingestion API Reference (REST): https://developer.adobe.com/commerce/services/reference/rest/

### Allergy & Interaction Checking

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-allergy-interaction-checking`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Perform allergy and drug interaction checking.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common allergy and interaction checking resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-010**: `unsupported`. The complete first-party Epic Systems read was reviewed for Allergy & Interaction Checking and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Allergy & Interaction Checking. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-010**: `unsupported`. The complete first-party Oracle Health read was reviewed for Allergy & Interaction Checking and does not substantiate that scoped capability. Source-scope sentence: "This code may be for a substance or pharmaceutical product that is considered responsible for the adverse reaction risk (for example, Latex), an allergy or intolerance condition (for example, Latex allergy), or a negated or excluded code for a specific substance or class (for example, No latex allergy) or a general or categorical negated statement (for example, No known allergy, No known drug allergies)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Allergy & Interaction Checking. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-010**: `capability_only`. The saved first-party MEDITECH source states: "All interaction checking performed during the ordering process can be repeated in Pharmacy, including checks for drug and allergy interactions, drug dosage calculations, incompatibilities, duplicate medication orders, and checks against the patient's most recent lab results." This substantiates only the named product capability adjacent to Allergy & Interaction Checking, not the generic declared system boundary.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Allergy & Interaction Checking. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: vendor-091: https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf

### Bed & Patient Flow

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-bed-patient-flow`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Manage bed and patient flow boards.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common bed and patient flow resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle Health / OH-CHP-008**: `capability_only`. The saved first-party Oracle Health source states: "“CareAware CareView and CareAware Patient Flow enabled us to use and see COVID attributes, so not only did the floor clinicians look at their CareView board and know which patients were positive and which were pending, but radiology, environmental services (EVS), patient transport, and other team members knew patients’ status, in the moment.” Having near real-time information helped teams at The University of Tennessee Medical Center make critical patient flow decisions at any time of day, to maintain bed availability for their community." This substantiates only the named product capability adjacent to Bed & Patient Flow, not the generic declared system boundary.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Bed & Patient Flow. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: The University of Tennessee Medical Center optimizes patient throughput and resources: https://www.oracle.com/customers/university-of-tennessee-medical-center/

  - **Epic Systems / EP-CHP-008**: `unsupported`. The complete first-party Epic Systems read was reviewed for Bed & Patient Flow and does not substantiate that scoped capability. Source-scope sentence: "## Sign Up to Access Epic on FHIR is a free resource for developers who create apps for use by patients and healthcare organizations." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Bed & Patient Flow. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **MEDITECH / MDT-CHP-008**: `unsupported`. The complete first-party MEDITECH read was reviewed for Bed & Patient Flow and does not substantiate that scoped capability. Source-scope sentence: "This investment ensures that our clinicians and staff have access to the tools and information they need to deliver access to care to communities across the island of Ireland.** This is another step in delivering life-changing medicine together." **Eamonn Fitzgerald** Managing Director UPMC Ireland Ireland "From a patient point of view, **\[Expanse\] has definitely improved safety**, because you have all the information there when it's needed." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Bed & Patient Flow. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: MEDITECH in the UK and Ireland: https://home.meditech.com/en/d/uk/pages/epr.htm

### Care Plan & Task

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-care-plan-task`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Assign care plan clinical tasks; Manage care plans and clinical tasks.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common care plan and task resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Oracle Health / OH-CHP-005**: `unsupported`. The complete first-party Oracle Health read was reviewed for Care Plan & Task and does not substantiate that scoped capability. Source-scope sentence: "Clinical Operations Streamlining healthcare operations (2:05) **Seamlessly coordinate care across your continuum** Use an integrated, near real-time suite of solutions that connect situational awareness, throughput management, resource tracking, and monitoring capabilities to help your organization strengthen clinical operations and patient care, optimize workflows, enhance decision-making, and elevate experiences across the care continuum." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Care Plan & Task. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Health System Operations | Oracle Health: https://www.oracle.com/health/clinical-operations/systems-operations/

  - **Epic Systems / EP-CHP-005**: `unsupported`. The complete first-party Epic Systems read was reviewed for Care Plan & Task and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Care Plan & Task. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **MEDITECH / MDT-CHP-005**: `unsupported`. The complete first-party MEDITECH read was reviewed for Care Plan & Task and does not substantiate that scoped capability. Source-scope sentence: "For more information about our collaborative solutions, please contact: **ACS MediHealth** David Dean, President Office (Local): 1-770-751-1177 Toll Free: 1-800-488-3304, Ext: 115 Email: djdean@acs-ebiz.com ACS MediHealth Device Information **The Steve Holmes Group LLC** Steve Holmes, CEO Office: 1-508-536-5612 Email: steve@steveholmesgroup.com The Steve Holmes Group LLC Website **Who can you contact at MEDITECH with questions?** Send us a message to learn more about our Point of Care solution." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Care Plan & Task. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Point of Care/Bedside Verification (BV): https://home.meditech.com/en/d/newmeditech/pages/pointofcarebmv.htm

### Clinical Documentation

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-clinical-management-clinical-documentation`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Clinical Management sub-system of a Electronic Health Record (EHR) System: Document clinical encounter notes; Maintain patient problem list; Maintain shared clinical patient record.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common clinical documentation resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-CLN-008**: `unsupported`. The complete first-party Epic Systems read was reviewed for Clinical Documentation and does not substantiate that scoped capability. Source-scope sentence: "Epic's work with FHIR means that any health system, hospital, or clinic that uses Epic's comprehensive health record system can connect to any app that also supports FHIR to exchange health information, including but not limited to the U.S." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Clinical Documentation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Home - Epic on FHIR: https://fhir.epic.com/

  - **Oracle Health / OH-CLN-008**: `unsupported`. The complete first-party Oracle Health read was reviewed for Clinical Documentation and does not substantiate that scoped capability. Source-scope sentence: "Details: AllergyIntolerance Clinical Status Codes System: `http://terminology.hl7.org/CodeSystem/allergyintolerance-clinical` * AllergyIntolerance.verificationStatus Description: The assertion about the certainty associated with the propensity, or potential risk, of a reaction to the identified substance (including pharmaceutical products)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Clinical Documentation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html

  - **MEDITECH / MDT-CLN-008**: `unsupported`. The complete first-party MEDITECH read was reviewed for Clinical Documentation and does not substantiate that scoped capability. Source-scope sentence: "Ireland** ### Unlocking Digital Transformation: Highlights from the 2026 MEDITECH UK & Ireland Executive Summit September 22, 2026 - On 10 September 2026, healthcare executives, clinical leaders, and industry peers convened at the historic Barberstown Castle Hotel in Straffan, Co." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named MEDITECH evidence is qualified against the generic declared system reference for Clinical Documentation. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: MEDITECH in the UK and Ireland: https://home.meditech.com/en/d/uk/pages/departmentalsystems.htm

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.oracle.com/webfolder/community/oraclehealth/roadmaps/3241348418ClinicalOperations.pdf | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://docs.commercetools.com/api/api-extensibility-overview
- https://developer.salesforce.com/docs/commerce/salesforce-commerce/guide/available-extensions.html
- https://developer.adobe.com/commerce/services/reference/rest/
- https://docs.commercetools.com/guides/extensions
- https://fhir.epic.com/
- https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/api-allergyintolerance.html
- https://home.meditech.com/en/d/uk/otherfiles/medmgmtsolution2uk.pdf
- https://www.oracle.com/customers/university-of-tennessee-medical-center/
- https://home.meditech.com/en/d/uk/pages/epr.htm
- https://www.oracle.com/health/clinical-operations/systems-operations/
- https://home.meditech.com/en/d/newmeditech/pages/pointofcarebmv.htm
- https://home.meditech.com/en/d/uk/pages/departmentalsystems.htm

## Coverage and handoff

Coverage becomes 498 reviewed / 129 unreviewed / 1494 vendor-source rows. Tranche status: T7 in progress 86/93; T8 in progress 13/48; T9 in progress 54/71; T10 in progress 3/73. Batch 82 should review those next 6 records after updated main and green CI are confirmed. All 18 batch identifiers are unique across the pinned interface population. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
