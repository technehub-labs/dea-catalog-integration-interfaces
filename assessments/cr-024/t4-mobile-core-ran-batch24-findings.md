# CR-024 Tranche 4 batch 24 findings: mobile core mobility and session management boundaries

Review date: 2026-12-30. Scope: Mobile core and RAN Tranche 4 batch 24: bearer & pdu continuity, detach management, handover execution, mobility registration update, paging, registration & authentication.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 42 pinned T4 mobile core and RAN interfaces, 126 external-reference rows and 75 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 10 partial / 8 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- ERI-MS-001 across Mobility Registration Update, Paging, Registration & Authentication; NKC-MS-001 across Mobility Registration Update, Paging, Registration & Authentication; ZTE-MS-001 across Mobility Registration Update, Paging, Registration & Authentication. Shared identifiers require class-wide owner/maintainer remediation, not silent identifier rewriting.
- No saved full first-party read establishes explicit inactive-UE detach through the declared internal-machine REST request-response boundary. General access, connection and mobility management remains capability-only for that record.
- Ericsson adaptive paging and IP-address preservation, and ZTE registration state, user reachability and SSC continuity, are product-specific evidence. They do not establish common internal-machine REST operations or cross-vendor schemas.
- 4 unavailable, truncated, secondary or otherwise excluded reads do not support claim text. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Bearer & PDU Continuity

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-bearer-pdu-continuity`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal mobility/session provider to internal machine consumer; located session-anchor and continuity capabilities do not verify one declared REST continuity direction..
- Pinned offering: Aggregated service contract of the Mobility & Session Management sub-system of a Mobile Core Network (EPC/5GC): Maintain bearer and PDU session continuity.
- Protocol and contract: Nokia describes AMF access termination and SMF session establishment and management. Ericsson describes IP-address retention during 4G/5G mobility with sessions anchored in SMF+PGW-C. ZTE explicitly manages session continuity at handover with SSC modes 1, 2 and 3. No common REST continuity contract is established. No common UE or PDU-session reference, continuity-mode request, anchor-preservation response, REST resource, state model or error contract is established.
- Boundary identity: Session-continuity capability is corroborated by Ericsson and ZTE, but product anchor and SSC mechanics do not verify one declared REST boundary identity.
- Corroboration: Ericsson and ZTE provide partial product-specific continuity evidence; Nokia is capability-only. No exact common contract is established.
- Material gaps: Continuity modes, session correlation, anchor selection, request and response schemas, REST operation and common errors remain unverified; MS-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-MS-003**: `capability_only`. Nokia Cloud Packet Core describes an AMF that terminates access-network interfaces and an SMF that establishes and manages sessions for all access types; the 5G Core portfolio describes connectivity, mobility and session restoration capabilities.
    - Limit: Named Nokia Cloud Packet Core and 5G Core portfolio evidence is qualified against the generic declared system. General session management and restoration do not explicitly establish bearer and PDU-session continuity operations or a REST continuity schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Cloud Packet Core; Nokia 5G Core: https://www.nokia.com/asset/f/206491/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-MS-003**: `partial`. Ericsson describes retention of the IP address during mobility between E-UTRAN and NG-RAN as a prerequisite for uninterrupted service, with PDU sessions always anchored in SMF+PGW-C; Packet Core Controller also describes service continuation during network disturbance.
    - Limit: Named Ericsson Packet Core Controller product and hybrid-core architecture article evidence is qualified against the generic declared system. Product-specific anchor preservation and service continuation do not establish the declared common REST bearer and PDU-continuity operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Packet Core Controller; Hybrid 5G Core network with legacy device support: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller; https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g

  - **ZTE / ZTE-MS-003**: `partial`. ZTE 5G Common Core establishes and maintains UE PDU-session information and explicitly manages session continuity at handover, including SSC modes 1, 2 and 3 and multiple user-plane anchors.
    - Limit: Named ZTE 5G Common Core Control Plane product evidence is qualified against the generic declared system. Explicit product SSC and anchor mechanics do not establish the generic declared-system internal REST continuity contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Common Core Control Plane: https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

### Detach Management

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-detach-management`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal mobility/session provider to internal machine consumer; located access and connection management does not verify one declared inactive-UE detach REST direction..
- Pinned offering: Aggregated service contract of the Mobility & Session Management sub-system of a Mobile Core Network (EPC/5GC): Detach inactive user equipment.
- Protocol and contract: Nokia describes AMF and SMF functions and general mobility management. Ericsson describes access, session and mobility control. ZTE describes registration, N2 session and UE connection-status management. None of the saved full reads establishes an explicit inactive-UE detach operation through the declared REST boundary. No common UE identifier, inactivity criterion, detach request, detach cause, acknowledgement, REST resource, state transition or error contract is established.
- Boundary identity: General connection and mobility capabilities do not establish the boundary identity of detaching inactive user equipment.
- Corroboration: All three publishers are capability-only for the declared detach boundary. No exact common contract is established.
- Material gaps: Inactive-UE detection, detach trigger, cause and acknowledgement schemas, REST operation and common state semantics remain unverified; MS-005 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-MS-005**: `capability_only`. Nokia Cloud Packet Core describes AMF access termination and SMF session management, while the 5G Core portfolio describes authorizing service, connectivity and mobility management.
    - Limit: Named Nokia Cloud Packet Core and 5G Core portfolio evidence is qualified against the generic declared system. General access, session and mobility functions do not establish an explicit inactive-UE detach operation or REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Cloud Packet Core; Nokia 5G Core: https://www.nokia.com/asset/f/206491/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-MS-005**: `capability_only`. Ericsson Packet Core Controller provides access, session, mobility and gateway control functions and implements AMF and SMF control-plane network functions.
    - Limit: Named Ericsson Packet Core Controller product and hybrid-core architecture article evidence is qualified against the generic declared system. General access and mobility control does not establish explicit detachment of inactive user equipment or a common REST detach contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Packet Core Controller; Hybrid 5G Core network with legacy device support: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller; https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g

  - **ZTE / ZTE-MS-005**: `capability_only`. ZTE 5G Common Core describes registration management, maintenance of N2 sessions and UE connection status, and user-reachability management.
    - Limit: Named ZTE 5G Common Core Control Plane product evidence is qualified against the generic declared system. Connection-status and reachability management do not establish an explicit inactive-UE detach request, cause or acknowledgement through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Common Core Control Plane: https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

### Handover Execution

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-handover-execution`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal mobility/session provider to internal machine consumer; located mobility and interworking capabilities do not verify one declared handover-execution REST direction..
- Pinned offering: Aggregated service contract of the Mobility & Session Management sub-system of a Mobile Core Network (EPC/5GC): Execute handovers between network nodes.
- Protocol and contract: Nokia describes general mobility management. Ericsson describes IP-address retention and session anchoring during mobility between access technologies. ZTE describes session continuity at handover and 5GC-to-EPC interworking handover procedures. No common REST handover-execution contract is established. No common UE and session reference, source and target node identifiers, handover request, execution response, status model, REST resource or error contract is established.
- Boundary identity: Handover-related capability is corroborated, but continuity, anchoring and product interworking procedures do not verify one declared handover-execution boundary identity.
- Corroboration: Ericsson and ZTE provide partial product-specific mobility evidence; Nokia is capability-only. No exact common contract is established.
- Material gaps: Source and target node semantics, execution trigger, handover status, request and response schemas, REST operation and common errors remain unverified; MS-004 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-MS-004**: `capability_only`. Nokia describes 5G Core functions for managing mobility of people and devices, roaming and connectivity, and Cloud Packet Core AMF and SMF functions.
    - Limit: Named Nokia Cloud Packet Core and 5G Core portfolio evidence is qualified against the generic declared system. General mobility management does not establish an explicit handover-execution operation between network nodes or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Cloud Packet Core; Nokia 5G Core: https://www.nokia.com/asset/f/206491/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-MS-004**: `partial`. Ericsson describes IP-address retention during mobility between E-UTRAN and NG-RAN, uninterrupted service and PDU sessions anchored in SMF+PGW-C; Packet Core Controller provides mobility control functions.
    - Limit: Named Ericsson Packet Core Controller product and hybrid-core architecture article evidence is qualified against the generic declared system. Mobility anchoring and service continuity do not establish the declared handover-execution request, source and target node semantics or REST response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Packet Core Controller; Hybrid 5G Core network with legacy device support: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller; https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g

  - **ZTE / ZTE-MS-004**: `partial`. ZTE 5G Common Core manages session continuity at handover with SSC modes 1, 2 and 3, and describes 5GC-to-EPC interworking handover procedures and N26 transfer of mobility and session context.
    - Limit: Named ZTE 5G Common Core Control Plane product evidence is qualified against the generic declared system. Product handover and N26 interworking procedures do not establish the generic declared-system internal REST handover-execution contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Common Core Control Plane: https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

### Mobility Registration Update

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-mobility-registration-update`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal mobility provider to internal machine consumer; located registration and location-tracking capabilities do not verify one declared registration-area update REST direction..
- Pinned offering: Service contract of the Mobility & Session Management sub-system of a Mobile Core Network (EPC/5GC): Updates registration areas as devices move.
- Protocol and contract: Nokia describes AMF and general mobility management. Ericsson describes registration signaling and configuration updates through NAS plus general mobility control. ZTE explicitly maintains registration information and status, enforces mobility restrictions and tracks user location. No common registration-area update REST contract is established. No common UE identifier, old and new registration-area references, update request, registration-status response, REST resource or error contract is established.
- Boundary identity: Registration-related capability is corroborated most directly by ZTE, but location tracking and general mobility functions do not verify one declared registration-area update identity.
- Corroboration: ZTE provides partial product-specific registration evidence; Nokia and Ericsson are capability-only. No exact common contract is established.
- Material gaps: Registration-area semantics, mobility trigger, update request and status schemas, REST operation and common errors remain unverified; MS-001 is shared by three records.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-MS-001**: `capability_only`. Nokia Cloud Packet Core describes an AMF that terminates access-network interfaces, and the 5G Core portfolio describes mobility and roaming management.
    - Limit: Named Nokia Cloud Packet Core and 5G Core portfolio evidence is qualified against the generic declared system. General AMF and mobility functions do not establish explicit registration-area updates as devices move or a common REST update schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Cloud Packet Core; Nokia 5G Core: https://www.nokia.com/asset/f/206491/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-MS-001**: `capability_only`. Ericsson describes registration signaling and configuration updates between the device and AMF through NAS, and Packet Core Controller provides access and mobility control functions.
    - Limit: Named Ericsson Packet Core Controller product and hybrid-core architecture article evidence is qualified against the generic declared system. NAS registration signaling and general mobility control do not establish the declared registration-area update operation or internal-machine REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Packet Core Controller; Hybrid 5G Core network with legacy device support: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller; https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g

  - **ZTE / ZTE-MS-001**: `partial`. ZTE registration management controls and authorizes user access, maintains user registration information and registration status, enforces mobility restrictions and tracks user location.
    - Limit: Named ZTE 5G Common Core Control Plane product evidence is qualified against the generic declared system. Product registration-state and location tracking do not establish the generic declared-system registration-area update request and response schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Common Core Control Plane: https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

### Paging

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-paging`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal mobility provider to internal machine consumer; located reachability and adaptive-paging capabilities do not verify one declared idle-device paging REST direction..
- Pinned offering: Service contract of the Mobility & Session Management sub-system of a Mobile Core Network (EPC/5GC): Pages idle devices for incoming traffic.
- Protocol and contract: Nokia describes general AMF and mobility functions. Ericsson Packet Core Controller explicitly describes adaptive paging algorithms. ZTE describes UE connection-status and user-reachability management. No common idle-device paging REST contract is established. No common UE identifier, paging area, incoming-traffic reference, paging request, response or failure model, REST resource or error contract is established.
- Boundary identity: Paging-related capability is corroborated by Ericsson and ZTE, but product algorithms and reachability management do not verify one declared paging boundary identity.
- Corroboration: Ericsson and ZTE provide partial product-specific paging evidence; Nokia is capability-only. No exact common contract is established.
- Material gaps: Idle-device semantics, paging-area scope, incoming-traffic correlation, request and response schemas, REST operation and common errors remain unverified; MS-001 is shared by three records.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-MS-001**: `capability_only`. Nokia Cloud Packet Core describes AMF access-interface termination and the 5G Core portfolio describes mobility, roaming and network signaling.
    - Limit: Named Nokia Cloud Packet Core and 5G Core portfolio evidence is qualified against the generic declared system. General AMF, mobility and signaling functions do not establish an explicit idle-device paging operation or common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Cloud Packet Core; Nokia 5G Core: https://www.nokia.com/asset/f/206491/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-MS-001**: `partial`. Ericsson Packet Core Controller provides access and mobility control functions and explicitly includes adaptive paging algorithms and reduced signaling.
    - Limit: Named Ericsson Packet Core Controller product and hybrid-core architecture article evidence is qualified against the generic declared system. An adaptive paging algorithm does not establish the declared idle-device paging request, paging-area scope or common REST response contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Packet Core Controller; Hybrid 5G Core network with legacy device support: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller; https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g

  - **ZTE / ZTE-MS-001**: `partial`. ZTE connection management maintains N2 sessions and UE connection status and manages user reachability.
    - Limit: Named ZTE 5G Common Core Control Plane product evidence is qualified against the generic declared system. User-reachability and connection-status management do not establish the generic declared-system idle-device paging operation or common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Common Core Control Plane: https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

### Registration & Authentication

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-registration-authentication`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal mobility provider to internal machine consumer; located registration, authorization and identity capabilities do not verify one declared authentication-and-registration REST direction..
- Pinned offering: Aggregated service contract of the Mobility & Session Management sub-system of a Mobile Core Network (EPC/5GC): Authenticate and register user equipment on the network.
- Protocol and contract: Nokia describes service authorization, identity management and AMF access termination. Ericsson describes registration signaling through NAS and AMF access control. ZTE explicitly controls and authorizes user access and maintains registration information and status. No common REST authentication-and-registration contract is established. No common UE identity, credential or authentication-vector reference, registration request, authentication result, registration-status response, REST resource or error contract is established.
- Boundary identity: Registration and authorization capability is corroborated, but product NAS, access-control and identity functions do not verify one declared combined boundary identity.
- Corroboration: All three publishers provide partial product-specific registration or authorization evidence. No exact common contract is established.
- Material gaps: Authentication-vector semantics, credential handling, registration correlation, request and result schemas, REST operation and common errors remain unverified; MS-001 is shared by three records.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-MS-001**: `partial`. Nokia 5G Core describes authorizing service and identity management, while Cloud Packet Core describes an AMF that terminates interfaces from various access networks.
    - Limit: Named Nokia Cloud Packet Core and 5G Core portfolio evidence is qualified against the generic declared system. General service authorization, identity management and AMF access termination do not establish a combined authentication-and-registration REST operation or common result schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Cloud Packet Core; Nokia 5G Core: https://www.nokia.com/asset/f/206491/; https://www.nokia.com/core-networks/5g-core/

  - **Ericsson / ERI-MS-001**: `partial`. Ericsson describes all registration signaling between 5GC-capable devices and the AMF through NAS, and Packet Core Controller provides access control functions and implements the AMF.
    - Limit: Named Ericsson Packet Core Controller product and hybrid-core architecture article evidence is qualified against the generic declared system. Registration signaling and access control do not establish the declared authentication-vector exchange, combined registration result or internal-machine REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Packet Core Controller; Hybrid 5G Core network with legacy device support: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller; https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g

  - **ZTE / ZTE-MS-001**: `partial`. ZTE registration management controls and authorizes users to access the 5G network and maintains user registration information and registration status.
    - Limit: Named ZTE 5G Common Core Control Plane product evidence is qualified against the generic declared system. Product access authorization and registration-state management do not establish the generic declared-system authentication-and-registration REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Common Core Control Plane: https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://documentation.nokia.com/mag-c/25-3/books/cpf/fixed-wireless-access-sessions.html | truncated | The automated Nokia FWA session read was truncated and is not used for claim support. |
| https://www.nokia.com/asset/f/207513/ | truncated | The automated Nokia cloud-native packet-core read was truncated and is not used for claim support. |
| https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/migration-from-eps-to-5gs | truncated | The automated Ericsson migration article read was truncated and is not used for claim support. |
| https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/building-robust-critical-networks-with-the-5g-system | truncated | The automated Ericsson robustness article read was truncated and is not used for claim support. |

## Source appendix

- https://www.nokia.com/asset/f/206491/
- https://www.nokia.com/core-networks/5g-core/
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/packet-core/cloud-packet-core/packet-core-controller
- https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/hybrid-5g-core-networks-with-4g
- https://sdnfv.zte.com.cn/en/products/VNF/5G-core-network/5GC-control-plane

## Coverage and handoff

Coverage becomes 164 reviewed / 463 unreviewed / 492 vendor-source rows. T4 is 12/42 reviewed; mobile core is 12/25 and RAN is 0/17. Batch 25 should review the next six T4 records (mobility session management session establishment, policy control charging policy control, policy control policy decision delivery, policy control policy reporting, policy control qos policy enforcement, policy control sponsorship policy) after updated main and green CI are confirmed. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
