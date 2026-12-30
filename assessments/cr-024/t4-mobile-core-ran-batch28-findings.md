# CR-024 Tranche 4 batch 28 findings: radio bearer, scheduling and handover mobility boundaries

Review date: 2026-12-30. Scope: Mobile core and RAN Tranche 4 batch 28: radio bearer admission, radio resource scheduling, coverage kpi, handover execution, handover parameter optimization, mobility robustness.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 42 pinned T4 mobile core and RAN interfaces, 126 external-reference rows and 75 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 6 partial / 12 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- ERI-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness; ERI-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; HWR-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness; HWR-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; NOK-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; ZTE-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness. Shared identifiers require class-wide owner/maintainer remediation, not silent identifier rewriting.
- HWR/ERI/NOK-RR-002 four-record collision review completes with Radio Bearer Admission in this batch. HWR/ERI/ZTE-HM-001 three-record collision review completes across Coverage KPI, Handover Execution and Mobility Robustness. No identifier was silently rewritten.
- Ericsson supplies explicit product-specific coverage-KPI, handover-execution, handover-parameter and failure-type evidence. ZTE supplies explicit mobility-measurement and SON handover evidence. These do not establish common declared REST, file-transfer or event-stream contracts.
- No saved full first-party read establishes radio-bearer admission based on resource availability or the declared cross-user radio-resource scheduling REST boundary. All six rows for those two records remain capability-only.
- 3 unavailable, truncated, secondary or otherwise excluded reads do not support claim text. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Radio Bearer Admission

- Interface: `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-radio-bearer-admission`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located resource-management and automation capabilities do not verify one declared radio-bearer admission REST direction..
- Pinned offering: Aggregated service contract of the Cell & Radio Resource Management sub-system of a Radio Access Network (RAN): Admit radio bearers based on resource availability.
- Protocol and contract: Huawei describes commercial 5G-Advanced capabilities and network intelligence. Ericsson describes dynamic configuration and a Dynamic Resource Allocator that manages RAN resources. Nokia describes radio-resource management, AI-RAN spectrum utilization and ML-optimized mobility. None of the saved full reads establishes radio-bearer admission based on resource availability. No common REST contract is established. No common bearer, user, cell or slice identifiers, resource-availability input, admission request, decision response, REST resource, priority state or common error contract is established.
- Boundary identity: Adjacent radio-resource and automation capabilities do not verify the boundary identity of admitting radio bearers based on resource availability.
- Corroboration: All three publishers are capability-only for the declared radio-bearer admission boundary. No exact common contract is established.
- Material gaps: Bearer correlation, resource-availability semantics, admission decision schemas, priority and quota state, REST operations and common errors remain unverified. RR-002 is shared with Admission Control Policy, Carrier Aggregation and Cell Capacity Reporting; its four-record collision review completes in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-RR-002**: `capability_only`. Huawei describes commercial 5G-Advanced capabilities including RedCap, enhanced uplink, low latency and FDD/TDD carrier aggregation, alongside continued network intelligence.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General 5G-Advanced capabilities do not establish radio-bearer admission based on resource availability or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-RR-002**: `capability_only`. Ericsson Intelligent RAN Automation describes dynamic configuration and real-time adaptation, and lists a Dynamic Resource Allocator that efficiently manages RAN resources according to network demands.
    - Limit: Named Ericsson Intelligent RAN Automation material evidence is qualified against the generic declared system. Dynamic resource management does not explicitly establish radio-bearer admission decisions through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Intelligent RAN Automation: https://www.ericsson.com/en/ran/intelligent-ran-automation

  - **Nokia / NOK-RR-002**: `capability_only`. Nokia describes radio-resource management across sites, AI models running at radio timescales to improve spectrum utilization, and ML-optimized mobility including resource allocations in handovers.
    - Limit: Named Nokia RAN, AI-RAN and ML-optimized mobility material evidence is qualified against the generic declared system. General resource management and mobility optimization do not explicitly establish radio-bearer admission based on resource availability. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Radio access networks; Nokia AI-RAN; Nokia ML-optimized mobility: https://www.nokia.com/mobile-networks/; https://www.nokia.com/radio-access/ai-ran/; https://www.nokia.com/blog/aiml-enhanced-mobility-in-5g-advanced-paving-the-way-for-an-ai-native-6g/

### Radio Resource Scheduling

- Interface: `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-radio-resource-scheduling`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located resource-allocation and radio-timescale capabilities do not verify one declared cross-user scheduling REST direction..
- Pinned offering: Aggregated service contract of the Cell & Radio Resource Management sub-system of a Radio Access Network (RAN): Schedule radio resources across users.
- Protocol and contract: Huawei describes 5G-Advanced capacity and low-latency capabilities. Ericsson lists a Dynamic Resource Allocator for managing RAN resources according to demand. Nokia describes AI models at radio timescales and ML-optimized resource allocations in handovers. No common REST contract is established. No common cell, user, bearer, PRB or TTI identifiers, scheduling request, allocation decision, channel-quality report, REST resource, state model or common error contract is established.
- Boundary identity: Named resource-allocation capabilities support the general function but do not verify one generic declared cross-user scheduling boundary identity.
- Corroboration: All three publishers are capability-only for the declared cross-user scheduling boundary. No exact common contract is established.
- Material gaps: User and bearer correlation, PRB and TTI semantics, scheduling decisions, channel-quality reports, REST operations and common errors remain unverified. RR-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-RR-003**: `capability_only`. Huawei describes commercial 5G-Advanced capabilities including enhanced uplink, low latency and high capacity.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General capacity and latency capabilities do not establish scheduling radio resources across users through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-RR-003**: `capability_only`. Ericsson lists a Dynamic Resource Allocator that efficiently manages RAN resources and adapts them to network demands.
    - Limit: Named Ericsson Intelligent RAN Automation material evidence is qualified against the generic declared system. Named dynamic resource management does not explicitly establish per-user PRB or TTI scheduling decisions through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Intelligent RAN Automation: https://www.ericsson.com/en/ran/intelligent-ran-automation

  - **Nokia / NOK-RR-003**: `capability_only`. Nokia describes advanced AI models running in live networks at radio timescales to improve spectrum utilization, and gives optimizing resource allocations in handovers based on predicted serving beams as an ML mobility example.
    - Limit: Named Nokia RAN, AI-RAN and ML-optimized mobility material evidence is qualified against the generic declared system. Radio-timescale optimization and handover resource-allocation examples do not establish the declared common cross-user scheduling REST contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Radio access networks; Nokia AI-RAN; Nokia ML-optimized mobility: https://www.nokia.com/mobile-networks/; https://www.nokia.com/radio-access/ai-ran/; https://www.nokia.com/blog/aiml-enhanced-mobility-in-5g-advanced-paving-the-way-for-an-ai-native-6g/

### Coverage KPI

- Interface: `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-coverage-kpi`.
- Declared boundary: `event-stream` / `internal-analyst` / `streaming`; Internal RAN provider to internal analyst consumer; located coverage-KPI and measurement capabilities do not verify one declared mobility-KPI event-stream direction..
- Pinned offering: Service contract of the Handover & Mobility Optimization sub-system of a Radio Access Network (RAN): Reports mobility KPIs across the access network.
- Protocol and contract: Huawei describes network capacity and intelligence. Ericsson Frequency Layer Manager uses performance-management data, coverage balance and contiguity metrics, and an app coverage KPI. ZTE describes continuous MDT collection, UE trajectories and base-station collection of user measurement reports. No common event-stream contract is established. No common cell, UE or neighbor identifiers, mobility-KPI definitions, measurement values, event envelope, stream topic, publishing schema, retention rule or common error contract is established.
- Boundary identity: Ericsson and ZTE provide direct product-specific KPI or mobility-measurement evidence; Huawei provides adjacent network-capability evidence. None verifies the declared streaming boundary identity.
- Corroboration: Ericsson and ZTE are partial; Huawei is capability-only. No exact common contract is established.
- Material gaps: Mobility-KPI semantics, cell and UE correlation, event timing, stream schemas and delivery guarantees remain unverified. HM-001 is shared by Coverage KPI, Handover Execution and Mobility Robustness, all reviewed in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-HM-001**: `capability_only`. Huawei describes 5G-Advanced network capacity, efficiency and continued integration of 5G-A and AI for greater network intelligence.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General capacity and intelligence claims do not establish mobility-KPI reporting through the declared event stream. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-HM-001**: `partial`. Ericsson Frequency Layer Manager produces insights from performance-management and configuration data, including coverage balance and contiguity metrics, and uses the app coverage KPI to drive optimization decisions.
    - Limit: Named Ericsson Frequency Layer Manager rApp material evidence is qualified against the generic declared system. Product KPI insights do not establish the declared common mobility-KPI event envelope, metrics or streaming contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Frequency Layer Manager rApp demo: https://www.ericsson.com/en/blog/2022/10/how-csps-can-achieve-balance-in-ran-environments-a-demo

  - **ZTE / ZTE-HM-001**: `partial`. ZTE describes continuous MDT collection targeting the same UE across RRC states and multi-hop UE trajectories, and describes SON base stations performing handover by collecting user measurement reports and exchanging information with adjacent cells.
    - Limit: Named ZTE 5G-Advanced and LTE SON material evidence is qualified against the generic declared system. Product measurement and trajectory evidence does not establish the declared common mobility-KPI event-stream schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G-Advanced: Bridging to 6G; ZTE More Intelligent LTE Networks with SON: https://www.zte.com.cn/global/about/magazine/zte-technologies/2024/1-en/expert-view/1.html; https://www.zte.com.cn/global/about/magazine/zte-technologies/2011/4/en_541/244372.html

### Handover Execution

- Interface: `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-handover-execution`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located handover-execution capabilities do not verify one declared intra-frequency and inter-frequency REST direction..
- Pinned offering: Aggregated service contract of the Handover & Mobility Optimization sub-system of a Radio Access Network (RAN): Execute intra-frequency and inter-frequency handovers.
- Protocol and contract: Huawei describes general 5G-Advanced capabilities. Ericsson describes LTM cell-switch execution and conditional handover applying a stored command when its condition is fulfilled. ZTE describes SON base stations performing handover using user measurement reports and adjacent-cell information. No common REST contract is established. No common source and target cell identifiers, frequency relation, handover request, execution response, REST resource, state model or common error contract is established.
- Boundary identity: Ericsson and ZTE provide direct product-specific handover-execution evidence; Huawei provides adjacent capability evidence. None verifies one generic declared REST boundary identity.
- Corroboration: Ericsson and ZTE are partial; Huawei is capability-only. No exact common contract is established.
- Material gaps: Intra-frequency and inter-frequency correlation, execution requests and responses, state semantics, REST operations and common errors remain unverified. HM-001 collision review completes across the three records reviewed in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-HM-001**: `capability_only`. Huawei describes commercial 5G-Advanced capabilities including RedCap, enhanced uplink, low latency and FDD/TDD carrier aggregation.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General 5G-Advanced capabilities do not explicitly establish intra-frequency and inter-frequency handover execution through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-HM-001**: `partial`. Ericsson describes the LTM execution phase performing the actual handover from source to target cell through an LTM cell-switch command, and conditional handover applying a previously stored handover command when its condition is fulfilled.
    - Limit: Named Ericsson L1/L2 Triggered Mobility and conditional handover material evidence is qualified against the generic declared system. Product and standards-feature handover mechanics do not establish the generic declared-system REST execution contract or both declared frequency relations. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson L1/L2 Triggered Mobility; Ericsson conditional handover material: https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/reducing-handover-interruption-l1l2-triggered-mobility; https://www.ericsson.com/en/blog/2020/5/the-key-to-mobility-robustness-5g-networks

  - **ZTE / ZTE-HM-001**: `partial`. ZTE describes SON base stations automatically making decisions, changing cell topology and wireless configuration, and performing handover by collecting user measurement reports and exchanging information with adjacent cells.
    - Limit: Named ZTE LTE SON material evidence is qualified against the generic declared system. LTE SON handover evidence does not establish the declared common REST execution operations or both declared frequency relations. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE More Intelligent LTE Networks with SON: https://www.zte.com.cn/global/about/magazine/zte-technologies/2011/4/en_541/244372.html

### Handover Parameter Optimization

- Interface: `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-handover-parameter-optimization`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal RAN provider to internal analyst consumer; located handover-optimization capabilities do not verify one declared statistics file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Handover & Mobility Optimization sub-system of a Radio Access Network (RAN): Optimize handover parameters from statistics.
- Protocol and contract: Huawei describes general network intelligence. Ericsson Auptim MRO continuously manages handover control parameters and optimizes offsets at each cell-pair boundary. ZTE describes automatic wireless-configuration decisions using measurement reports. No common file-transfer batch contract is established. No common cell-pair identifiers, statistics files, handover-parameter schema, optimization request, result response, batch manifest, transfer protocol, scheduling rule or common error contract is established.
- Boundary identity: Ericsson provides direct product-specific handover-parameter optimization evidence; Huawei and ZTE provide adjacent automation capability. None verifies the declared file-transfer batch identity.
- Corroboration: Ericsson is partial; Huawei and ZTE are capability-only. No exact common contract is established.
- Material gaps: Statistics semantics, cell-pair correlation, parameter schemas, batch manifests, file-delivery guarantees and common errors remain unverified. HM-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-HM-003**: `capability_only`. Huawei describes continued integration of 5G-A and AI to build wireless networks with greater intelligence.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General network intelligence does not establish handover-parameter optimization from statistics through the declared file-transfer batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-HM-003**: `partial`. Ericsson Auptim MRO continuously and automatically manages handover control parameters, reduces handover failures by optimizing handover offsets at each cell-pair boundary, and supports intra- and inter-frequency handover optimization.
    - Limit: Named Ericsson AirHop Auptim Mobility Robustness Optimization rApp material evidence is qualified against the generic declared system. Continuous product optimization does not establish the declared statistics file-transfer batch interface, manifest or delivery contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: AirHop Auptim Mobility Robustness Optimization rApp: https://www.ericsson.com/en/portfolio/cross-portfolio/rapp-directory/a-z-directory/airhop-auptim-mobility-robustness-optimization-rapp

  - **ZTE / ZTE-HM-003**: `capability_only`. ZTE describes SON base stations automatically making decisions and changing wireless configuration by collecting user measurement reports and exchanging information with adjacent cells.
    - Limit: Named ZTE LTE SON material evidence is qualified against the generic declared system. General automatic configuration from measurements does not explicitly establish handover-parameter optimization from statistics through the declared file-transfer batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE More Intelligent LTE Networks with SON: https://www.zte.com.cn/global/about/magazine/zte-technologies/2011/4/en_541/244372.html

### Mobility Robustness

- Interface: `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-mobility-robustness`.
- Declared boundary: `event-stream` / `internal-analyst` / `streaming`; Internal RAN provider to internal analyst consumer; located handover-failure capabilities do not verify one declared too-early and too-late failure event-stream direction..
- Pinned offering: Service contract of the Handover & Mobility Optimization sub-system of a Radio Access Network (RAN): Detects too-early and too-late handover failures.
- Protocol and contract: Huawei describes general 5G-Advanced capabilities. Ericsson Auptim MRO balances handover parameters across TooEarly, TooLate, PingPong and WrongCell failure types. ZTE describes AI/ML mobility optimization and SON mobility-robustness scenarios. No common event-stream contract is established. No common cell-pair and handover identifiers, failure-type classification, detection timestamp, event envelope, stream topic, publishing schema, retention rule or common error contract is established.
- Boundary identity: Ericsson provides direct product-specific handover-failure-type evidence; Huawei and ZTE provide adjacent mobility capability. None verifies the declared streaming boundary identity.
- Corroboration: Ericsson is partial; Huawei and ZTE are capability-only. No exact common contract is established.
- Material gaps: Too-early and too-late detection semantics, event correlation, timestamps, stream schemas and delivery guarantees remain unverified. HM-001 collision review completes across the three records reviewed in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-HM-001**: `capability_only`. Huawei describes commercial 5G-Advanced capabilities and continued network intelligence.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. General 5G-Advanced and intelligence claims do not establish detection of too-early and too-late handover failures through the declared event stream. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-HM-001**: `partial`. Ericsson Auptim MRO automatically balances handover parameters across TooEarly, TooLate, PingPong and WrongCell failure types and reduces handover failures by optimizing offsets at each cell-pair boundary.
    - Limit: Named Ericsson AirHop Auptim Mobility Robustness Optimization rApp material evidence is qualified against the generic declared system. Product failure-type handling does not establish the declared common detection-event envelope or streaming contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: AirHop Auptim Mobility Robustness Optimization rApp: https://www.ericsson.com/en/portfolio/cross-portfolio/rapp-directory/a-z-directory/airhop-auptim-mobility-robustness-optimization-rapp

  - **ZTE / ZTE-HM-001**: `capability_only`. ZTE describes AI/ML use cases for NG-RAN mobility, mobility optimization for NR-DC, and SON scenarios for optimizing mobile robustness, coverage and capacity.
    - Limit: Named ZTE 5G-Advanced and LTE SON material evidence is qualified against the generic declared system. Standards-study and general SON mobility-robustness material does not explicitly establish too-early and too-late failure detection events through the declared stream. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G-Advanced: Bridging to 6G; ZTE More Intelligent LTE Networks with SON: https://www.zte.com.cn/global/about/magazine/zte-technologies/2024/1-en/expert-view/1.html; https://www.zte.com.cn/global/about/magazine/zte-technologies/2011/4/en_541/244372.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.nokia.com/asset/f/212564/ | truncated | The saved read contains a truncation marker. It is excluded from claim support and no capability absence is inferred. |
| https://www.nokia.com/bell-labs/publications-and-media/publications/on-the-basics-of-conditional-handover-for-5g-mobility/ | unavailable_or_unusable | The saved read returned only generic navigation without the article body. It is unusable for claim support and no capability absence is inferred. |
| https://www.nokia.com/ai-and-analytics/energy-efficiency/ | unavailable_or_unusable | The saved retrieval attempt failed with 404 Not Found. The read is not used for any claim and no capability absence is inferred. |

## Source appendix

- https://www.huawei.com/en/news/2026/9/leader-5g-ran
- https://www.ericsson.com/en/ran/intelligent-ran-automation
- https://www.nokia.com/mobile-networks/
- https://www.nokia.com/radio-access/ai-ran/
- https://www.nokia.com/blog/aiml-enhanced-mobility-in-5g-advanced-paving-the-way-for-an-ai-native-6g/
- https://www.ericsson.com/en/blog/2022/10/how-csps-can-achieve-balance-in-ran-environments-a-demo
- https://www.zte.com.cn/global/about/magazine/zte-technologies/2024/1-en/expert-view/1.html
- https://www.zte.com.cn/global/about/magazine/zte-technologies/2011/4/en_541/244372.html
- https://www.ericsson.com/en/reports-and-papers/ericsson-technology-review/articles/reducing-handover-interruption-l1l2-triggered-mobility
- https://www.ericsson.com/en/blog/2020/5/the-key-to-mobility-robustness-5g-networks
- https://www.ericsson.com/en/portfolio/cross-portfolio/rapp-directory/a-z-directory/airhop-auptim-mobility-robustness-optimization-rapp

## Coverage and handoff

Coverage becomes 188 reviewed / 439 unreviewed / 564 vendor-source rows. T4 is 36/42 reviewed; mobile core is 25/25 and RAN is 11/17. Batch 29 should review the next six T4 records (handover mobility optimization neighbor relation, self organizing network anomaly detection, self organizing network cell self configuration, self organizing network coverage capacity optimization, self organizing network energy saving, self organizing network interference mitigation) after updated main and green CI are confirmed. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
