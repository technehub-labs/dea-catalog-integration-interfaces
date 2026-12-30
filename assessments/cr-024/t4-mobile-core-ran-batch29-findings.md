# CR-024 Tranche 4 batch 29 findings: neighbor relation and self-organizing network boundaries

Review date: 2026-12-30. Scope: Mobile core and RAN Tranche 4 batch 29: neighbor relation, anomaly detection, cell self-configuration, coverage & capacity optimization, energy saving, interference mitigation.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 42 pinned T4 mobile core and RAN interfaces, 126 external-reference rows and 75 unique identifiers. The batch contains 18 vendor rows but 12 unique declared identifiers. Ratings are 13 partial / 5 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- ERI-SO-003 across Anomaly Detection, Energy Saving, Interference Mitigation; HWR-SO-003 across Anomaly Detection, Energy Saving, Interference Mitigation; NOK-SO-003 across Anomaly Detection, Energy Saving, Interference Mitigation. Shared identifiers require class-wide owner/maintainer remediation, not silent identifier rewriting.
- HWR/ERI/NOK-SO-003 three-record collision review completes across Anomaly Detection, Energy Saving and Interference Mitigation. HM-002, SO-001 and SO-002 are unique to their intended records. No identifier was silently rewritten.
- Ericsson CNR supplies explicit neighbor-relation and cell-deployment automation evidence. The dated joint TELUS and Huawei SON white paper supplies explicit ANR, PnP and CCO conceptual evidence, while ZTE supplies explicit neighbor-cell self-configuration evidence. These do not establish common declared REST or file-transfer contracts.
- Huawei anomaly-detection material addresses cloud core O&M and remains capability-only for the declared RAN SON boundary. All three publishers remain capability-only for automatic interference detection and mitigation. Older, joint, product, services and customer-case evidence is not current-release or cross-vendor proof.
- 7 unavailable, truncated, secondary or otherwise excluded reads do not support claim text. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Neighbor Relation

- Interface: `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-neighbor-relation`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located neighbor-relation automation does not verify one declared neighbor-list maintenance REST direction..
- Pinned offering: Aggregated service contract of the Handover & Mobility Optimization sub-system of a Radio Access Network (RAN): Maintain neighbor relation lists.
- Protocol and contract: Huawei describes ANR eliminating manual list generation in a dated joint SON white paper. Ericsson 5G CNR automatically creates neighbor-relation objects and configures neighbor information. ZTE SON self-configures neighbor cells from a planning table and self-optimizes configuration errors. No common REST contract is established. No common source and target cell identifiers, neighbor-list entries, relation request, validated-state response, REST resource, version model or common error contract is established.
- Boundary identity: All three publishers provide direct neighbor-relation evidence, but dated joint, product and legacy SON material does not verify one generic declared REST boundary identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Neighbor-list semantics, cell correlation, relation versions, validation, REST operations and common errors remain unverified. HM-002 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-HM-002**: `partial`. The TELUS and Huawei Next Generation SON white paper says ANR has been deployed by operators and demonstrates its usefulness by eliminating the need for manual list generation.
    - Limit: Dated joint TELUS and Huawei Next Generation SON white paper evidence is qualified against the generic declared system. Dated joint ANR evidence does not establish current Huawei product behavior or the generic declared-system REST neighbor-list contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: TELUS and Huawei Next Generation SON for 5G: https://www-file.huawei.com/admin/asset/v1/pro/view/905fcc5eda0f4c019f41e31d6386e243.pdf

  - **Ericsson / ERI-HM-002**: `partial`. Ericsson 5G Centralized Neighbor Relations automatically creates the necessary objects for neighbor relations, configures neighbor information on the gNodeB and reduces the need for manual configuration of neighbor lists.
    - Limit: Named Ericsson 5G Centralized Neighbor Relations rApp and EIAP material evidence is qualified against the generic declared system. Product-specific CNR automation does not establish the generic declared-system REST neighbor-list maintenance contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Solving operational issues with 5G CNR: https://www.ericsson.com/en/blog/2022/11/solving-operational-issues-with-5g-cnr

  - **ZTE / ZTE-HM-002**: `partial`. ZTE SON self-configures neighbor cells according to an imported neighbor-cell planning table, self-optimizes neighbor-cell configuration errors, and detects and reallocates PCI conflicts and confusions.
    - Limit: Named ZTE 5G SON material evidence is qualified against the generic declared system. Named ZTE SON evidence does not establish the generic declared-system REST neighbor-list maintenance operations or schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: ZTE 5G Toolkit: SON self-configuration and self-optimization: https://www.zte.com.cn/global/about/magazine/zte-technologies/2020/5-en/special-topic/7.html

### Anomaly Detection

- Interface: `dea:integration-interface-radio-access-network-ran-self-organizing-network-anomaly-detection`.
- Declared boundary: `event-stream` / `internal-analyst` / `streaming`; Internal RAN provider to internal analyst consumer; located anomaly-detection capabilities do not verify one declared learned-baseline RAN event-stream direction..
- Pinned offering: Service contract of the Self-Organizing Network sub-system of a Radio Access Network (RAN): Detects network anomalies against learned baselines.
- Protocol and contract: Huawei describes historical-data models and real-time KPI anomaly detection in cloud core O&M. Ericsson describes a Cell Anomaly Detector and autonomous agents that identify anomalies and causes. Nokia describes AI/ML algorithms trained to detect anomalies from granular network data. No common event-stream contract is established. No common network-element and cell identifiers, baseline version, anomaly score, detection timestamp, event envelope, stream topic, publishing schema, retention rule or common error contract is established.
- Boundary identity: Ericsson and Nokia provide direct network anomaly-detection evidence; Huawei provides adjacent cloud-core O&M evidence. None verifies the declared RAN streaming boundary identity.
- Corroboration: Ericsson and Nokia are partial; Huawei is capability-only for the declared RAN SON boundary. No exact common contract is established.
- Material gaps: Learned-baseline semantics, RAN element correlation, anomaly scores, event timing, stream schemas and delivery guarantees remain unverified. SO-003 is shared with Energy Saving and Interference Mitigation, all reviewed in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-SO-003**: `capability_only`. Huawei describes real-time stream processing and a single-indicator anomaly-detection algorithm that trains models from historical data and detects anomalies in current indicators.
    - Limit: Named Huawei intelligent O&M article addressing cloud core networks evidence is qualified against the generic declared system. The article addresses cloud core O&M rather than RAN SON, so this adjacent anomaly capability does not establish the declared RAN learned-baseline event stream. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei Algorithms for intelligent and automated O&M: https://www.huawei.com/en/huaweitech/publication/86/algorithms-for-intelligent-automated-om

  - **Ericsson / ERI-SO-003**: `partial`. Ericsson describes a Cell Anomaly Detector that proactively and automatically detects network performance issues, and autonomous-network agents that analyze network state, identify anomalies and causes, and apply cognitive anomaly detection.
    - Limit: Named Ericsson Cell Anomaly Detector, MasOrange deployment and autonomous-network material evidence is qualified against the generic declared system. Named product and customer-deployment evidence does not establish the generic declared-system baseline versions or anomaly event-stream schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson and MasOrange autonomous networks; Ericsson Autonomous networks explained: https://www.ericsson.com/en/press-releases/3/2025/ericsson-and-masorange-advance-autonomous-networks-with-ai-driven-automation-platform-and-rapps; https://www.ericsson.com/en/ai/autonomous-networks

  - **Nokia / NOK-SO-003**: `partial`. Nokia Design and Optimize services describes intelligent monitoring that collects granular network data and feeds AI/ML algorithms trained to detect anomalies and predict traffic surges.
    - Limit: Named Nokia Design and Optimize services material evidence is qualified against the generic declared system. Named services evidence does not establish the declared RAN SON baseline semantics or common anomaly event-stream contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Design and Optimize services: https://www.nokia.com/mobile-networks/services/network-planning-and-optimization/

### Cell Self-Configuration

- Interface: `dea:integration-interface-radio-access-network-ran-self-organizing-network-cell-self-configuration`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located plug-and-play and deployment automation does not verify one declared new-cell integration REST direction..
- Pinned offering: Aggregated service contract of the Self-Organizing Network sub-system of a Radio Access Network (RAN): Self-configure new cells on integration.
- Protocol and contract: Huawei describes PnP eNodeB connection to the OSS with automatic software and configuration updates, plus call-procedure tests for each new site or cell. Ericsson describes an EIAP example automating cloud RAN installation, configuration, validation and testing to ready a cell for the network. Nokia describes modules that automate planning, provisioning and verification. No common REST contract is established. No common cell and site identifiers, integration request, configuration payload, validated-state response, REST resource, rollback model or common error contract is established.
- Boundary identity: Huawei and Ericsson provide direct deployment or configuration automation evidence; Nokia provides adjacent provisioning capability. None verifies one generic declared new-cell REST boundary identity.
- Corroboration: Huawei and Ericsson are partial; Nokia is capability-only. No exact common contract is established.
- Material gaps: New-cell correlation, integration payloads, validation, rollback, REST operations and common errors remain unverified. SO-001 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-SO-001**: `partial`. The TELUS and Huawei SON white paper describes PnP deployment allowing eNodeBs to connect to the OSS and update software and configurations automatically, and an auto call-P test for each new site or cell.
    - Limit: Dated joint TELUS and Huawei Next Generation SON white paper evidence is qualified against the generic declared system. Dated joint plug-and-play evidence does not establish current Huawei product behavior or the generic declared-system REST new-cell integration contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: TELUS and Huawei Next Generation SON for 5G: https://www-file.huawei.com/admin/asset/v1/pro/view/905fcc5eda0f4c019f41e31d6386e243.pdf

  - **Ericsson / ERI-SO-001**: `partial`. Ericsson describes an EIAP example that automates cloud RAN installation from scratch, including deployment, configuration, validation and testing, readying a cell to become part of the network in three to four hours.
    - Limit: Named Ericsson 5G Centralized Neighbor Relations rApp and EIAP material evidence is qualified against the generic declared system. A cloud RAN installation example does not establish the generic declared-system REST self-configuration operations for every new cell integration. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Solving operational issues with 5G CNR: https://www.ericsson.com/en/blog/2022/11/solving-operational-issues-with-5g-cnr

  - **Nokia / NOK-SO-001**: `capability_only`. Nokia MantaRay SON describes modules that automate planning, provisioning and verification of the network.
    - Limit: Named Nokia MantaRay SON material evidence is qualified against the generic declared system. General planning, provisioning and verification automation does not explicitly establish new-cell self-configuration through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia MantaRay SON: https://www.nokia.com/mobile-networks/ran-operations/network-management-son/

### Coverage & Capacity Optimization

- Interface: `dea:integration-interface-radio-access-network-ran-self-organizing-network-coverage-capacity-optimization`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Internal RAN provider to internal analyst consumer; located coverage and capacity optimization capabilities do not verify one declared self-optimization file-transfer batch direction..
- Pinned offering: Aggregated service contract of the Self-Organizing Network sub-system of a Radio Access Network (RAN): Self-optimize coverage and capacity.
- Protocol and contract: Huawei identifies CCO among SON auto-optimization functions and describes automated coverage and capacity prediction in a dated joint white paper. Ericsson Frequency Layer Manager uses coverage KPIs and closed-loop automation to redistribute users from congested cells to cells with spare capacity. Nokia describes AI-driven capacity planning, automated network optimization and dynamic resource allocation. No common file-transfer batch contract is established. No common cell and cluster identifiers, coverage and capacity metrics, optimization files, request or result schema, batch manifest, transfer protocol, scheduling rule or common error contract is established.
- Boundary identity: All three publishers provide direct coverage or capacity optimization evidence, but dated conceptual, product and services material does not verify the declared file-transfer batch identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Coverage and capacity semantics, cell correlation, optimization payloads, batch manifests, file-delivery guarantees and common errors remain unverified. SO-002 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-SO-002**: `partial`. The TELUS and Huawei SON white paper identifies CCO among automatic optimization functions and describes coverage prediction and capacity prediction that can be automated through SON.
    - Limit: Dated joint TELUS and Huawei Next Generation SON white paper evidence is qualified against the generic declared system. Dated joint conceptual evidence does not establish current Huawei product behavior or the declared file-transfer batch optimization contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: TELUS and Huawei Next Generation SON for 5G: https://www-file.huawei.com/admin/asset/v1/pro/view/905fcc5eda0f4c019f41e31d6386e243.pdf

  - **Ericsson / ERI-SO-002**: `partial`. Ericsson Frequency Layer Manager uses coverage balance, contiguity and an app coverage KPI, and applies closed-loop automation to redistribute users from congested cells to cells with spare capacity.
    - Limit: Named Ericsson Frequency Layer Manager rApp material evidence is qualified against the generic declared system. Product closed-loop optimization does not establish the declared internal-analyst file-transfer batch interface or common metrics. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Frequency Layer Manager rApp demo: https://www.ericsson.com/en/blog/2022/10/how-csps-can-achieve-balance-in-ran-environments-a-demo

  - **Nokia / NOK-SO-002**: `partial`. Nokia Design and Optimize services describes AI-driven forecasting, capacity planning and automated network optimization, plus dynamic resource allocation and self-optimizing networks.
    - Limit: Named Nokia Design and Optimize services material evidence is qualified against the generic declared system. Named services and optimization evidence does not establish the declared file-transfer batch interface, payload or delivery contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Design and Optimize services: https://www.nokia.com/mobile-networks/services/network-planning-and-optimization/

### Energy Saving

- Interface: `dea:integration-interface-radio-access-network-ran-self-organizing-network-energy-saving`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Internal RAN provider to internal machine consumer; located idle-mode and energy-saving capabilities do not verify one declared energy-state file-transfer batch direction..
- Pinned offering: Service contract of the Self-Organizing Network sub-system of a Radio Access Network (RAN): Puts idle capacity into energy-saving states.
- Protocol and contract: Huawei describes 0 Bit 0 Watt energy savings during idle periods. Ericsson describes dynamic configuration, monitoring and optimization of RAN energy-saving features. Nokia describes AI-powered energy-feature optimization, intelligent shutdown and sleep modes, and an stc customer case using AI/ML base-station energy-saving optimization. No common file-transfer batch contract is established. No common cell and capacity identifiers, idle-state request, energy-state response, batch file schema, transfer protocol, scheduling rule, rollback model or common error contract is established.
- Boundary identity: All three publishers provide direct energy-saving evidence, but portfolio, product and customer-case material does not verify the declared internal-machine file-transfer batch identity.
- Corroboration: All three publishers are partial. No exact common contract is established.
- Material gaps: Idle-capacity semantics, cell correlation, energy-state payloads, batch scheduling, rollback, file-delivery guarantees and common errors remain unverified. SO-003 collision review completes across the three records in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-SO-003**: `partial`. Huawei describes its 0 Bit 0 Watt approach as focusing primarily on energy savings during idle periods, extended by 0 Bit 0 Watt 0 Loss across the network and all time periods.
    - Limit: Named Huawei 5G RAN portfolio material evidence is qualified against the generic declared system. Portfolio energy-efficiency evidence does not establish the declared internal-machine file-transfer batch operations or idle-capacity state schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei 5G RAN portfolio announcement: https://www.huawei.com/en/news/2026/9/leader-5g-ran

  - **Ericsson / ERI-SO-003**: `partial`. Ericsson describes Future Connections Nix RAN Energy Saver dynamically configuring, monitoring and optimizing RAN energy-saving features while avoiding impact on service performance in the MasOrange deployment.
    - Limit: Named Ericsson MasOrange deployment and Future Connections Nix RAN Energy Saver material evidence is qualified against the generic declared system. Named product and customer-deployment evidence does not establish idle-capacity state transitions or the declared file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson and MasOrange advance Autonomous Networks: https://www.ericsson.com/en/press-releases/3/2025/ericsson-and-masorange-advance-autonomous-networks-with-ai-driven-automation-platform-and-rapps

  - **Nokia / NOK-SO-003**: `partial`. Nokia describes AI-powered optimization of RAN energy-efficiency features, intelligent shutdown and sleep modes for network elements, and an stc case reporting AI/ML optimization of base-station energy-saving features with 6 percent lower 4G energy consumption without KPI degradation.
    - Limit: Named Nokia MantaRay SON, Design and Optimize services and stc customer-case material evidence is qualified against the generic declared system. Product, services and customer-case evidence does not establish the generic declared-system idle-capacity file-transfer batch contract or current-release behavior. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia MantaRay SON; Nokia Design and Optimize services; Nokia stc energy-saving customer case: https://www.nokia.com/mobile-networks/ran-operations/network-management-son/; https://www.nokia.com/mobile-networks/services/network-planning-and-optimization/; https://www.nokia.com/customer-success/stc-uses-nokia-son-to-improve-ran-energy-efficiency-with-ai-powered-energy-savings-management/

### Interference Mitigation

- Interface: `dea:integration-interface-radio-access-network-ran-self-organizing-network-interference-mitigation`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal RAN provider to internal machine consumer; located coordination and automation capabilities do not verify one declared automatic interference detection and mitigation REST direction..
- Pinned offering: Aggregated service contract of the Self-Organizing Network sub-system of a Radio Access Network (RAN): Detect and mitigate interference automatically.
- Protocol and contract: Huawei describes the need to coordinate transmission and avoid interference among cells, alongside general SON self-optimization. Ericsson describes dynamic RAN resource management and automation. Nokia describes automated SON operations and dynamic resource allocation. None of the saved full reads establishes automatic interference detection and mitigation. No common REST contract is established. No common cell and neighbor identifiers, interference measurement, detection event, mitigation request, decision response, REST resource, state model or common error contract is established.
- Boundary identity: Adjacent coordination, resource-management and automation capabilities do not verify the boundary identity of detecting and mitigating interference automatically.
- Corroboration: All three publishers are capability-only for the declared interference-mitigation boundary. No exact common contract is established.
- Material gaps: Interference detection semantics, measurements, cell correlation, mitigation decisions, REST operations and common errors remain unverified. SO-003 collision review completes across the three records in this batch.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Huawei / HWR-SO-003**: `capability_only`. The TELUS and Huawei SON white paper describes the need to coordinate transmission and avoid interference among cells, and describes general SON self-optimization that monitors performance and evaluates adjustments.
    - Limit: Dated joint TELUS and Huawei Next Generation SON white paper evidence is qualified against the generic declared system. General interference-coordination and self-optimization material does not explicitly establish automatic interference detection and mitigation through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: TELUS and Huawei Next Generation SON for 5G: https://www-file.huawei.com/admin/asset/v1/pro/view/905fcc5eda0f4c019f41e31d6386e243.pdf

  - **Ericsson / ERI-SO-003**: `capability_only`. Ericsson Intelligent RAN Automation describes dynamic configuration, real-time adaptation and a Dynamic Resource Allocator that manages RAN resources according to network demands.
    - Limit: Named Ericsson Intelligent RAN Automation material evidence is qualified against the generic declared system. General resource management and automation do not explicitly establish automatic interference detection and mitigation through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Intelligent RAN Automation: https://www.ericsson.com/en/ran/intelligent-ran-automation

  - **Nokia / NOK-SO-003**: `capability_only`. Nokia MantaRay SON describes automated operations, and Design and Optimize services describes AI/ML-driven analytics and dynamic resource allocation.
    - Limit: Named Nokia MantaRay SON and Design and Optimize services material evidence is qualified against the generic declared system. General SON automation and resource allocation do not explicitly establish automatic interference detection and mitigation through the declared REST boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia MantaRay SON; Nokia Design and Optimize services: https://www.nokia.com/mobile-networks/ran-operations/network-management-son/; https://www.nokia.com/mobile-networks/services/network-planning-and-optimization/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://www.ericsson.com/en/reports-and-papers/research-papers/evaluations-of-lte-automatic-neighbor-relations | unavailable_or_unusable | The saved read reports a network failure and no page content. It is not used for any claim and no capability absence is inferred. |
| https://www.ericsson.com/en/portfolio/cross-portfolio/rapp-directory/network-deployment/hclsoftware-ane-o-rapp | unavailable_or_unusable | The saved retrieval attempt failed with 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://www.ericsson.com/en/blog/2019/9/overview-of-remote-interference-management | unavailable_or_unusable | The saved read reports a network failure and no page content. It is not used for any claim and no capability absence is inferred. |
| https://www.ericsson.com/en/portfolio/network-optimization/spectrum-net | unavailable_or_unusable | The saved retrieval attempt failed with 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://www.nokia.com/bell-labs/publications-and-media/publications/advancements-in-5g-new-radio-tdd-cross-link-interference-mitigation/ | unavailable_or_unusable | The saved read returned only generic Nokia Bell Labs navigation without the publication body. It is unusable for claim support and no capability absence is inferred. |
| https://www.nokia.com/ai-and-analytics/energy-efficiency/ | unavailable_or_unusable | The saved retrieval attempt failed with 404 Not Found. The read is not used for any claim and no capability absence is inferred. |
| https://onestore.nokia.com/asset/i/213273 | secondary | The Nokia-hosted read contains Appledore Research analysis rather than first-party Nokia product proof. It is excluded from claim support and no capability absence is inferred. |

## Source appendix

- https://www-file.huawei.com/admin/asset/v1/pro/view/905fcc5eda0f4c019f41e31d6386e243.pdf
- https://www.ericsson.com/en/blog/2022/11/solving-operational-issues-with-5g-cnr
- https://www.zte.com.cn/global/about/magazine/zte-technologies/2020/5-en/special-topic/7.html
- https://www.huawei.com/en/huaweitech/publication/86/algorithms-for-intelligent-automated-om
- https://www.ericsson.com/en/press-releases/3/2025/ericsson-and-masorange-advance-autonomous-networks-with-ai-driven-automation-platform-and-rapps
- https://www.ericsson.com/en/ai/autonomous-networks
- https://www.nokia.com/mobile-networks/services/network-planning-and-optimization/
- https://www.nokia.com/mobile-networks/ran-operations/network-management-son/
- https://www.ericsson.com/en/blog/2022/10/how-csps-can-achieve-balance-in-ran-environments-a-demo
- https://www.huawei.com/en/news/2026/9/leader-5g-ran
- https://www.nokia.com/customer-success/stc-uses-nokia-son-to-improve-ran-energy-efficiency-with-ai-powered-energy-savings-management/
- https://www.ericsson.com/en/ran/intelligent-ran-automation

## Coverage and handoff

Coverage becomes 194 reviewed / 433 unreviewed / 582 vendor-source rows. T4 is 42/42 reviewed; mobile core is 25/25 and RAN is 17/17. T4 is complete after this batch; no batch 30 is authorized. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
