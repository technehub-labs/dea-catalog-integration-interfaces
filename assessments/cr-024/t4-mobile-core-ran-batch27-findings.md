# CR-024 Tranche 4 batch 27 findings: subscription change and RAN resource-management boundaries

Review date: 2026-12-30. Scope: Mobile core and RAN Tranche 4 batch 27: subscription change, admission control policy, carrier aggregation, cell capacity reporting, cell configuration, load balancing.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 42 pinned T4 mobile core and RAN interfaces, 126 external-reference rows and 75 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 10 partial / 8 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- ERI-RR-002 across Admission Control Policy, Carrier Aggregation, Cell Capacity Reporting, cell radio resource management radio bearer admission; HWR-RR-002 across Admission Control Policy, Carrier Aggregation, Cell Capacity Reporting, cell radio resource management radio bearer admission; NOK-RR-002 across Admission Control Policy, Carrier Aggregation, Cell Capacity Reporting, cell radio resource management radio bearer admission. Shared identifiers require class-wide owner/maintainer remediation, not silent identifier rewriting.
- HWR/ERI/NOK-RR-002 collision review remains open across four records because Radio Bearer Admission is deferred to batch 28. No identifier was silently rewritten.
- Ericsson Frequency Layer Manager supplies explicit product-specific cell capacity and cross-cell load-balancing evidence. Nokia carrier-aggregation material supplies explicit carrier-level load-balancing evidence. These do not establish common declared REST or event-stream contracts.
- No saved full first-party read establishes per-slice admission-control policy enforcement. General radio-resource, automation and 5G-Advanced capabilities remain capability-only for that record.
- 8 unavailable, truncated, secondary or otherwise excluded reads do not support claim text. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Subscription Change

- Interface: `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-subscription-change`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal subscriber-data provider to internal machine consumer; located provisioning and subscription-management capabilities do not verify one declared subscription-change and service-entitlement REST direction..
- Pinned offering: Aggregated service contract of the Subscriber Data Management sub-system of a Mobile Core Network (EPC/5GC): Manage subscription changes and service entitlements.
- Protocol and contract: Nokia describes unified real-time provisioning and migration of existing subscribers to 5G through new credentials and updated authentication mechanisms. Ericsson describes subscription management, subscriber provisioning, validated synchronization and update notifications. Huawei describes centralized multi-generation subscriber data and unified service provisioning. No common REST contract is established. No common subscriber and subscription identifiers, entitlement reference, change request, effective-state response, REST resource, state model or error contract is established.
- Boundary identity: Nokia and Ericsson provide direct product-specific subscription-change evidence; Huawei provides adjacent unified-provisioning capability. None verifies the complete declared service-entitlement boundary identity.
- Corroboration: Nokia and Ericsson are partial; Huawei is capability-only. No exact common contract is established.
- Material gaps: Entitlement semantics, subscription-change correlation, effective dating, request and response schemas, REST operations and common errors remain unverified. SD-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Nokia / NKC-SD-003**: `partial`. Nokia SDM provides unified real-time data provisioning through a single interface and describes migrating existing 2G/3G/4G subscribers to 5G by provisioning 5G credentials and updating authentication mechanisms.
    - Limit: Named Nokia Subscriber Data Management material evidence is qualified against the generic declared system. Product provisioning and migration evidence does not establish the declared common REST subscription-change and service-entitlement operations. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Subscriber Data Management: https://www.nokia.com/core-networks/subscriber-data-management/

  - **Ericsson / ERI-SD-003**: `partial`. Ericsson Cloud UDM & Activation provides subscription management and subscriber provisioning; CUDB validates and synchronizes provisioned data through a common interface and notifies application front ends about data updates.
    - Limit: Named Ericsson Cloud UDM & Activation and Centralized User Database products evidence is qualified against the generic declared system. Product subscription management, synchronization and notifications do not establish the generic declared-system REST change and entitlement contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Cloud UDM & Activation; Centralized User Database: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation; https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database

  - **Huawei / HWE-SD-003**: `capability_only`. Huawei SDM centrally manages multi-generation subscriber data and supports unified service provisioning.
    - Limit: Named Huawei SDM solution evidence is qualified against the generic declared system. Unified data and service provisioning do not explicitly establish subscription-change or service-entitlement operations through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei SDM Solution: https://carrier.huawei.com/en/products/core-network/sdm

### Admission Control Policy

- Interface: `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-admission-control-policy`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located radio-resource and automation capabilities do not verify one declared per-slice admission-control REST direction..
- Pinned offering: Service contract of the Cell & Radio Resource Management sub-system of a Radio Access Network (RAN): Enforces admission control policies per slice.
- Protocol and contract: Huawei describes commercial 5G-Advanced capabilities and network intelligence. Ericsson describes dynamic configuration, real-time adaptation and RAN optimization. Nokia describes radio-resource management across sites and a programmable AI-RAN with open interfaces and APIs. None of the saved full reads establishes per-slice admission control. No common slice and cell identifiers, admission policy, request and decision schema, priority or quota state, REST resource or common error contract is established.
- Boundary identity: Adjacent radio-resource and automation capabilities do not verify the boundary identity of enforcing admission control policies per slice.
- Corroboration: All three publishers are capability-only for the declared per-slice admission boundary. No exact common contract is established.
- Material gaps: Slice correlation, admission policy semantics, decision and priority schemas, REST operations and common errors remain unverified. RR-002 is shared with Carrier Aggregation, Cell Capacity Reporting and Radio Bearer Admission; its four-record collision review remains open for batch 28.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-RR-002**: `capability_only`. Huawei describes commercial 5G-Advanced capabilities including RedCap, enhanced uplink, low latency and FDD/TDD carrier aggregation, alongside continued network intelligence.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General 5G-Advanced capabilities do not establish per-slice admission-control policy enforcement or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-RR-002**: `capability_only`. Ericsson Intelligent RAN Automation describes dynamic configuration, real-time adaptation and algorithms that adjust network parameters for throughput across traffic conditions.
    - Limit: Named Ericsson Intelligent RAN Automation material evidence is qualified against the generic declared system. Dynamic configuration and optimization do not explicitly establish per-slice admission-control decisions through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Intelligent RAN Automation: https://www.ericsson.com/en/ran/intelligent-ran-automation

  - **Nokia / NOK-RR-002**: `capability_only`. Nokia describes RAN management of radio resources across sites and an AI-RAN platform with open interfaces and APIs.
    - Limit: Named Nokia RAN and AI-RAN material evidence is qualified against the generic declared system. General radio-resource management and programmable interfaces do not explicitly establish per-slice admission-control policy enforcement. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Radio access networks; Nokia AI-RAN: https://www.nokia.com/mobile-networks/; https://www.nokia.com/radio-access/ai-ran/

### Carrier Aggregation

- Interface: `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-carrier-aggregation`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located carrier-aggregation capabilities support the function but do not verify one declared REST direction..
- Pinned offering: Service contract of the Cell & Radio Resource Management sub-system of a Radio Access Network (RAN): Combines carriers for higher user throughput.
- Protocol and contract: Huawei documents a MetaAAU deployment for 5G carrier-aggregation coverage extension and commercial FDD/TDD carrier aggregation. Ericsson describes inter-band NR carrier aggregation for capacity and user throughput. Nokia describes AirScale carrier-aggregation software combining low and mid-band carriers for Multi-Gigabit rates. No common REST contract is established. No common cell and component-carrier identifiers, aggregation request, band-combination response, activation state, REST resource or common error contract is established.
- Boundary identity: All three publishers provide direct product-specific carrier-aggregation evidence, but customer cases and product features do not verify one generic declared REST boundary identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Carrier correlation, supported band-combination semantics, activation and deactivation schemas, REST operations and common errors remain unverified; RR-002 collision review remains open for batch 28.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-RR-002**: `partial`. Huawei documents deployment of MetaAAU for 5G carrier-aggregation coverage extension, an additional 5G carrier for capacity and speed, and continued commercial deployment of FDD/TDD carrier aggregation.
    - Limit: Named Huawei MetaAAU and 5G RAN customer and portfolio material evidence is qualified against the generic declared system. Customer-deployment and portfolio evidence does not establish the generic declared-system REST carrier-aggregation contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei MetaAAU carrier-aggregation deployment; Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2022/9/metaaau-thirdgeneration5gran-5g-2022; https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-RR-002**: `partial`. Ericsson describes inter-band NR carrier aggregation that increases network capacity and user throughput, with Advanced RAN Coordination supporting deployment flexibility.
    - Limit: Named Ericsson 5G Carrier Aggregation material evidence is qualified against the generic declared system. Product carrier-aggregation evidence does not establish the declared common REST aggregation request, response or state contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson 5G carrier aggregation: https://www.ericsson.com/en/ran/carrier-aggregation

  - **Nokia / NOK-RR-002**: `partial`. Nokia AirScale Carrier Aggregation software aggregates low-band and mid-band carriers for Multi-Gigabit user data rates and describes real-time load balancing across aggregated 5G carriers.
    - Limit: Named Nokia AirScale RAN and Carrier Aggregation software material evidence is qualified against the generic declared system. Product software and carrier-level evidence do not establish the generic declared-system REST aggregation contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5G Carrier Aggregation: https://www.nokia.com/mobile-networks/ran/carrier-aggregation/

### Cell Capacity Reporting

- Interface: `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-cell-capacity-reporting`.
- Declared boundary: `event-stream` / `internal-analyst` / `streaming`; Internal RAN provider to internal machine consumer; located capacity and performance-insight capabilities do not verify one declared cell-utilization and headroom event stream..
- Pinned offering: Service contract of the Cell & Radio Resource Management sub-system of a Radio Access Network (RAN): Reports cell utilization and capacity headroom.
- Protocol and contract: Huawei describes BBU capacity and interface capacity. Ericsson Frequency Layer Manager uses call-trace, performance-management and configuration data and quantifies opportunities to move users from congested cells to cells with spare capacity. Nokia describes open APIs and capacity headroom from higher spectral efficiency. No common event-stream contract is established. No common cell identifier, utilization metric, capacity-headroom value, event envelope, stream topic, publishing schema, retention rule or common error contract is established.
- Boundary identity: Ericsson provides direct product-specific capacity-insight evidence; Huawei and Nokia provide adjacent capacity capability. None verifies the declared streaming boundary identity.
- Corroboration: Ericsson is partial; Huawei and Nokia are capability-only. No exact common contract is established.
- Material gaps: Utilization and headroom semantics, cell correlation, event timing, stream schemas and delivery guarantees remain unverified; RR-002 collision review remains open for batch 28.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-RR-002**: `capability_only`. Huawei describes its BBU portfolio in terms of capacity, product diversity, layers and interface capacity.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. Portfolio capacity claims do not establish cell-utilization and capacity-headroom reporting through the declared event stream. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-RR-002**: `partial`. Ericsson Frequency Layer Manager produces insights from call-trace, performance-management and configuration data and quantifies how many users could move from a congested cell to another cell with spare capacity.
    - Limit: Named Ericsson Frequency Layer Manager rApp material evidence is qualified against the generic declared system. Product performance insights do not establish the declared common event envelope, utilization metrics or streaming contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Frequency Layer Manager rApp demo: https://www.ericsson.com/en/blog/2022/10/how-csps-can-achieve-balance-in-ran-environments-a-demo

  - **Nokia / NOK-RR-002**: `capability_only`. Nokia AI-RAN describes open interfaces and APIs and says higher spectral efficiency creates capacity headroom for AI-driven demand.
    - Limit: Named Nokia RAN and AI-RAN material evidence is qualified against the generic declared system. Open APIs and spectral-efficiency headroom do not establish cell-utilization reporting or the declared event-stream schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Radio access networks; Nokia AI-RAN: https://www.nokia.com/mobile-networks/; https://www.nokia.com/radio-access/ai-ran/

### Cell Configuration

- Interface: `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-cell-configuration`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located activation and automated-configuration capabilities do not verify one declared cell and radio-carrier REST direction..
- Pinned offering: Aggregated service contract of the Cell & Radio Resource Management sub-system of a Radio Access Network (RAN): Configure cells and radio carriers.
- Protocol and contract: Huawei describes MetaAAU wideband and multi-band configurations. Ericsson Automated Carrier Aggregation configures cell relations and frequency bands automatically. Nokia describes baseband carrier-aggregation software that is easy to activate and quarterly updates to supported band combinations. No common REST contract is established. No common cell and carrier identifiers, configuration request, validated-state response, REST resource, version model or common error contract is established.
- Boundary identity: Ericsson and Nokia provide direct product-specific configuration or activation evidence; Huawei provides adjacent product-configuration capability. None verifies one generic declared REST boundary identity.
- Corroboration: Ericsson and Nokia are partial; Huawei is capability-only. No exact common contract is established.
- Material gaps: Cell and carrier correlation, configuration payloads, validation, rollback, version semantics, REST operations and common errors remain unverified. RR-001 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-RR-001**: `capability_only`. Huawei describes full-scenario MetaAAU support for wideband and multi-band configurations.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. Product hardware configurations do not establish dynamic cell and radio-carrier configuration through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-RR-001**: `partial`. Ericsson Automated Carrier Aggregation automatically configures cell relations for low/mid-band carrier aggregation and automatically configures the best frequency bands.
    - Limit: Named Ericsson Carrier Aggregation and RAN Compute material evidence is qualified against the generic declared system. Product automation does not establish the generic declared-system REST cell and carrier configuration contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson 5G carrier aggregation; Ericsson RAN Compute announcement: https://www.ericsson.com/en/ran/carrier-aggregation; https://www.ericsson.com/en/press-releases/2023/11/next-generation-ericsson-ran-compute-breaks-ground-in-network-processing-power

  - **Nokia / NOK-RR-001**: `partial`. Nokia describes 5G Carrier Aggregation as software running on the baseband unit that is easy to activate, with supported band combinations following quarterly 3GPP specification updates.
    - Limit: Named Nokia AirScale RAN and Carrier Aggregation software material evidence is qualified against the generic declared system. Product activation and band-combination support do not establish the declared common REST cell-configuration operations. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5G Carrier Aggregation: https://www.nokia.com/mobile-networks/ran/carrier-aggregation/

### Load Balancing

- Interface: `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-load-balancing`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located carrier- or cell-load balancing capabilities do not verify one declared cross-cell REST direction..
- Pinned offering: Aggregated service contract of the Cell & Radio Resource Management sub-system of a Radio Access Network (RAN): Balance load across cells.
- Protocol and contract: Huawei describes CloudAIR and SuperBAND coordination between 4G and 5G. Ericsson Frequency Layer Manager applies tuned load-balancing profiles and closed-loop redistribution between frequency layers or cells. Nokia describes real-time load balancing across aggregated 5G carriers. No common REST contract is established. No common source and target cell identifiers, load metric, balancing request, decision response, REST resource, state model or common error contract is established.
- Boundary identity: Ericsson provides direct cross-cell product evidence and Nokia provides direct carrier-level evidence; Huawei provides adjacent coordination capability. None verifies one generic declared REST boundary identity.
- Corroboration: Ericsson and Nokia are partial; Huawei is capability-only. No exact common contract is established.
- Material gaps: Cross-cell correlation, load metrics, decision schemas, hysteresis, REST operations and common errors remain unverified. RR-004 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-RR-004**: `capability_only`. Huawei describes CloudAIR and SuperBAND solutions that enable efficient coordination between 4G and 5G networks.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General inter-generation coordination does not explicitly establish load balancing across cells through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2022/1/2021h2-globaldata-leader-5g-ran

  - **Ericsson / ERI-RR-004**: `partial`. Ericsson Frequency Layer Manager applies individually tuned load-balancing profiles using load-based distribution at release and uses closed-loop automation to redistribute users between frequency layers or cells.
    - Limit: Named Ericsson Frequency Layer Manager rApp material evidence is qualified against the generic declared system. Product load-balancing mechanics do not establish the generic declared-system REST cross-cell request, decision or state contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Frequency Layer Manager rApp demo: https://www.ericsson.com/en/blog/2022/10/how-csps-can-achieve-balance-in-ran-environments-a-demo

  - **Nokia / NOK-RR-004**: `partial`. Nokia describes real-time load balancing across aggregated 5G carriers to unleash unused frequency resources and increase capacity with fewer cells.
    - Limit: Named Nokia AirScale RAN and Carrier Aggregation software material evidence is qualified against the generic declared system. Carrier-level load balancing does not establish the declared cross-cell REST operation or common schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5G Carrier Aggregation: https://www.nokia.com/mobile-networks/ran/carrier-aggregation/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/enhancing-ran-performance-with-ai | truncated | The saved read contains a truncation or no-readable-content marker. It is excluded from claim support and no capability absence is inferred. |
| https://carrier.huawei.com/en/products/wireless-network/singleran | unavailable_or_unusable | The saved retrieval attempt failed or returned 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://carrier.huawei.com/en/products/wireless-network-v3/Wireless-Network-Common | unavailable_or_unusable | The saved retrieval attempt failed or returned 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://carrier.huawei.com/en/products/wireless-network-v3/SingleOSS/M2000-GUL | unavailable_or_unusable | The saved retrieval attempt failed or returned 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://carrier.huawei.com/en/solutions/all-cloud-network-towards-5g/cloudran | unavailable_or_unusable | The saved retrieval attempt failed or returned 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://carrier.huawei.com/en/products/wireless-network-v3/Wireless-Network-Common/SingleRAN-MBTS | unavailable_or_unusable | The saved retrieval attempt failed or returned 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://www.ericsson.com/en/reports-and-papers/further-insights/high-load-handling-during-emergency-situations-in-large-scale-events | truncated | The saved read contains a truncation or no-readable-content marker. It is excluded from claim support and no capability absence is inferred. |
| https://www.nokia.com/mobile-networks/ran/macro/ | unavailable_or_unusable | The saved retrieval attempt failed or returned 404 Not Found. The read is not used for any claim and no capability absence is inferred. |

## Source appendix

- https://www.nokia.com/core-networks/subscriber-data-management/
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/centralized-user-database
- https://carrier.huawei.com/en/products/core-network/sdm
- https://www.huawei.com/en/news/2026/9/leader-5g-ran
- https://www.ericsson.com/en/ran/intelligent-ran-automation
- https://www.nokia.com/mobile-networks/
- https://www.nokia.com/radio-access/ai-ran/
- https://www.huawei.com/en/news/2022/9/metaaau-thirdgeneration5gran-5g-2022
- https://www.ericsson.com/en/ran/carrier-aggregation
- https://www.nokia.com/mobile-networks/ran/carrier-aggregation/
- https://www.ericsson.com/en/blog/2022/10/how-csps-can-achieve-balance-in-ran-environments-a-demo
- https://www.ericsson.com/en/press-releases/2023/11/next-generation-ericsson-ran-compute-breaks-ground-in-network-processing-power
- https://www.huawei.com/en/news/2022/1/2021h2-globaldata-leader-5g-ran

## Coverage and handoff

Coverage becomes 182 reviewed / 445 unreviewed / 546 vendor-source rows. T4 is 30/42 reviewed; mobile core is 25/25 and RAN is 5/17. Batch 28 should review the next six T4 records (cell radio resource management radio bearer admission, cell radio resource management radio resource scheduling, handover mobility optimization coverage kpi, handover mobility optimization handover execution, handover mobility optimization handover parameter optimization, handover mobility optimization mobility robustness) after updated main and green CI are confirmed. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
