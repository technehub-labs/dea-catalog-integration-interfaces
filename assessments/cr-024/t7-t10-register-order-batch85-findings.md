# CR-024 T8 register batch 85 findings: records 169-174 in register order

Review date: 2027-01-02. Scope: T8 register batch 85.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 16 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Claims Scrubbing

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-claims-scrubbing`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Scrub claims and resolve pre-bill edits.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common claims scrubbing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unsupported; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-004**: `capability_only`. The saved first-party Epic Systems source states: "## Claims and Remittance These interfaces are used to provide claims status, scrubbing and adjudication as well as automated payment posting." This substantiates only the named product capability adjacent to Claims Scrubbing, not the generic declared system boundary.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Claims Scrubbing. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-004**: `unsupported`. The complete first-party Oracle Health read was reviewed for Claims Scrubbing and does not substantiate that scoped capability. Source-scope sentence: "Tell us how to improve * © Oracle * About Oracle * Contact Us * * Products & Services * Terms of Use & Privacy * Cookie Preferences * Ad Choices * * © Oracle" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Claims Scrubbing. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-004**: `capability_only`. The saved first-party Waystar source states: "Automated claim scrubbing audits every claim against a rules engine before payer submission, checking for incorrect or missing patient demographics, invalid or outdated procedure codes, modifier errors, duplicate claims, timely filing risks, and payer-specific billing requirements." This substantiates only the named product capability adjacent to Claims Scrubbing, not the generic declared system boundary.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Claims Scrubbing. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

### Denial Management

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-denial-management`.
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; Declared consumer class internal-analyst; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Work claim denial queues.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common denial management resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-analyst rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-007**: `unsupported`. The complete first-party Epic Systems read was reviewed for Denial Management and does not substantiate that scoped capability. Source-scope sentence: "Current integrations include * AMERISOURCE BERGEN * Cardinal Health WaveMark * CenterX * Change Healthcare * COVERMYMEDS * Fred IT Group * McKesson * Morris & Dickson * Optum * OptumRx (Catamaran) * Relay Health * Rx Linc * SURESCRIPTS ### Outgoing Health Care Claims for Institutional, Professional, and Dental Services read the spec This outgoing batch interface sends insurance claim information to payers and intermediary systems using industry standard ANSI ASC X12N 837 transactions (institutional, professional and dental)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Denial Management. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-007**: `unsupported`. The complete first-party Oracle Health read was reviewed for Denial Management and does not substantiate that scoped capability. Source-scope sentence: "Tell us how to improve * © Oracle * About Oracle * Contact Us * * Products & Services * Terms of Use & Privacy * Cookie Preferences * Ad Choices * * © Oracle" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Denial Management. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-007**: `unsupported`. The complete first-party Waystar read was reviewed for Denial Management and does not substantiate that scoped capability. Source-scope sentence: "Check out the success stories below to see just a few examples.** 99.4% clean claim rate for Preferred Home Health Care & Nursing Services Read story $10M in payment lift for Piedmont Read story 98.16% payer acceptance rate for CPA Lab Read story 50% cut in costs for Cincinnati Children’s Watch story 1% average claim denial rate for Healthcare Provider Solutions Read story 44% fewer claims touched manually by Sadler Health Center Read story ## Access a world of possibility in one platform When you work with Waystar, you get more than just a top-rated clearinghouse and expert support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Denial Management. It does not establish the declared rest-api internal-analyst request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

### Eligibility & Benefits Verification

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-eligibility-benefits-verification`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Verify insurance eligibility and benefits.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common eligibility and benefits verification resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-001**: `unsupported`. The complete first-party Epic Systems read was reviewed for Eligibility & Benefits Verification and does not substantiate that scoped capability. Source-scope sentence: "FinThrive * HEALTHPARTNERS * NEHEN * Optum * Quadax * SSi Healthcare * The SSI Group * TriZetto Provider Solutions, a Cognizant Company * United Healthcare * Waystar ### Outgoing Pharmacy Benefit Claims Adjudication Query read the spec This real-time interface is used to determine what portion of a prescription's cost will be paid by the patient's insurance so that the patient can be charged appropriately for the prescription fill." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Eligibility & Benefits Verification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-001**: `unsupported`. The complete first-party Oracle Health read was reviewed for Eligibility & Benefits Verification and does not substantiate that scoped capability. Source-scope sentence: "Tell us how to improve * © Oracle * About Oracle * Contact Us * * Products & Services * Terms of Use & Privacy * Cookie Preferences * Ad Choices * * © Oracle" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Eligibility & Benefits Verification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-001**: `unsupported`. The complete first-party Waystar read was reviewed for Eligibility & Benefits Verification and does not substantiate that scoped capability. Source-scope sentence: "Check out the success stories below to see just a few examples.** 99.4% clean claim rate for Preferred Home Health Care & Nursing Services Read story $10M in payment lift for Piedmont Read story 98.16% payer acceptance rate for CPA Lab Read story 50% cut in costs for Cincinnati Children’s Watch story 1% average claim denial rate for Healthcare Provider Solutions Read story 44% fewer claims touched manually by Sadler Health Center Read story ## Access a world of possibility in one platform When you work with Waystar, you get more than just a top-rated clearinghouse and expert support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Eligibility & Benefits Verification. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

### Encounter Coding & Classification

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-encounter-coding-classification`.
- Declared boundary: `file-transfer` / `internal-application` / `batch`; Declared consumer class internal-application; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Assign coding and classification to encounters.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common encounter coding and classification resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EP-RVC-003 retains 3 global memberships across pinned interfaces; OH-RVC-003 retains 3 global memberships across pinned interfaces; WYS-RVC-003 retains 3 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-003**: `unsupported`. The complete first-party Epic Systems read was reviewed for Encounter Coding & Classification and does not substantiate that scoped capability. Source-scope sentence: "Current integrations include * AMERISOURCE BERGEN * Cardinal Health WaveMark * CenterX * Change Healthcare * COVERMYMEDS * Fred IT Group * McKesson * Morris & Dickson * Optum * OptumRx (Catamaran) * Relay Health * Rx Linc * SURESCRIPTS ### Outgoing Health Care Claims for Institutional, Professional, and Dental Services read the spec This outgoing batch interface sends insurance claim information to payers and intermediary systems using industry standard ANSI ASC X12N 837 transactions (institutional, professional and dental)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Encounter Coding & Classification. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-003**: `unsupported`. The complete first-party Oracle Health read was reviewed for Encounter Coding & Classification and does not substantiate that scoped capability. Source-scope sentence: "Tell us how to improve * © Oracle * About Oracle * Contact Us * * Products & Services * Terms of Use & Privacy * Cookie Preferences * Ad Choices * * © Oracle" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Encounter Coding & Classification. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-003**: `unsupported`. The complete first-party Waystar read was reviewed for Encounter Coding & Classification and does not substantiate that scoped capability. Source-scope sentence: "Healthcare claims clearinghouse software validates claims against payer rules and checks for coding errors, missing information, and formatting issues before submission - significantly reducing rejection rates." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Encounter Coding & Classification. It does not establish the declared file-transfer internal-application batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

### Patient Billing & Statements

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-patient-billing-statements`.
- Declared boundary: `file-transfer` / `external-customer` / `batch`; Declared consumer class external-customer; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Manage patient portal billing and statements.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common patient billing and statements resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared external-customer file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-006**: `unsupported`. The complete first-party Epic Systems read was reviewed for Patient Billing & Statements and does not substantiate that scoped capability. Source-scope sentence: "FinThrive * HEALTHPARTNERS * NEHEN * Optum * Quadax * SSi Healthcare * The SSI Group * TriZetto Provider Solutions, a Cognizant Company * United Healthcare * Waystar ### Outgoing Pharmacy Benefit Claims Adjudication Query read the spec This real-time interface is used to determine what portion of a prescription's cost will be paid by the patient's insurance so that the patient can be charged appropriately for the prescription fill." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Patient Billing & Statements. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-006**: `unsupported`. The complete first-party Oracle Health read was reviewed for Patient Billing & Statements and does not substantiate that scoped capability. Source-scope sentence: "Tell us how to improve * © Oracle * About Oracle * Contact Us * * Products & Services * Terms of Use & Privacy * Cookie Preferences * Ad Choices * * © Oracle" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Patient Billing & Statements. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-006**: `unsupported`. The complete first-party Waystar read was reviewed for Patient Billing & Statements and does not substantiate that scoped capability. Source-scope sentence: "Automated claim scrubbing audits every claim against a rules engine before payer submission, checking for incorrect or missing patient demographics, invalid or outdated procedure codes, modifier errors, duplicate claims, timely filing risks, and payer-specific billing requirements." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Patient Billing & Statements. It does not establish the declared file-transfer external-customer batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

### Prior Authorization

- Interface: `dea:integration-interface-electronic-health-record-ehr-system-revenue-cycle-prior-authorization`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Revenue Cycle sub-system of a Electronic Health Record (EHR) System: Secures payer prior authorizations for procedures.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common prior authorization resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. EP-RVC-003 retains 3 global memberships across pinned interfaces; OH-RVC-003 retains 3 global memberships across pinned interfaces; WYS-RVC-003 retains 3 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Epic Systems / EP-RVC-003**: `unsupported`. The complete first-party Epic Systems read was reviewed for Prior Authorization and does not substantiate that scoped capability. Source-scope sentence: "Current integrations include * AMERISOURCE BERGEN * Cardinal Health WaveMark * CenterX * Change Healthcare * COVERMYMEDS * Fred IT Group * McKesson * Morris & Dickson * Optum * OptumRx (Catamaran) * Relay Health * Rx Linc * SURESCRIPTS ### Outgoing Health Care Claims for Institutional, Professional, and Dental Services read the spec This outgoing batch interface sends insurance claim information to payers and intermediary systems using industry standard ANSI ASC X12N 837 transactions (institutional, professional and dental)." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Epic Systems evidence is qualified against the generic declared system reference for Prior Authorization. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Epic - open.epic: https://open.epic.com/Financial/Claims

  - **Oracle Health / OH-RVC-003**: `unsupported`. The complete first-party Oracle Health read was reviewed for Prior Authorization and does not substantiate that scoped capability. Source-scope sentence: "Header Parameters * Authorization(required): string Contains the credentials to authenticate a consumer to the service." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Oracle Health evidence is qualified against the generic declared system reference for Prior Authorization. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: FHIR R4 APIs for Oracle Health Millennium Platform: https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html

  - **Waystar / WYS-RVC-003**: `unsupported`. The complete first-party Waystar read was reviewed for Prior Authorization and does not substantiate that scoped capability. Source-scope sentence: "Check out the success stories below to see just a few examples.** 99.4% clean claim rate for Preferred Home Health Care & Nursing Services Read story $10M in payment lift for Piedmont Read story 98.16% payer acceptance rate for CPA Lab Read story 50% cut in costs for Cincinnati Children’s Watch story 1% average claim denial rate for Healthcare Provider Solutions Read story 44% fewer claims touched manually by Sadler Health Center Read story ## Access a world of possibility in one platform When you work with Waystar, you get more than just a top-rated clearinghouse and expert support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Waystar evidence is qualified against the generic declared system reference for Prior Authorization. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Claims Clearinghouse | Waystar: https://www.waystar.com/our-platform/claim-management/claim-manager/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://forums.oracle.com/ords/r/apexds/community/q?question=bulk-data-retrieval-of-chargeitem-resources-6686 | user_generated | Global source-authority exclusion matched: forums.oracle.com Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://open.epic.com/Financial/Claims
- https://docs.oracle.com/en/industries/health/millennium-platform-apis/mfrap/op-chargeitem-id-get.html
- https://www.waystar.com/our-platform/claim-management/claim-manager/

## Coverage and handoff

Coverage becomes 522 reviewed / 105 unreviewed / 1566 vendor-source rows. Tranche status: T7 in progress 86/93; T8 in progress 37/48; T9 in progress 54/71; T10 in progress 3/73. Batch 86 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
