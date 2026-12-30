# CR-024 Tranche 4 batch 23 findings: mobile core charging boundaries

Review date: 2026-12-30. Scope: Mobile core and RAN Tranche 4 batch 23: balance management, charging data record generation, charging mediation, online charging authorization, quota reservation, rating engine interface.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 42 pinned T4 mobile core and RAN interfaces, 126 external-reference rows and 75 unique identifiers. The batch contains 18 vendor rows but 9 unique declared identifiers. Ratings are 13 partial / 5 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- NKC/ERI/MXX-OC-001 complete a four-record identifier-collision review across Balance Management, Charging Mediation, Online Charging Authorization and Rating Engine Interface. The collision requires class-wide owner/maintainer remediation, not silent identifier rewriting. OC-002 and OC-003 memberships are unique to Quota Reservation and Charging Data Record Generation respectively.
- Amdocs states in its saved full first-party Q1 2026 conference-call script that it closed the acquisition of Matrixx Software for $197 million cash at the end of Q1 (https://investors.amdocs.com/static-files/0c01ffb8-3ff9-485a-bffd-ccd43a21379a). Batch 23 therefore labels the publisher Amdocs Matrixx. Each Matrixx row contributes one publisher independent from Nokia and Ericsson; no separate Amdocs reference occurs in these records, so no independence zero or double-count adjustment is mechanically applied.
- Nokia and Matrixx provide explicit product-specific CDR, streaming, quota or rating evidence, but those mechanisms do not verify the declared file-transfer batch or common internal-machine REST contracts. Ericsson credit control and spending control are not treated as explicit quota reservation without a saved full operation-level read.
- One unavailable Amdocs product-page read, three truncated Nokia or Amdocs reads, and one secondary Nokia-hosted Analysys Mason article are excluded from claim support. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Balance Management

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-balance-management`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal charging provider to internal machine consumer; located balance and charging capabilities do not verify one declared prepaid-balance REST direction..
- Pinned offering: Service contract of the Charging Function sub-system of a Mobile Core Network (EPC/5GC): Maintains prepaid balances for subscribers.
- Protocol and contract: Nokia describes real-time rating and charging with online and offline charging, adaptive quota and TMF APIs. Ericsson describes real-time convergent charging, credit control, account balances and open APIs. Amdocs Matrixx describes concurrent balance updates and account, usage and balance queries through a product REST gateway. None establishes the declared common prepaid-balance operation. No common subscriber or account reference, prepaid-balance maintenance request, balance response, REST resource, error model or acknowledgement contract is established.
- Boundary identity: Balance-related capability is corroborated by Ericsson and Matrixx, but product queries, credit control and general Nokia charging do not verify one declared balance-maintenance boundary identity.
- Corroboration: Ericsson and Matrixx provide partial product-specific balance evidence; Nokia is capability-only. No exact common contract is established.
- Material gaps: Prepaid-balance semantics, subscriber scope, maintenance operation, request and response schemas, REST resource and common errors remain unverified; OC-001 is shared by four charging records.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-OC-001**: `capability_only`. Nokia Converged Charging provides real-time rating and charging, supports online and offline charging over 5G interfaces, and describes an adaptive quota algorithm and TMF APIs.
    - Limit: Named Nokia Converged Charging Release 24 product evidence is qualified against the generic declared system. These charging and quota capabilities do not explicitly establish maintenance of prepaid subscriber balances or a balance request-response schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Converged Charging Release 24 data sheet: https://www.nokia.com/asset/f/210529/

  - **Ericsson / ERI-OC-001**: `partial`. Ericsson Charging provides real-time convergent charging and operator credit control, lets subscribers remain informed about costs, balances and bonuses in real time, and the monetization portfolio describes rating and balance-management tools with industry-standard open APIs.
    - Limit: Named Ericsson Charging and Digital Monetization portfolio evidence is qualified against the generic declared system. Account visibility, credit control and portfolio-level balance management do not establish an operation that maintains prepaid balances through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Charging; Ericsson charging and billing solutions: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging; https://www.ericsson.com/en/oss-bss/monetization

  - **Amdocs Matrixx / MXX-OC-001**: `partial`. Amdocs Matrixx Charging supports concurrent balance updates, real-time views of balances and subscriptions, usage and balance visibility through APIs, and account, usage and balance queries through its Business API Gateway with REST/JSON and REST/XML interfaces.
    - Limit: Amdocs-owned Matrixx Charging product evidence is qualified against the generic declared system. Product-specific balance updates and gateway queries do not establish the generic declared-system prepaid-balance maintenance operation or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Matrixx Charging technical data sheet 05-2026: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf

### Charging Data Record Generation

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-charging-data-record-generation`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Internal charging provider to internal machine consumer; located streaming, event and file capabilities do not verify one declared CDR file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Charging Function sub-system of a Mobile Core Network (EPC/5GC): Generate charging data records.
- Protocol and contract: Nokia documents Kafka streaming of CDRs and EDRs. Ericsson documents real-time convergent charging and rating without an explicit CDR generation operation in the saved full reads. Matrixx documents charging-transaction EDRs, event streaming and CDR conversion through third-party mediation. These mechanisms do not establish a common file-transfer batch boundary. No common CDR schema, record-generation trigger, file naming or format, batch manifest, transfer endpoint, completion acknowledgement or error contract is established.
- Boundary identity: CDR and charging-event capabilities are present, but Kafka streams, product EDRs and third-party conversion are not one declared CDR-generation file batch identity.
- Corroboration: Nokia and Matrixx provide partial product-specific record evidence; Ericsson is capability-only. No exact common contract is established.
- Material gaps: CDR versus EDR semantics, generation trigger, record schema, batch boundaries, file-transfer mechanism and completion semantics remain unverified; OC-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-OC-003**: `partial`. Nokia Converged Charging describes Kafka streaming of CDRs or EDRs in real time to OSS and BSS systems for billing, revenue management and assurance, and lists 3GPP CDR parameter description TS 32.298 among supported standards.
    - Limit: Named Nokia Converged Charging Release 24 product evidence is qualified against the generic declared system. Kafka streaming and standards alignment do not establish the declared file-transfer batch mechanism, a common CDR schema or batch-completion contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Converged Charging Release 24 data sheet: https://www.nokia.com/asset/f/210529/

  - **Ericsson / ERI-OC-003**: `capability_only`. Ericsson describes a real-time convergent Online Charging System and real-time rating, charging and billing capabilities with industry-standard open APIs.
    - Limit: Named Ericsson Charging and Digital Monetization portfolio evidence is qualified against the generic declared system. These general charging capabilities do not establish explicit CDR generation, a record schema or the declared file-transfer batch operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Charging; Ericsson charging and billing solutions: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging; https://www.ericsson.com/en/oss-bss/monetization

  - **Amdocs Matrixx / MXX-OC-003**: `partial`. Amdocs Matrixx Charging generates Event Detail Records for charging transactions with charge-record and balance-impact information, streams events near real time to external billing and revenue-management systems, and supports CDR and TAP conversion through third-party mediation plus file-based and stream inputs.
    - Limit: Amdocs-owned Matrixx Charging product evidence is qualified against the generic declared system. Product EDRs, near-real-time streams and third-party CDR conversion do not establish that the product generates the declared CDR file batch or a common internal-machine transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Matrixx Charging technical data sheet 05-2026: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf

### Charging Mediation

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-charging-mediation`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Internal charging provider to internal machine billing consumer; located suite integration, streaming and third-party mediation do not verify one declared file-transfer batch direction..
- Pinned offering: Service contract of the Charging Function sub-system of a Mobile Core Network (EPC/5GC): Mediates charging records to billing systems.
- Protocol and contract: Nokia describes adjacent mediation capability and CDR streaming. Ericsson describes pre-integrated mediation within its charging and monetization portfolio. Matrixx describes Kafka offline-event streaming, third-party conversion of CDRs and TAP records, and billing data files. No common charging-record mediation file batch is established. No common input CDR schema, normalization and enrichment rules, billing-target mapping, batch file format, transfer endpoint, acknowledgement or error contract is established.
- Boundary identity: Mediation-related capabilities are corroborated, but adjacent suite modules, streaming and third-party conversion do not verify the boundary identity of mediating charging records to billing systems.
- Corroboration: Matrixx provides partial product-specific mediation evidence; Nokia and Ericsson are capability-only. No exact common contract is established.
- Material gaps: Normalization semantics, billing-target mapping, file/batch mechanics, ownership of the mediation function and common errors remain unverified; OC-001 is shared by four charging records.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-OC-001**: `capability_only`. Nokia Converged Charging describes adjacent BSS capabilities including mediation and billing, and separately describes Kafka streaming of CDRs or EDRs to OSS and BSS systems.
    - Limit: Named Nokia Converged Charging Release 24 product evidence is qualified against the generic declared system. An adjacent mediation mention and CDR streaming do not establish normalization and delivery of charging records to billing through the declared file-transfer batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Converged Charging Release 24 data sheet: https://www.nokia.com/asset/f/210529/

  - **Ericsson / ERI-OC-001**: `capability_only`. Ericsson Charging is described as pre-integrated with mediation, and Ericsson Digital Monetization Platform brings together Charging, Billing and Mediation with TM Forum-aligned open APIs.
    - Limit: Named Ericsson Charging and Digital Monetization portfolio evidence is qualified against the generic declared system. Suite-level pre-integration does not establish charging-record normalization, billing-target mapping or the declared internal-machine file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Charging; Ericsson charging and billing solutions: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging; https://www.ericsson.com/en/oss-bss/monetization

  - **Amdocs Matrixx / MXX-OC-001**: `partial`. Amdocs Matrixx Charging supports offline rating through Kafka streaming of offline charging events or records, or conversion of CDRs and TAP records into Diameter Ro requests using third-party mediation; its architecture also identifies mediation, billing data files and file-based or stream inputs.
    - Limit: Amdocs-owned Matrixx Charging product evidence is qualified against the generic declared system. Third-party mediation, Kafka and Diameter conversion plus product architecture labels do not establish the declared common file-transfer batch mediation operation or schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Matrixx Charging technical data sheet 05-2026: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf

### Online Charging Authorization

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-online-charging-authorization`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal charging provider to internal machine consumer; located online-charging and credit-control capabilities do not verify one declared session-authorization REST direction..
- Pinned offering: Aggregated service contract of the Charging Function sub-system of a Mobile Core Network (EPC/5GC): Authorize sessions in real time against balance.
- Protocol and contract: Nokia supports online and offline 5G charging over HTTP/2 SBI. Ericsson describes a real-time convergent OCS with credit and spending control. Matrixx describes preauthorization and real-time credit control across 5G CCS/CHF and 4G OCS with session and event charging. No common REST authorization contract is established. No common session reference, requested-service or usage units, balance-check request, authorization decision, reservation identifier, REST resource, response code or error contract is established.
- Boundary identity: Online-charging capability is corroborated, but product SBI, credit control and preauthorization mechanics do not verify one declared internal-machine REST authorization identity.
- Corroboration: All three publishers provide partial product-specific online-charging evidence. No exact common contract is established.
- Material gaps: Session authorization semantics, balance evaluation, decision and reservation schemas, REST operation and common failure behavior remain unverified; OC-001 is shared by four charging records.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-OC-001**: `partial`. Nokia Converged Charging provides real-time rating and charging, supports online and offline charging on N40, N41 and N44 5G interfaces, uses HTTP/2 SBI, and describes an adaptive quota algorithm.
    - Limit: Named Nokia Converged Charging Release 24 product evidence is qualified against the generic declared system. Online-charging support and quota algorithms do not establish an explicit real-time session-authorization-against-balance REST operation or common decision schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Converged Charging Release 24 data sheet: https://www.nokia.com/asset/f/210529/

  - **Ericsson / ERI-OC-001**: `partial`. Ericsson Charging is a single convergent Online Charging System providing real-time convergent charging, operator credit control and consumer spending control.
    - Limit: Named Ericsson Charging and Digital Monetization portfolio evidence is qualified against the generic declared system. Real-time OCS and credit control do not establish the declared session-authorization request, balance evaluation or REST response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Charging; Ericsson charging and billing solutions: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging; https://www.ericsson.com/en/oss-bss/monetization

  - **Amdocs Matrixx / MXX-OC-001**: `partial`. Amdocs Matrixx Charging provides preauthorization and real-time credit control across 5G CCS/CHF and 4G OCS, supports session-based and event-based charging with reservation, authorization and quota management, and checks sufficient subscriber balance before service usage.
    - Limit: Amdocs-owned Matrixx Charging product evidence is qualified against the generic declared system. Product-specific preauthorization over Diameter, 5G SBA and gateway interfaces does not establish the generic declared-system internal REST authorization contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Matrixx Charging technical data sheet 05-2026: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf

### Quota Reservation

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-quota-reservation`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal charging provider to internal machine consumer; located quota and spending-control capabilities do not verify one declared reserve-and-deduct REST direction..
- Pinned offering: Aggregated service contract of the Charging Function sub-system of a Mobile Core Network (EPC/5GC): Reserve and deduct quota during usage.
- Protocol and contract: Nokia describes an adaptive quota algorithm and online charging. Ericsson describes credit and spending control without an explicit quota-reservation operation in the saved full reads. Matrixx describes reservation, dynamic quota allocation and adaptive quota sizes returned to the network. No common REST quota contract is established. No common quota type and units, reservation request, granted-quota response, deduction record, reservation identifier, validity period, REST resource or error contract is established.
- Boundary identity: Quota-related capability is corroborated by Nokia and Matrixx, but algorithms, spending control and network quota allocation do not verify one declared reserve-and-deduct boundary identity.
- Corroboration: Nokia and Matrixx provide partial product-specific quota evidence; Ericsson is capability-only. No exact common contract is established.
- Material gaps: Reservation and deduction semantics, quota units, grant and validity schemas, REST operation and common errors remain unverified; OC-002 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-OC-002**: `partial`. Nokia Converged Charging describes a unique adaptive quota algorithm alongside real-time online and offline charging, HTTP/2 SBI and TMF API implementation.
    - Limit: Named Nokia Converged Charging Release 24 product evidence is qualified against the generic declared system. An adaptive quota algorithm does not establish explicit quota reservation and deduction operations, granted-unit schemas or the declared REST request-response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Converged Charging Release 24 data sheet: https://www.nokia.com/asset/f/210529/

  - **Ericsson / ERI-OC-002**: `capability_only`. Ericsson Charging provides real-time convergent charging with operator credit control, consumer spending control and real-time account cost and balance visibility.
    - Limit: Named Ericsson Charging and Digital Monetization portfolio evidence is qualified against the generic declared system. Credit and spending control do not establish explicit quota reservation and deduction, granted-unit responses or the declared REST operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Charging; Ericsson charging and billing solutions: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging; https://www.ericsson.com/en/oss-bss/monetization

  - **Amdocs Matrixx / MXX-OC-002**: `partial`. Amdocs Matrixx Charging supports session and event charging with flexible reservation, authorization and quota management, dynamic quota allocation and balance management; its Adaptive Quota Management adjusts quota sizes and expiration times returned to the network.
    - Limit: Amdocs-owned Matrixx Charging product evidence is qualified against the generic declared system. Product-specific dynamic and adaptive network quota mechanics do not establish the generic declared-system internal REST reserve-and-deduct contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Matrixx Charging technical data sheet 05-2026: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf

### Rating Engine Interface

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-rating-engine-interface`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal charging provider to internal machine rating consumer; located rating and API capabilities do not verify one declared usage-event REST direction..
- Pinned offering: Service contract of the Charging Function sub-system of a Mobile Core Network (EPC/5GC): Feeds usage events to the rating function for price determination.
- Protocol and contract: Nokia provides real-time rating and charging with HTTP/2 SBI and TMF APIs. Ericsson describes real-time rating and unified rating and billing with 3GPP and TMF-compliant APIs. Matrixx provides configurable real-time convergent rating and a REST Business API Gateway. No common usage-event feeding contract is established. No common usage-event schema, rating request, price-determination response, rating-rule reference, REST resource, error model or acknowledgement contract is established.
- Boundary identity: Rating capability is corroborated, but product rating engines, charging interfaces and API gateways do not verify one declared usage-event feeding boundary identity.
- Corroboration: All three publishers provide partial product-specific rating evidence. No exact common contract is established.
- Material gaps: Usage-event semantics, rating-rule references, price-determination response, REST operation and common errors remain unverified; OC-001 is shared by four charging records.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-OC-001**: `partial`. Nokia Converged Charging provides real-time rating and charging, recurrent and one-time charges, HTTP/2 SBI for 5G integration, and TMF APIs across modules.
    - Limit: Named Nokia Converged Charging Release 24 product evidence is qualified against the generic declared system. General rating and charging APIs do not establish an explicit usage-event feed for price determination or a common REST request-response schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Converged Charging Release 24 data sheet: https://www.nokia.com/asset/f/210529/

  - **Ericsson / ERI-OC-001**: `partial`. Ericsson describes real-time rating and charging, unified rating and billing for real-time monetization, and 3GPP and TMF-compliant APIs for integration.
    - Limit: Named Ericsson Charging and Digital Monetization portfolio evidence is qualified against the generic declared system. Portfolio-level rating and standards-aligned APIs do not establish the declared usage-event feed, price-determination response or common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Charging; Ericsson charging and billing solutions: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging; https://www.ericsson.com/en/oss-bss/monetization

  - **Amdocs Matrixx / MXX-OC-001**: `partial`. Amdocs Matrixx Charging provides configurable real-time convergent rating and charging, immediately loadable rating rules, parallel event reprocessing, and a Business API Gateway supporting REST/JSON and REST/XML northbound integrations.
    - Limit: Amdocs-owned Matrixx Charging product evidence is qualified against the generic declared system. Product rating rules, event reprocessing and gateway APIs do not establish the generic declared-system usage-event feeding operation or common price-determination contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Matrixx Charging technical data sheet 05-2026: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://documentation.nokia.com/mag-c/25-3/books/cpf/accounting-charging.html | truncated | The automated Nokia MAG-c read was truncated. It is not used for claim support even though the visible excerpt discusses Nchf_ConvergedCharging operations. |
| https://www.nokia.com/blog/the-5g-converged-charging-system-a-gamechanger-for-telco-charging-models-and-strategies/ | secondary | The Nokia-hosted article explicitly forms part of a series with Analysys Mason. It is treated as secondary conceptual material and is not used as first-party product proof. |
| https://www.amdocs.com/products-services/bss-oss/monetization/matrixx-charging | unavailable_or_unusable | The direct Amdocs product-page read returned no usable page content and is not relied on. |
| https://investors.amdocs.com/news-releases/news-release-details/first-quarter-results-fiscal-2026 | truncated | The automated Amdocs results-release read was truncated and is not used for ownership or product claims. |
| https://investors.amdocs.com/static-files/302068ab-16b6-4716-a460-609c5ad968cb | truncated | The automated Amdocs Form 6-K read was truncated and is not used for ownership or product claims. |

## Source appendix

- https://www.nokia.com/asset/f/210529/
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging
- https://www.ericsson.com/en/oss-bss/monetization
- https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf

## Coverage and handoff

Coverage becomes 158 reviewed / 469 unreviewed / 474 vendor-source rows. T4 is 6/42 reviewed; mobile core is 6/25 and RAN is 0/17. Batch 24 should review T4 register records 7-12 after updated main and green CI are confirmed. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
