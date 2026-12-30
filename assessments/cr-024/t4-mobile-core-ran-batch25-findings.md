# CR-024 Tranche 4 batch 25 findings: mobile core session establishment and policy control boundaries

Review date: 2026-12-30. Scope: Mobile core and RAN Tranche 4 batch 25: session establishment, charging policy control, policy decision delivery, policy reporting, qos policy enforcement, sponsorship policy.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 42 pinned T4 mobile core and RAN interfaces, 126 external-reference rows and 75 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 8 partial / 10 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- ERI-PC-002 across Charging Policy Control, Policy Reporting, Sponsorship Policy, policy control usage quota enforcement; HWE-PC-002 across Charging Policy Control, Policy Reporting, Sponsorship Policy, policy control usage quota enforcement; NKC-PC-002 across Charging Policy Control, Policy Reporting, Sponsorship Policy, policy control usage quota enforcement. Shared identifiers require class-wide owner/maintainer remediation, not silent identifier rewriting.
- NKC/ERI/HWE-PC-002 collision review remains incomplete because Usage Quota Enforcement is still unreviewed and assigned to batch 26. No silent identifier rewriting is made.
- No saved full first-party read establishes the declared batch file-transfer/internal-analyst policy reporting boundary or explicit sponsored-data policy application. Adjacent spending-limit, personalized-offering and bundle capabilities remain capability-only.
- Session establishment is explicitly described by all three publishers, but session release and common internal-machine REST establishment-and-release semantics remain unverified.
- 6 unavailable, truncated, secondary or otherwise excluded reads do not support claim text. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Session Establishment

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-session-establishment`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal mobility/session provider to internal machine consumer; located session establishment and management capabilities do not verify one declared establishment-and-release REST direction..
- Pinned offering: Aggregated service contract of the Mobility & Session Management sub-system of a Mobile Core Network (EPC/5GC): Establish and release user data sessions.
- Protocol and contract: Nokia explicitly describes SMF session establishment and management. Ericsson describes PDU session establishment through NAS and SMF implementation. ZTE explicitly establishes PDU-session information and the user-plane data channel. None establishes a common REST contract or explicit session release. No common UE and session reference, establishment request, release request, session identifier, result schema, REST resource, state model or error contract is established.
- Boundary identity: Session establishment is corroborated by all three publishers, but product NAS, SMF and user-plane mechanics do not verify one declared combined establishment-and-release boundary identity.
- Corroboration: All three publishers provide partial product-specific establishment evidence. No exact common contract or complete release evidence is established.
- Material gaps: Session-release semantics, correlation identifiers, establishment and release schemas, REST operations, state transitions and common errors remain unverified; MS-002 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-MS-002**: `partial`. Nokia Cloud Packet Core states that the Session Management Function establishes and manages sessions for all access types; the 5G Core portfolio describes establishing connectivity.
    - Limit: Named Nokia Cloud Packet Core and 5G Core portfolio evidence is qualified against the generic declared system. Session establishment and management are explicit, but session release and a common internal-machine REST request-response schema are not established. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Cloud Packet Core; Nokia 5G Core: https://www.nokia.com/asset/f/206491/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-MS-002**: `partial`. Ericsson states that PDU session establishment signaling from the AMF is communicated through NAS, and Packet Core Controller provides session control and implements the SMF.
    - Limit: Named Ericsson Packet Core Controller product and hybrid-core architecture article evidence is qualified against the generic declared system. Product NAS and SMF evidence does not establish session release or the declared common REST establishment and release contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Packet Core Controller; Hybrid 5G Core network with legacy device support: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller; https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g

  - **ZTE / ZTE-MS-002**: `partial`. ZTE explicitly establishes UE PDU-session information, controls establishment of the user-plane data channel and maintains the user PDU-session context.
    - Limit: Named ZTE 5G Common Core Control Plane product evidence is qualified against the generic declared system. Explicit establishment evidence does not establish session release or the generic declared-system internal REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Common Core Control Plane: https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

### Charging Policy Control

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-charging-policy-control`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal policy provider to internal machine consumer; located policy and charging rule capabilities do not verify one declared charging-treatment REST direction..
- Pinned offering: Service contract of the Policy Control sub-system of a Mobile Core Network (EPC/5GC): Controls charging treatment per policy rules.
- Protocol and contract: Nokia describes PCF policy rules and charging control plus Converged Charging real-time rating. Ericsson SAPC explicitly describes policy control and charging rules. Huawei SmartPCC describes session and other policy control but the saved full page does not explicitly describe charging treatment. No common REST contract is established. No common subscriber and session reference, policy identifier, charging-treatment request, decision response, REST resource, state model or error contract is established.
- Boundary identity: Charging-related policy capability is corroborated by Nokia and Ericsson; Huawei remains capability-only for the declared charging-treatment boundary.
- Corroboration: Nokia and Ericsson provide partial product-specific evidence; Huawei is capability-only. No exact common contract is established.
- Material gaps: Charging-treatment semantics, policy correlation, request and decision schemas, REST operation and common errors remain unverified; PC-002 is shared with Policy Reporting, Sponsorship Policy and the still-unreviewed Usage Quota Enforcement.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-PC-002**: `partial`. Nokia PCF provides policy rules for control-plane functions and supports 5G QoS policy and charging control; Nokia Converged Charging Release 24 provides real-time rating and charging capabilities.
    - Limit: Named Nokia PCF, Converged Charging Release 24 and 5G Core material evidence is qualified against the generic declared system. These product capabilities do not establish control of charging treatment through the generic declared-system REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia PCF glossary; Nokia Converged Charging Release 24; Nokia 5G Core: https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html; https://www.nokia.com/asset/f/210529/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-PC-002**: `partial`. Ericsson SAPC is responsible for policy control and charging rules that define supported services and applications, and supports policies per subscriber or subscriber group.
    - Limit: Named Ericsson Cloud Core Policy Controller and Service-Aware Policy Controller products evidence is qualified against the generic declared system. Product policy and charging rules do not establish the declared common REST charging-treatment operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud Core Policy Controller; Service-Aware Policy Controller: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller

  - **Huawei / HWE-PC-002**: `capability_only`. Huawei SmartPCC supports session-management, access, mobility and UE policies and diversified policy control for differentiated SLA service configuration.
    - Limit: Named Huawei SmartPCC solution evidence is qualified against the generic declared system. The saved full SmartPCC page does not explicitly establish charging-treatment control or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SmartPCC Solution: https://carrier.huawei.com/en/products/core-network/SmartPCC

### Policy Decision Delivery

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-policy-decision-delivery`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal policy provider to internal machine consumer; located policy decision and control capabilities do not verify one declared policy-decision delivery REST direction..
- Pinned offering: Aggregated service contract of the Policy Control sub-system of a Mobile Core Network (EPC/5GC): Deliver policy decisions to network elements.
- Protocol and contract: Nokia PCF provides policy rules for control-plane functions and accesses subscription information for policy decisions. Ericsson describes PCF/PCRF and SM-PCF policy control and dynamic service-delivery settings. Huawei describes diversified policy control. None establishes a common policy-decision delivery REST contract. No common policy and network-element identifiers, decision payload, delivery request, acknowledgement, REST resource, state model or error contract is established.
- Boundary identity: Policy-decision capability is located, but product control functions and service settings do not verify delivery to network elements as one declared boundary identity.
- Corroboration: Nokia provides partial decision-rule evidence; Ericsson and Huawei are capability-only for explicit decision delivery. No exact common contract is established.
- Material gaps: Decision payload semantics, target network-element identity, delivery acknowledgement, REST operation and common errors remain unverified; PC-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-PC-003**: `partial`. Nokia PCF provides policy rules for control-plane functions, including network slicing, and accesses subscription information for policy decisions.
    - Limit: Named Nokia PCF, Converged Charging Release 24 and 5G Core material evidence is qualified against the generic declared system. Providing rules to control-plane functions does not establish the declared network-element delivery operation, acknowledgement or REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia PCF glossary; Nokia Converged Charging Release 24; Nokia 5G Core: https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html; https://www.nokia.com/asset/f/210529/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-PC-003**: `capability_only`. Ericsson CCPC includes PCF and PCRF functionality and SM-PCF for session-management control, while SAPC provides centralized policy management.
    - Limit: Named Ericsson Cloud Core Policy Controller and Service-Aware Policy Controller products evidence is qualified against the generic declared system. Centralized policy control and SM-PCF functionality do not explicitly establish delivery of policy decisions to network elements through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud Core Policy Controller; Service-Aware Policy Controller: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller

  - **Huawei / HWE-PC-003**: `capability_only`. Huawei SmartPCC supports session-management and other policy types and diversified policy control for differentiated SLA service configuration.
    - Limit: Named Huawei SmartPCC solution evidence is qualified against the generic declared system. General policy control does not explicitly establish policy-decision delivery to network elements or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SmartPCC Solution: https://carrier.huawei.com/en/products/core-network/SmartPCC

### Policy Reporting

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-policy-reporting`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal policy provider to internal analyst consumer; located policy management and adjacent charging reporting do not verify one declared batch file-transfer direction..
- Pinned offering: Service contract of the Policy Control sub-system of a Mobile Core Network (EPC/5GC): Reports on policy rule usage and enforcement.
- Protocol and contract: Nokia Converged Charging lists Spending Limit Reporting over a Sy reference point, which is adjacent to but not a policy-rule usage and enforcement report. Ericsson and Huawei saved pages describe policy management and control without establishing the declared report. No batch file-transfer contract is established. No common report identifier, policy-rule usage and enforcement measures, batch file format, transfer schedule, analyst delivery endpoint, acknowledgement or error contract is established.
- Boundary identity: Adjacent policy and spending-limit capabilities do not verify the boundary identity of batch policy usage and enforcement reporting to an internal analyst.
- Corroboration: All three publishers are capability-only for the declared file-transfer batch reporting boundary. No exact common contract is established.
- Material gaps: Report content, usage and enforcement metrics, file schema, batch timing, transfer protocol, analyst endpoint and common errors remain unverified; PC-002 collision review remains open for Usage Quota Enforcement.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-PC-002**: `capability_only`. Nokia Converged Charging Release 24 lists Spending Limit Reporting over the Sy reference point and Spending Limit Control Service, while Nokia PCF provides policy rules.
    - Limit: Named Nokia PCF, Converged Charging Release 24 and 5G Core material evidence is qualified against the generic declared system. Spending-limit reporting is adjacent evidence, not a batch file transfer of policy-rule usage and enforcement reports to an internal analyst. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia PCF glossary; Nokia Converged Charging Release 24; Nokia 5G Core: https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html; https://www.nokia.com/asset/f/210529/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-PC-002**: `capability_only`. Ericsson SAPC provides centralized policy management and policies per user or user group, and CCPC includes PCF and PCRF functionality.
    - Limit: Named Ericsson Cloud Core Policy Controller and Service-Aware Policy Controller products evidence is qualified against the generic declared system. The saved full pages do not establish batch reporting of policy-rule usage and enforcement through file transfer. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud Core Policy Controller; Service-Aware Policy Controller: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller

  - **Huawei / HWE-PC-002**: `capability_only`. Huawei SmartPCC supports session-management, access, mobility and UE policies and diversified policy control.
    - Limit: Named Huawei SmartPCC solution evidence is qualified against the generic declared system. The saved full page does not establish policy-rule usage and enforcement reporting or the declared batch file-transfer boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SmartPCC Solution: https://carrier.huawei.com/en/products/core-network/SmartPCC

### QoS Policy Enforcement

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-qos-policy-enforcement`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal policy provider to internal machine consumer; located QoS and policy control capabilities do not verify one declared per-subscription enforcement REST direction..
- Pinned offering: Aggregated service contract of the Policy Control sub-system of a Mobile Core Network (EPC/5GC): Enforce quality-of-service policies per subscription.
- Protocol and contract: Nokia PCF explicitly supports 5G QoS policy and charging control, and the 5G Core portfolio describes policy rules and enforcement. Ericsson CCPC dynamically optimizes service-delivery settings for expected QoE and SAPC supports per-user policies. Huawei describes differentiated experience and SLA policy control. No common REST enforcement contract is established. No common subscription and session reference, QoS profile, enforcement request, applied-policy response, REST resource, state model or error contract is established.
- Boundary identity: QoS-related policy capability is corroborated by Nokia and Ericsson; Huawei provides adjacent differentiated-experience evidence but not explicit per-subscription QoS enforcement in the saved full page.
- Corroboration: Nokia and Ericsson provide partial product-specific evidence; Huawei is capability-only. No exact common contract is established.
- Material gaps: Per-subscription QoS semantics, profile and session correlation, enforcement request and result schemas, REST operation and common errors remain unverified; PC-001 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-PC-001**: `partial`. Nokia PCF supports 5G QoS policy and charging control functions, and the Nokia 5G Core portfolio describes policy rules and enforcement.
    - Limit: Named Nokia PCF, Converged Charging Release 24 and 5G Core material evidence is qualified against the generic declared system. General QoS policy and enforcement capabilities do not establish the declared per-subscription REST enforcement operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia PCF glossary; Nokia Converged Charging Release 24; Nokia 5G Core: https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html; https://www.nokia.com/asset/f/210529/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-PC-001**: `partial`. Ericsson CCPC dynamically optimizes service-delivery settings to fulfill commercial requirements and expected Quality of Experience, and SAPC supports policies per user or user group.
    - Limit: Named Ericsson Cloud Core Policy Controller and Service-Aware Policy Controller products evidence is qualified against the generic declared system. QoE-oriented service settings and per-user policies do not establish the declared per-subscription QoS enforcement request and response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud Core Policy Controller; Service-Aware Policy Controller: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller

  - **Huawei / HWE-PC-001**: `capability_only`. Huawei SmartPCC provides differentiated experience control based on user, application and location and diversified policy control for differentiated SLA service configuration.
    - Limit: Named Huawei SmartPCC solution evidence is qualified against the generic declared system. The saved full page does not explicitly establish per-subscription QoS enforcement or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SmartPCC Solution: https://carrier.huawei.com/en/products/core-network/SmartPCC

### Sponsorship Policy

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-sponsorship-policy`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal policy provider to internal machine consumer; located personalized offering and policy capabilities do not verify one declared sponsored-data REST direction..
- Pinned offering: Service contract of the Policy Control sub-system of a Mobile Core Network (EPC/5GC): Applies sponsored data policies to sessions.
- Protocol and contract: Nokia describes real-time charging, monetization and PCF policy control. Ericsson SAPC describes personalized offerings using subscriber, time, location, service and charging parameters. Huawei SmartPCC describes flexible multi-dimensional bundles and differentiated SLA policies. None of the saved full reads explicitly establishes sponsored-data policies for sessions or a common REST contract. No common sponsor, subscriber and session reference, sponsored-data rule, eligibility request, charging decision response, REST resource, state model or error contract is established.
- Boundary identity: Adjacent monetization, personalization and bundle capabilities do not verify the boundary identity of applying sponsored-data policies to sessions.
- Corroboration: All three publishers are capability-only for the declared sponsorship boundary. No exact common contract is established.
- Material gaps: Sponsor identity, sponsored-service eligibility, session correlation, charging treatment, request and decision schemas, REST operation and common errors remain unverified; PC-002 collision review remains open for Usage Quota Enforcement.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-PC-002**: `capability_only`. Nokia Converged Charging describes real-time rating and charging for new monetization opportunities, and Nokia PCF supports policy and charging control functions.
    - Limit: Named Nokia PCF, Converged Charging Release 24 and 5G Core material evidence is qualified against the generic declared system. General monetization and charging control do not explicitly establish sponsored-data policies applied to sessions. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia PCF glossary; Nokia Converged Charging Release 24; Nokia 5G Core: https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html; https://www.nokia.com/asset/f/210529/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-PC-002**: `capability_only`. Ericsson SAPC supports personalized service offerings based on user profile, time of day, location, service type and charging characteristics, with policies per subscriber or group.
    - Limit: Named Ericsson Cloud Core Policy Controller and Service-Aware Policy Controller products evidence is qualified against the generic declared system. Personalized offerings and charging parameters do not explicitly establish sponsored-data policy application to sessions or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud Core Policy Controller; Service-Aware Policy Controller: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller

  - **Huawei / HWE-PC-002**: `capability_only`. Huawei SmartPCC allows flexible multi-dimensional bundles and provides diversified policy control for differentiated SLA service configuration.
    - Limit: Named Huawei SmartPCC solution evidence is qualified against the generic declared system. Flexible bundles and SLA policies do not explicitly establish sponsored-data policies for sessions or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SmartPCC Solution: https://carrier.huawei.com/en/products/core-network/SmartPCC

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://carrier.huawei.com/en/products/core-network-v3/convergent-data-solution/smartpcc-solution | unavailable_or_unusable | The automated Huawei SmartPCC read returned 404 and is not used for claim support. |
| https://carrier.huawei.com/en/products/core-network-v3/convergent-data/UPCC | unavailable_or_unusable | The automated Huawei UPCC read returned 404 and is not used for claim support. |
| https://carrier.huawei.com/en/products/core-network/smartpcc-solution | unavailable_or_unusable | The automated alternate Huawei SmartPCC read returned 404 and is not used for claim support. |
| https://documentation.nokia.com/mag-c/25-3/books/cpf/fixed-wireless-access-sessions.html | truncated | The automated Nokia FWA session read was truncated and is not used for claim support. |
| https://documentation.nokia.com/mag-c/25-3/books/cpf/accounting-charging.html | truncated | The automated Nokia accounting and charging read was truncated and is not used for claim support. |
| https://www.nokia.com/asset/f/207513/ | truncated | The automated Nokia cloud-native packet-core read was truncated and is not used for claim support. |

## Source appendix

- https://www.nokia.com/asset/f/206491/
- https://www.nokia.com/core-networks/5g-core/
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller
- https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g
- https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane
- https://documentation.nokia.com/nsp/24-4/Glossary/PCF.html
- https://www.nokia.com/asset/f/210529/
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/cloud-core-policy-controller
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/policy-control/service-aware-policy-controller
- https://carrier.huawei.com/en/products/core-network/SmartPCC

## Coverage and handoff

Coverage becomes 170 reviewed / 457 unreviewed / 510 vendor-source rows. T4 is 18/42 reviewed; mobile core is 18/25 and RAN is 0/17. Batch 26 should review the next six T4 records (policy control usage quota enforcement, subscriber data management authentication vector provisioning, subscriber data management consent management, subscriber data management family group subscription, subscriber data management subscriber data replication, subscriber data management subscriber profile management) after updated main and green CI are confirmed. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
