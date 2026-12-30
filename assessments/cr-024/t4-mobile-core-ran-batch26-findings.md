# CR-024 Tranche 4 batch 26 findings: mobile core usage quota and subscriber data boundaries

Review date: 2026-12-30. Scope: Mobile core and RAN Tranche 4 batch 26: usage quota enforcement, authentication vector provisioning, consent management, family & group subscription, subscriber data replication, subscriber profile management.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 42 pinned T4 mobile core and RAN interfaces, 126 external-reference rows and 75 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 7 partial / 11 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- ERI-PC-002 across policy control charging policy control, policy control policy reporting, policy control sponsorship policy, Usage Quota Enforcement; ERI-SD-002 across Authentication Vector Provisioning, Consent Management, Family & Group Subscription; HWE-PC-002 across policy control charging policy control, policy control policy reporting, policy control sponsorship policy, Usage Quota Enforcement; HWE-SD-002 across Authentication Vector Provisioning, Consent Management, Family & Group Subscription; NKC-PC-002 across policy control charging policy control, policy control policy reporting, policy control sponsorship policy, Usage Quota Enforcement; NKC-SD-002 across Authentication Vector Provisioning, Consent Management, Family & Group Subscription. Shared identifiers require class-wide owner/maintainer remediation, not silent identifier rewriting.
- NKC/ERI/HWE-PC-002 collision review is complete across four records in batches 25-26; NKC/ERI/HWE-SD-002 collision review is complete across three records in this batch. No identifier was silently rewritten.
- No saved full first-party read establishes batch file-transfer authentication-vector provisioning, subscriber-consent recording or family/group shared-plan management through the declared boundaries. General authentication, provisioning and consolidated-data capabilities remain capability-only for those records.
- Ericsson explicit replica consistency restoration, Nokia geo-redundant Shared Data Layer and Huawei full-mesh redundancy are product-specific resilience evidence, not a common REST replication contract.

## Record assessments

### Usage Quota Enforcement

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-usage-quota-enforcement`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal policy provider to internal machine consumer; located quota and spending-limit capabilities do not verify one declared usage-quota enforcement REST direction..
- Pinned offering: Aggregated service contract of the Policy Control sub-system of a Mobile Core Network (EPC/5GC): Apply usage quotas and spending limits.
- Protocol and contract: Nokia Converged Charging describes an adaptive quota algorithm and Spending Limit Control and Reporting services. Ericsson saved policy pages describe policy and charging rules without an explicit usage-quota operation. Huawei SmartPCC describes general policy control without an explicit quota operation. No common REST contract is established. No common subscriber and session reference, quota or spending-limit identifier, reservation request, enforcement decision, threshold response, REST resource, state model or error contract is established.
- Boundary identity: Usage-quota capability is directly located for Nokia; Ericsson and Huawei provide adjacent policy capability but do not verify the declared enforcement boundary identity.
- Corroboration: Nokia provides partial product-specific quota evidence; Ericsson and Huawei are capability-only. No exact common contract is established.
- Material gaps: Quota semantics, spending-limit correlation, reservation and threshold schemas, REST operation and common errors remain unverified. PC-002 now completes its four-record collision review across batches 25-26.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-PC-002**: `partial`. Nokia Converged Charging Release 24 describes a unique adaptive quota algorithm and lists Spending Limit Reporting over Sy and Spending Limit Control Service.
    - Limit: Named Nokia PCF and Converged Charging Release 24 material evidence is qualified against the generic declared system. Product quota and spending-limit capabilities do not establish the generic declared-system REST enforcement operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia PCF glossary; Nokia Converged Charging Release 24: https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html; https://www.nokia.com/asset/f/210529/

  - **Ericsson / ERI-PC-002**: `capability_only`. Ericsson SAPC describes policy control and charging rules with policies per subscriber or subscriber group.
    - Limit: Named Ericsson Cloud Core Policy Controller and Service-Aware Policy Controller products evidence is qualified against the generic declared system. The saved full policy pages do not explicitly establish usage-quota or spending-limit enforcement through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud Core Policy Controller; Service-Aware Policy Controller: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller

  - **Huawei / HWE-PC-002**: `capability_only`. Huawei SmartPCC supports session-management and other policies and diversified policy control for differentiated SLA service configuration.
    - Limit: Named Huawei SmartPCC solution evidence is qualified against the generic declared system. The saved full page does not explicitly establish usage-quota or spending-limit enforcement or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SmartPCC Solution: https://carrier.huawei.com/en/products/core-network/SmartPCC

### Authentication Vector Provisioning

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-authentication-vector-provisioning`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Internal subscriber-data provider to internal machine consumer; located authentication data and AUSF/UDM capabilities do not verify one declared batch file-transfer direction..
- Pinned offering: Aggregated service contract of the Subscriber Data Management sub-system of a Mobile Core Network (EPC/5GC): Generate and provision authentication vectors.
- Protocol and contract: Nokia describes authentication data in subscriber profiles and AUSF/UDM authorization functions. Ericsson describes user authentication and security information. Huawei describes access authentication and hybrid UDM/AUSF deployment. None of the saved full reads establishes generation and provisioning of authentication vectors through the declared batch file-transfer boundary. No common subscriber identifier, authentication-vector payload, generation request, batch file schema, transfer schedule, provisioning acknowledgement or error contract is established.
- Boundary identity: Adjacent authentication and subscriber-data capabilities do not verify the boundary identity of batch authentication-vector generation and provisioning.
- Corroboration: All three publishers are capability-only for the declared file-transfer batch boundary. No exact common contract is established.
- Material gaps: Vector generation semantics, payload and file schemas, batch timing, provisioning correlation, acknowledgements and common errors remain unverified; SD-002 is shared by three records in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-SD-002**: `capability_only`. Nokia describes subscriber profiles containing authentication data and AUSF/UDM functions for 5G subscriber authorization, registration and mobility management.
    - Limit: Named Nokia Subscriber Data Management portfolio and white paper evidence is qualified against the generic declared system. Authentication data and AUSF/UDM functions do not establish batch file-transfer generation and provisioning of authentication vectors. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Subscriber Data Management; Subscriber Data Management white paper: https://www.nokia.com/core-networks/subscriber-data-management/; https://www.nokia.com/asset/f/210421/

  - **Ericsson / ERI-SD-002**: `capability_only`. Ericsson Cloud UDM & Activation describes user authentication and a Home Subscriber Server Front End holding user identification, profile and security information.
    - Limit: Named Ericsson Cloud UDM & Activation and Centralized User Database products evidence is qualified against the generic declared system. General authentication and security-data storage do not establish the declared batch file-transfer authentication-vector operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud UDM & Activation; Centralized User Database: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database

  - **Huawei / HWE-SD-002**: `capability_only`. Huawei SDM provides access authentication and supports hybrid deployment of UDM, AUSF, IMS-HSS, SAE-HSS, AAA, HLR and other network elements.
    - Limit: Named Huawei SDM solution evidence is qualified against the generic declared system. Access authentication and hybrid network-element deployment do not establish batch file-transfer authentication-vector generation and provisioning. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SDM Solution: https://carrier.huawei.com/en/products/core-network/sdm

### Consent Management

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-consent-management`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal subscriber-data provider to internal machine consumer; located subscriber-data and provisioning capabilities do not verify one declared subscriber-consent REST direction..
- Pinned offering: Service contract of the Subscriber Data Management sub-system of a Mobile Core Network (EPC/5GC): Records subscriber consent for data processing.
- Protocol and contract: Nokia describes unified data provisioning and a consolidated subscriber view. Ericsson describes subscription management and synchronized provisioning. Huawei describes unified subscriber data management and service provisioning. None of the saved full reads explicitly establishes recording subscriber consent for data processing or a common REST contract. No common subscriber and consent-reference identifiers, purpose and data-processing scope, consent request, status response, REST resource, state model or error contract is established.
- Boundary identity: General subscriber-data capabilities do not verify the boundary identity of recording subscriber consent for data processing.
- Corroboration: All three publishers are capability-only for the declared consent boundary. No exact common contract is established.
- Material gaps: Consent purpose, processing scope, status semantics, subscriber correlation, request and response schemas, REST operation and common errors remain unverified; SD-002 collision review completes in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-SD-002**: `capability_only`. Nokia SDM describes unified real-time data provisioning and a consolidated view of subscriber profile data shared across applications.
    - Limit: Named Nokia Subscriber Data Management portfolio and white paper evidence is qualified against the generic declared system. General provisioning and consolidated profiles do not explicitly establish recording subscriber consent for data processing. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Subscriber Data Management; Subscriber Data Management white paper: https://www.nokia.com/core-networks/subscriber-data-management/; https://www.nokia.com/asset/f/210421/

  - **Ericsson / ERI-SD-002**: `capability_only`. Ericsson Cloud UDM & Activation describes subscription management and subscriber provisioning, while CUDB validates and synchronizes provisioned data.
    - Limit: Named Ericsson Cloud UDM & Activation and Centralized User Database products evidence is qualified against the generic declared system. Subscription provisioning and synchronization do not explicitly establish subscriber-consent recording or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud UDM & Activation; Centralized User Database: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database

  - **Huawei / HWE-SD-002**: `capability_only`. Huawei SDM manages subscriber data in a unified manner and supports unified service provisioning.
    - Limit: Named Huawei SDM solution evidence is qualified against the generic declared system. Unified subscriber data and service provisioning do not explicitly establish subscriber-consent recording or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SDM Solution: https://carrier.huawei.com/en/products/core-network/sdm

### Family & Group Subscription

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-family-group-subscription`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal subscriber-data provider to internal machine consumer; located subscriber-profile and shared-data capabilities do not verify one declared family or group-plan REST direction..
- Pinned offering: Service contract of the Subscriber Data Management sub-system of a Mobile Core Network (EPC/5GC): Manages shared plans across group subscribers.
- Protocol and contract: Nokia describes consolidated subscriber profiles and shared data layers. Ericsson describes consolidated user and IoT subscription data. Huawei describes centralized multi-generation subscriber data. None of the saved full reads explicitly establishes shared plans across family or group subscribers or a common REST contract. No common family or group identifier, member and plan references, sharing rule, membership request, subscription response, REST resource, state model or error contract is established.
- Boundary identity: Shared infrastructure and consolidated subscriber data do not verify the boundary identity of managing shared plans across group subscribers.
- Corroboration: All three publishers are capability-only for the declared family and group subscription boundary. No exact common contract is established.
- Material gaps: Group identity, member relationships, shared-plan semantics, membership and subscription schemas, REST operation and common errors remain unverified; SD-002 collision review completes in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-SD-002**: `capability_only`. Nokia SDM describes a consolidated subscriber view and resilient distributed Shared Data Layer infrastructure.
    - Limit: Named Nokia Subscriber Data Management portfolio and white paper evidence is qualified against the generic declared system. Consolidated profiles and shared infrastructure do not explicitly establish shared plans across family or group subscribers. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Subscriber Data Management; Subscriber Data Management white paper: https://www.nokia.com/core-networks/subscriber-data-management/; https://www.nokia.com/asset/f/210421/

  - **Ericsson / ERI-SD-002**: `capability_only`. Ericsson CUDB consolidates subscriber profile data for users and IoT devices and Cloud UDM & Activation provides subscription management.
    - Limit: Named Ericsson Cloud UDM & Activation and Centralized User Database products evidence is qualified against the generic declared system. Consolidated user and IoT data do not explicitly establish family or group shared-plan management or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud UDM & Activation; Centralized User Database: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database

  - **Huawei / HWE-SD-002**: `capability_only`. Huawei SDM centrally manages subscriber data across 2G, 3G, 4G, 5G, VoLTE and VoWiFi.
    - Limit: Named Huawei SDM solution evidence is qualified against the generic declared system. Centralized multi-generation subscriber data does not explicitly establish family or group shared-plan management or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SDM Solution: https://carrier.huawei.com/en/products/core-network/sdm

### Subscriber Data Replication

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-subscriber-data-replication`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal subscriber-data provider to internal machine consumer; located geo-redundancy and replication capabilities do not verify one declared subscriber-data replication REST direction..
- Pinned offering: Aggregated service contract of the Subscriber Data Management sub-system of a Mobile Core Network (EPC/5GC): Replicate subscriber data for resilience.
- Protocol and contract: Nokia describes geo-redundant deployment and a geographically distributed Shared Data Layer with multiple redundancy levels. Ericsson CUDB explicitly describes replication mechanisms and automatic consistency restoration. Huawei describes global-local architecture, FE/BE full-mesh redundancy and automatic subscriber-data migration. No common REST replication contract is established. No common subscriber-data set and replica identifiers, replication request, consistency state, acknowledgement, REST resource, state model or error contract is established.
- Boundary identity: Replication and resilience capability is corroborated by all three publishers, but product redundancy and migration mechanics do not verify one declared REST replication boundary identity.
- Corroboration: All three publishers provide partial product-specific resilience or replication evidence. No exact common contract is established.
- Material gaps: Replica topology, data-set correlation, consistency semantics, replication request and status schemas, REST operation and common errors remain unverified; SD-004 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-SD-004**: `partial`. Nokia SDM describes geo-redundant deployment and a geographically distributed Shared Data Layer with multiple levels of redundancy and high data availability.
    - Limit: Named Nokia Subscriber Data Management portfolio and white paper evidence is qualified against the generic declared system. Geo-redundancy and distributed data availability do not establish the declared REST subscriber-data replication operation or consistency schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Subscriber Data Management; Subscriber Data Management white paper: https://www.nokia.com/core-networks/subscriber-data-management/; https://www.nokia.com/asset/f/210421/

  - **Ericsson / ERI-SD-004**: `partial`. Ericsson CUDB explicitly implements replication mechanisms, a geographically distributed database and automatic checking and restoration of replica consistency after network isolation.
    - Limit: Named Ericsson Cloud UDM & Activation and Centralized User Database products evidence is qualified against the generic declared system. Product replication and consistency mechanics do not establish the generic declared-system REST replication contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud UDM & Activation; Centralized User Database: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database

  - **Huawei / HWE-SD-004**: `partial`. Huawei SDM describes global-local architecture, FE/BE full-mesh redundancy and automatic subscriber-data migration from HSS to UDM.
    - Limit: Named Huawei SDM solution evidence is qualified against the generic declared system. Redundancy and migration capabilities do not establish the declared REST replication request, status or consistency contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SDM Solution: https://carrier.huawei.com/en/products/core-network/sdm

### Subscriber Profile Management

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-subscriber-profile-management`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal subscriber-data provider to internal machine consumer; located profile provisioning and subscription management capabilities do not verify one declared profile-maintenance REST direction..
- Pinned offering: Aggregated service contract of the Subscriber Data Management sub-system of a Mobile Core Network (EPC/5GC): Maintain subscriber profiles and subscriptions.
- Protocol and contract: Nokia describes unified real-time provisioning and consolidated subscriber profiles. Ericsson describes subscription management, consolidated profiles and a common validated provisioning interface with update notifications. Huawei describes unified subscriber data management and service provisioning. No common REST profile-maintenance contract is established. No common subscriber and profile identifiers, subscription attributes, create-update-delete request, profile response, REST resource, state model or error contract is established.
- Boundary identity: Subscriber-profile management capability is corroborated by all three publishers, but product provisioning and notification mechanics do not verify one declared REST boundary identity.
- Corroboration: All three publishers provide partial product-specific profile and subscription evidence. No exact common contract is established.
- Material gaps: Profile attribute semantics, subscription correlation, mutation operations, notification schemas, REST resources and common errors remain unverified; SD-001 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-SD-001**: `partial`. Nokia SDM provides unified real-time data provisioning through a single interface and a consolidated view of subscriber profile data; UDF stores subscription data in UDR.
    - Limit: Named Nokia Subscriber Data Management portfolio and white paper evidence is qualified against the generic declared system. Product provisioning and consolidated profiles do not establish the declared common REST profile-maintenance operations. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Subscriber Data Management; Subscriber Data Management white paper: https://www.nokia.com/core-networks/subscriber-data-management/; https://www.nokia.com/asset/f/210421/

  - **Ericsson / ERI-SD-001**: `partial`. Ericsson Cloud UDM & Activation provides subscription management and subscriber provisioning; CUDB consolidates subscriber profiles and validates and synchronizes data through a common provisioning interface with update notifications.
    - Limit: Named Ericsson Cloud UDM & Activation and Centralized User Database products evidence is qualified against the generic declared system. Product provisioning, synchronization and notifications do not establish the generic declared-system REST profile-maintenance contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud UDM & Activation; Centralized User Database: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database

  - **Huawei / HWE-SD-001**: `partial`. Huawei SDM manages subscriber data in a unified manner, supports unified service provisioning and centrally manages multi-generation subscription data.
    - Limit: Named Huawei SDM solution evidence is qualified against the generic declared system. Unified data and service provisioning do not establish the declared common REST profile-maintenance operations. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SDM Solution: https://carrier.huawei.com/en/products/core-network/sdm

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html
- https://www.nokia.com/asset/f/210529/
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller
- https://carrier.huawei.com/en/products/core-network/SmartPCC
- https://www.nokia.com/core-networks/subscriber-data-management/
- https://www.nokia.com/asset/f/210421/
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database
- https://carrier.huawei.com/en/products/core-network/sdm

## Coverage and handoff

Coverage becomes 176 reviewed / 451 unreviewed / 528 vendor-source rows. T4 is 24/42 reviewed; mobile core is 24/25 and RAN is 0/17. Batch 27 should review the next six T4 records (subscriber data management subscription change, cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, cell radio resource management cell configuration, cell radio resource management load balancing) after updated main and green CI are confirmed. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
