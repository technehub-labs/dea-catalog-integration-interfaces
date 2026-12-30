# CR-024 Tranche 3 batch 18 findings: telecom BSS order management and orchestration

## Scope and decision posture

- Review date: 2026-12-30.
- Immutable pins: interfaces `814d17c1825abc6c7adbc7f729aef85db91013a3`; ISS `99ee85017e3b1ae9e77d2f471781791ff942b8c2`; ISC `1530a667a9eace490fa3344d9afa32fabfb93e64`.
- Six service-bound telecom BSS records; 18 declared vendor/project references; six boundary assessments.
- Ratings: **13 partial / 5 capability_only / 0 unsupported / 0 exact_boundary**.
- All six boundary rows recommend `remediate_vendor_evidence;remediate_boundary_definition`. Every owner decision remains `not_decided`.
- These are reviewer recommendations only. No catalogue entity, relationship, `lifecycle_status` or `governance.approval_status` was changed.

## Material cross-cutting findings

### 1. OM-001 identifiers are shared across four records

The independent preflight read all **51 pinned T3 interfaces**, comprising **153 external-reference rows and 96 unique identifiers**. `AMB-OM-001`, `SCC-OM-001` and `NCK-OM-001` are each shared by:

1. Order Capture, reviewed in this batch;
2. Order SLA, reviewed in this batch;
3. Order Status Notification, reviewed in this batch;
4. Quote-to-Order, still `not_reviewed` at this baseline.

The other nine distinct batch-18 identifiers are unique to their intended records in the all-51 T3 preflight. Batch 18 therefore has 18 vendor rows but only 12 unique identifiers. Existing collisions outside this batch were not reassessed. The relationship audit uses the interface repository's `relationships/v1-alpha/relationships.yaml` and its `rel:if-` identifiers; separate ISS `rel:iss-` identifiers are not substituted.

### 2. Capability evidence does not establish the declared common contracts

Amdocs' June 2026 SVO datasheet is the strongest current cross-record source: it documents order lifecycle, CFS/RFS decomposition, fallout handling, rollback/retry, SLA milestones, jeopardy, escalation notifications, status propagation and northbound TMF/native API families. It does not supply operation-level contracts for the six declared boundaries. Every Amdocs row expressly qualifies the mapping from generic `Amdocs BSS Suite` to product-specific SVO, OSO or DigitalONE material.

Salesforce provides strong product-specific evidence. Industries CPQ submits commercial orders to Industries Order Management; decomposition creates fulfillment requests; dashboards expose fallout, task, milestone and jeopardy status. ODIN accepts notifications from external order management systems through Apex or REST API calls and documents sample payloads, reason codes and state values. This is real integration evidence, but its system-to-system direction is not silently mapped to external-customer message-topic event push or to a common cross-vendor REST contract.

Netcracker documents CPQ/quote-to-order, decomposition, orchestration, tracking and zero-fallout claims. Located material does not establish the declared common REST or customer event contracts. Zero-fallout marketing is not treated as proof of a manual-intervention API.

### 3. Retrieval and product-mapping limits are explicit

- All vendor claims cited in the 18 rows come from full first-party page/PDF reads. Targeted searches were used to locate sources and test product fit; no search-excerpt-only claim is relied on in this batch.
- Salesforce Order Management Roles, Dynamic Revenue Orchestrator and Industries CPQ direct reads returned only 299, 48 and 299 characters respectively. They are unusable and not relied on.
- The Netcracker Sales and Customer Service Cloud URL returned 404 and is not used: https://www.netcracker.com/portfolio/solutions/monetization-and-customer-experience/netcracker-cloud-bss-sales-and-customer-service-cloud.html
- A separate Salesforce Order Management platform-events page was read in full: https://help.salesforce.com/s/articleView?id=sf.om_platform_events.htm&language=en_US&type=5. It belongs to `Salesforce Order Management`, not the declared Communications Cloud/Industries Order Management product context, so it is excluded from vendor-claim support rather than silently mapped.
- Pages without an explicit publication/update date are marked `date_not_disclosed`; retrieval/crawl metadata is not treated as publication date. Dated PDF metadata is recorded as such and does not confirm current-release behavior.
- Prior batch-17 Amdocs/Matrixx ownership and MC-001 caveats remain unchanged. No historical CSV is rewritten by this batch.

## Per-record conclusions

### Order Capture

- Interface: `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-capture`
- Declared boundary: `rest-api` / `mixed` / `request-response`; relationship `rel:if-0550-exposes`.
- Pinned offering: Aggregated service contract of the Order Management & Orchestration sub-system of a Telecom Business Support System (BSS): Capture customer orders across channels.
- Direction and protocol: Declared mixed-consumer REST request-response boundary to capture customer orders across channels. Amdocs documents order origins from self-service, agent and B2B admin channels plus northbound TMF 622; Salesforce documents B2B/B2C order capture, CPQ submission to Order Management and an Order Management Integration Layer invoked by Apex or REST; Netcracker documents channel-independent CPQ and quote-to-order processing. No common order-capture operation is verified. rest-api/request-response declared. Salesforce ODIN provides a product-specific integration layer that accepts notifications from external order management systems through Apex or REST API calls. Amdocs lists TMF 622 among northbound APIs and Netcracker describes open/TMF-aligned CPQ integration, but neither located source proves the declared common capture operation. ODIN notification intake is not silently reversed into an order-capture request contract.
- Contract and identity: No common order resource, channel/customer identifier model, create/capture operation, request/response schema, validation and reason-code semantics, idempotency key or error/retry contract is supplied. Order-capture capability and product-specific integration mechanisms are corroborated, but they do not establish one substitutable mixed-consumer REST boundary. AMB/SCC/NCK-OM-001 are shared by Order Capture, Order SLA, Order Status Notification and the still-unreviewed Quote-to-Order record.
- Corroboration: Amdocs partial; Salesforce partial with product-specific ODIN REST evidence; Netcracker partial.
- Independent publishers: 3 (Amdocs; Salesforce; Netcracker).
- Material gaps: No common order-capture REST operation/schema, channel model, idempotency or error semantics; OM-001 is shared across four records and generic Amdocs BSS Suite mapping requires qualification.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Order Decomposition

- Interface: `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-decomposition`
- Declared boundary: `rest-api` / `internal-application` / `request-response`; relationship `rel:if-0551-exposes`.
- Pinned offering: Aggregated service contract of the Order Management & Orchestration sub-system of a Telecom Business Support System (BSS): Decompose orders into service requests.
- Direction and protocol: Declared internal-application REST request-response boundary to decompose orders into service requests. Amdocs documents product-to-CFS/RFS decomposition; Salesforce documents enrichment of commercial orders with technical attributes and generation of fulfillment requests; Netcracker documents parsing, decomposition and mapping validated orders to services and resources. No common decomposition operation is verified. rest-api/request-response declared. Located evidence describes catalog-driven transformation, fulfillment-request generation and downstream system connections. Amdocs lists northbound TMF APIs, but the located material does not tie a specific REST operation to decomposition. Salesforce and Netcracker do not supply an equivalent common internal-application request/response contract.
- Contract and identity: No common commercial/technical order schema, CFS/RFS or service/resource mapping model, decomposition-rule representation, fulfillment-request operation, synchronous response schema or transformation-error contract is supplied. Decomposition capability and mapping semantics are corroborated by all three publishers, but product-specific catalog rules and fulfillment requests do not establish one substitutable internal-application REST boundary. AMB/SCC/NCK-OM-002 are unique to this record in the all-51 T3 preflight.
- Corroboration: Amdocs partial; Salesforce partial; Netcracker partial.
- Independent publishers: 3 (Amdocs; Salesforce; Netcracker).
- Material gaps: No common decomposition REST resource/operation, canonical input/output schema, mapping-rule semantics or transformation-error contract; generic Amdocs BSS Suite mapping remains qualified.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Order Fallout Management

- Interface: `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-fallout-management`
- Declared boundary: `rest-api` / `internal-application` / `request-response`; relationship `rel:if-0552-exposes`.
- Pinned offering: Aggregated service contract of the Order Management & Orchestration sub-system of a Telecom Business Support System (BSS): Manage order fallout and manual interventions.
- Direction and protocol: Declared internal-application REST request-response boundary to manage order fallout and manual interventions. Amdocs documents integrated fallout management, automated/manual error handling, rollback and retry; Salesforce documents fallout dashboards, manual tasks, failed orders and jeopardy distribution; Netcracker claims fallout elimination and zero-fallout orchestration. No common fallout-management operation is verified. rest-api/request-response declared. Located evidence describes product workflows, guided manual tasks, dashboards and operational monitoring. None of the located sources supplies a common internal-application REST fallout operation or synchronous intervention contract. Netcracker zero-fallout marketing is not evidence of a manual-intervention API.
- Contract and identity: No common fallout record/task schema, fallout query or intervention operation, manual-assignment semantics, state-transition model, rollback/retry request-response behavior or error/escalation contract is supplied. Fallout handling and operational visibility are corroborated to different degrees, but dashboards, workflow capabilities and zero-fallout claims do not establish one substitutable internal-application REST boundary. AMB/SCC/NCK-OM-005 are unique to this record in the all-51 T3 preflight.
- Corroboration: Amdocs partial; Salesforce partial; Netcracker capability_only.
- Independent publishers: 3 (Amdocs; Salesforce; Netcracker).
- Material gaps: No common fallout REST resource/operation, intervention state model or rollback/retry contract; Netcracker evidence does not substantiate the declared manual-intervention boundary.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Order Milestone Tracking

- Interface: `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-milestone-tracking`
- Declared boundary: `rest-api` / `internal-application` / `request-response`; relationship `rel:if-0553-exposes`.
- Pinned offering: Aggregated service contract of the Order Management & Orchestration sub-system of a Telecom Business Support System (BSS): Track order milestones through to completion.
- Direction and protocol: Declared internal-application REST request-response boundary to track order milestones through completion. Amdocs documents real-time progress, hierarchical order views, milestone-based monitoring and status propagation; Salesforce documents task/milestone status and expected completion dashboards; Netcracker documents order orchestration/tracking and centralized order-status monitoring. No common milestone-tracking operation is verified. rest-api/request-response declared. Located evidence describes application views, dashboards, status aggregation and tracking capabilities. Amdocs lists northbound API families but does not locate a specific milestone-tracking REST operation. No common internal-application query/request-response contract is established.
- Contract and identity: No common milestone resource, order/task/milestone identifier model, status and timestamp schema, query/list operation, pagination/filter semantics or completion-notification response contract is supplied. Milestone tracking is corroborated at capability and data-visibility level, but product dashboards and status views do not establish one substitutable internal-application REST boundary. AMB/SCC/NCK-OM-004 are unique to this record in the all-51 T3 preflight.
- Corroboration: Amdocs partial; Salesforce partial; Netcracker capability_only.
- Independent publishers: 3 (Amdocs; Salesforce; Netcracker).
- Material gaps: No common milestone REST resource/query, canonical status/timestamp schema or completion semantics; Netcracker located evidence remains tracking-capability only.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Order SLA

- Interface: `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-sla`
- Declared boundary: `rest-api` / `internal-analyst` / `request-response`; relationship `rel:if-0554-exposes`.
- Pinned offering: Service contract of the Order Management & Orchestration sub-system of a Telecom Business Support System (BSS): Monitors order cycle time against commitments.
- Direction and protocol: Declared internal-analyst REST request-response boundary to monitor order cycle time against commitments. Amdocs documents SLA-based milestones, jeopardy detection and escalation; Salesforce documents RED/YELLOW/GREEN jeopardy, expected completion dates, queues and SLA-adherence dashboards; Netcracker documents order-status monitoring and task time tracking but not an explicit common SLA contract. No common analyst-facing REST operation is verified. rest-api/request-response declared. Located evidence describes analyst dashboards, queues, status fields and scheduled jeopardy management. Amdocs lists northbound APIs but does not locate a specific SLA-monitoring REST operation. No common internal-analyst query/request-response contract is established.
- Contract and identity: No common SLA/jeopardy metric schema, commitment and expected-completion timestamps, threshold/severity model, analyst query operation, aggregation dimensions or escalation/response contract is supplied. SLA monitoring is corroborated by Amdocs and Salesforce with different product models, while Netcracker provides adjacent monitoring evidence. These do not establish one substitutable internal-analyst REST boundary. AMB/SCC/NCK-OM-001 are shared by Order Capture, Order SLA, Order Status Notification and the still-unreviewed Quote-to-Order record.
- Corroboration: Amdocs partial; Salesforce partial; Netcracker capability_only.
- Independent publishers: 3 (Amdocs; Salesforce; Netcracker).
- Material gaps: No common SLA/jeopardy REST query/schema, severity and timestamp semantics or escalation contract; OM-001 is shared across four records.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Order Status Notification

- Interface: `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-status-notification`
- Declared boundary: `message-topic` / `external-customer` / `event-push`; relationship `rel:if-0555-exposes`.
- Pinned offering: Service contract of the Order Management & Orchestration sub-system of a Telecom Business Support System (BSS): Notifies customers of order progress milestones.
- Direction and protocol: Declared external-customer message-topic event-push boundary to notify customers of order progress milestones. Amdocs documents status propagation and configurable escalation notifications, while older OSO material describes fulfillment-status notifications for error handling; Salesforce documents completed-order notification to the originating system and ODIN notification intake from external order management; Netcracker documents order tracking/status monitoring. None establishes external-customer message-topic event push. message-topic/event-push declared. Salesforce ODIN accepts notifications from external order management systems through Apex or REST API calls, and the process flow sends completion notification to the originating system. Those are product-specific system-to-system integration paths, not a customer-facing message topic. Amdocs notification wording concerns escalation/error handling and Netcracker located evidence concerns monitoring, not customer event delivery.
- Contract and identity: No common external-customer recipient/subscription model, topic name, event envelope, order-progress milestone schema, delivery guarantee, retry/dead-letter behavior or customer notification operation is supplied. Status notification and tracking capabilities exist, but internal escalation, originating-system callbacks and monitoring dashboards are not the declared external-customer message-topic boundary. AMB/SCC/NCK-OM-001 are shared by Order Capture, Order SLA, Order Status Notification and the still-unreviewed Quote-to-Order record.
- Corroboration: Amdocs capability_only; Salesforce partial for system notification mechanics but not customer/topic direction; Netcracker capability_only.
- Independent publishers: 3 (Amdocs; Salesforce; Netcracker).
- Material gaps: No external-customer message-topic/event-push contract, recipient/subscription model, event schema or delivery semantics; OM-001 is shared across four records and located notification directions differ.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

## Source appendix

### Order Capture vendor evidence

- **Amdocs BSS Suite** (`AMB-OM-001`), `partial`, independent contribution 1. The Digital-to-Network Automation brochure shows DigitalONE customer orders through digital channels and says OSO accepts orders originating from self-service, a customer agent or B2B admin. The June 2026 SVO datasheet manages order lifecycle from creation through completion and lists northbound TMF 622 Product Order alongside native APIs.
  - Source: Amdocs Digital-to-Network Automation brochure; Amdocs Service Orchestration datasheet, June 2026. Publication/update: 2020-11-20 (PDF metadata); 2026-06-08 (PDF metadata).
  - URLs: https://www.amdocs.com/sites/default/files/2021-07/Digital-to-Network-Automation-brochure.pdf; https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Service-Orchestration-Datasheet-06-2026.pdf
  - Limit: These substantiate multi-channel order origination, lifecycle and API-family aspects, not the declared common REST capture operation. No common request/response schema, idempotency or error contract is located. The declared system is the generic Amdocs BSS Suite; SVO, OSO and DigitalONE evidence is product-specific and is not silently treated as proof of a suite-wide common contract.
- **Salesforce Communications Cloud** (`SCC-OM-001`), `partial`, independent contribution 1. Communications Cloud describes Order Capture for B2B and B2C services and CPQ-generated quotes/orders. The process flow says commercial orders are submitted from Industries CPQ into Order Management. ODIN documents an integration layer that accepts notifications from external order management systems and can be invoked through Apex code or a REST API call, with sample payloads, reason codes and state values.
  - Source: Salesforce Communications Cloud; Salesforce Industries Order Management: Order Management Process Flow; Salesforce Order Management Integration in Industries CPQ. Publication/update: date_not_disclosed.
  - URLs: https://help.salesforce.com/s/articleView?id=ind.comms_communications_and_media_clouds_34031.htm&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_t_order_management_process_flow_229620.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_order_management_integration_in_industries_cpq.htm&language=en_US&type=5
  - Limit: This substantiates order capture and a real product-specific REST integration mechanism. ODIN is notification/back-sync integration with external order management, not proof of the declared common mixed-consumer order-capture operation, canonical schema or idempotency/error contract. The evidence is specific to Salesforce Industries Communications Cloud, Industries CPQ or Industries Order Management and does not establish a suite-wide or cross-vendor contract.
- **Netcracker** (`NCK-OM-001`), `partial`, independent contribution 1. The CPQ whitepaper describes quotation through any sales channel, a quote-to-order stage submitted for order-management processing, technical order entry and pre-integration with Product Catalog and Order Management. Commerce Management describes catalog-driven lead-to-order automation for sales teams and end customers.
  - Source: Netcracker Configure-Price-Quote Solution Whitepaper; Netcracker Commerce Management. Publication/update: 2021-03-04 (PDF metadata); date_not_disclosed.
  - URLs: https://www.netcracker.com/assets/portfolio/solutions/intelligent-sales-automation/netcracker_cpq-whitepaper.pdf; https://www.netcracker.com/portfolio/products/digital-commerce-monetization/commerce-management
  - Limit: These substantiate channel-independent quote/order capture aspects, but no located REST capture operation, common order schema, request/response semantics or idempotency/error contract is supplied. The evidence is product-specific and does not establish a Netcracker-wide or cross-vendor contract.

### Order Decomposition vendor evidence

- **Amdocs BSS Suite** (`AMB-OM-002`), `partial`, independent contribution 1. The June 2026 SVO datasheet dynamically decomposes product orders into Customer-Facing Services and Resource-Facing Services, supports service reuse checks and optimized service-plan generation, and lists northbound TMF 622/641/638/633/701 plus native APIs. The 2022 Service Fulfillment sheet also describes static and dynamic product/service decomposition.
  - Source: Amdocs Service Orchestration datasheet, June 2026; Amdocs Service Fulfillment data sheet, December 2022. Publication/update: 2026-06-08 (PDF metadata); 2022-12-22 (PDF metadata).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Service-Orchestration-Datasheet-06-2026.pdf; https://www.amdocs.com/sites/default/files/2023-01/Amdocs-Service-Fulfillment-data-sheet-dec22.pdf
  - Limit: This substantiates decomposition capability, CFS/RFS semantics and API-family support, but not a specific common internal-application REST decomposition operation or canonical request/response and error contract. The declared system is the generic Amdocs BSS Suite; SVO, OSO and DigitalONE evidence is product-specific and is not silently treated as proof of a suite-wide common contract.
- **Salesforce Communications Cloud** (`SCC-OM-002`), `partial`, independent contribution 1. Salesforce Order Decomposition enriches commercial orders with CFSs, RFSs and technical attributes, checks subscriber inventory, and generates sub-orders or fulfillment requests with related tasks. It documents decomposition relationships, conditions and mapping rules. The process flow then dynamically builds an orchestration plan and exchanges data with downstream fulfillment systems.
  - Source: Salesforce Industries Order Management: Order Decomposition; Salesforce Industries Order Management: Order Management Process Flow. Publication/update: date_not_disclosed.
  - URLs: https://help.salesforce.com/s/articleView?id=ind.comms_t_order_decomposition_229652.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_t_order_management_process_flow_229620.htm&language=en_US&type=5
  - Limit: This substantiates decomposition inputs, mapping semantics and fulfillment-request outputs. It does not establish the declared internal-application REST operation, common request/response schema or transformation-error semantics. The evidence is specific to Salesforce Industries Communications Cloud, Industries CPQ or Industries Order Management and does not establish a suite-wide or cross-vendor contract.
- **Netcracker** (`NCK-OM-002`), `partial`, independent contribution 1. Netcracker Intelligent Sales Automation states that Customer Order Management automates customer order decomposition, processing and orchestration; validated orders are parsed, decomposed and mapped to underlying services and resources to begin fulfillment.
  - Source: Netcracker Intelligent Sales Automation. Publication/update: date_not_disclosed.
  - URLs: https://www.netcracker.com/portfolio/solutions/monetization-and-customer-experience/intelligent-sales-automation.html
  - Limit: This substantiates decomposition and service/resource mapping semantics, but no located REST operation, internal-application request/response schema, decomposition-rule representation or error contract is supplied. The evidence is product-specific and does not establish a Netcracker-wide or cross-vendor contract.

### Order Fallout Management vendor evidence

- **Amdocs BSS Suite** (`AMB-OM-005`), `partial`, independent contribution 1. The June 2026 SVO datasheet describes integrated fallout management, automated and manual error handling, rollback and retry mechanisms, guided manual tasks and ad-hoc interventions. The Digital-to-Network brochure describes manual and automatic fallout remediation based on preconfigured policy.
  - Source: Amdocs Service Orchestration datasheet, June 2026; Amdocs Digital-to-Network Automation brochure. Publication/update: 2026-06-08 (PDF metadata); 2020-11-20 (PDF metadata).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Service-Orchestration-Datasheet-06-2026.pdf; https://www.amdocs.com/sites/default/files/2021-07/Digital-to-Network-Automation-brochure.pdf
  - Limit: This substantiates fallout handling and manual-intervention capability, but not the declared internal-application REST operation, common fallout/task schema or intervention state-transition and response contract. The declared system is the generic Amdocs BSS Suite; SVO, OSO and DigitalONE evidence is product-specific and is not silently treated as proof of a suite-wide common contract.
- **Salesforce Communications Cloud** (`SCC-OM-005`), `partial`, independent contribution 1. The Order Tracking dashboards include Fallout Management, My Orders and Tasks, and Order Analysis. They expose manual tasks ready for completion, task/milestone status, failed orders, orders requiring attention and jeopardy distribution by milestone; the jeopardy page describes escalation or re-prioritization actions.
  - Source: Salesforce Analytics for Communications: Order Tracking Dashboards; Salesforce Industries Order Management: Manage Jeopardy (Service Level Agreements). Publication/update: date_not_disclosed.
  - URLs: https://help.salesforce.com/s/articleView?id=sf.bi_template_comms_ordertracking_dashboards.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_t_manage_jeopardyservice_level_agreements__238386.htm&language=en_US&type=5
  - Limit: This substantiates fallout monitoring and manual-work management aspects. Dashboards and queues do not establish the declared internal-application REST fallout operation, common intervention schema or state-transition/response contract. The evidence is specific to Salesforce Industries Communications Cloud, Industries CPQ or Industries Order Management and does not establish a suite-wide or cross-vendor contract.
- **Netcracker** (`NCK-OM-005`), `capability_only`, independent contribution 1. Netcracker Intelligent Sales Automation claims that Customer Order Management completely eliminates order fallout, while Commerce Management describes zero-fallout orchestration and flexibility for inflight changes.
  - Source: Netcracker Intelligent Sales Automation; Netcracker Commerce Management. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.netcracker.com/portfolio/solutions/monetization-and-customer-experience/intelligent-sales-automation.html; https://www.netcracker.com/portfolio/products/digital-commerce-monetization/commerce-management
  - Limit: These are same-domain product capability claims only. They do not substantiate fallout detection records, manual-intervention operations, an internal-application REST contract or rollback/retry semantics; capability absence is not inferred. The evidence is product-specific and does not establish a Netcracker-wide or cross-vendor contract.

### Order Milestone Tracking vendor evidence

- **Amdocs BSS Suite** (`AMB-OM-004`), `partial`, independent contribution 1. The June 2026 SVO datasheet provides real-time order progress visibility with SLA-based milestones, end-to-end order tracking, hierarchical order views and milestone-based progress monitoring. It also describes model-driven status aggregation, transition and propagation across hierarchical orders and lists northbound API families.
  - Source: Amdocs Service Orchestration datasheet, June 2026. Publication/update: 2026-06-08 (PDF metadata).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Service-Orchestration-Datasheet-06-2026.pdf
  - Limit: This substantiates milestone tracking and status semantics plus API-family support, but not a specific common internal-application REST milestone query operation or canonical request/response schema. The declared system is the generic Amdocs BSS Suite; SVO, OSO and DigitalONE evidence is product-specific and is not silently treated as proof of a suite-wide common contract.
- **Salesforce Communications Cloud** (`SCC-OM-004`), `partial`, independent contribution 1. Salesforce Order Tracking dashboards show tasks and milestones for selected orders, each task/milestone status, pending milestones and expected completion times, business milestones in the orchestration plan, and average milestone completion time. The process flow manages the order lifecycle until all workflow steps complete.
  - Source: Salesforce Analytics for Communications: Order Tracking Dashboards; Salesforce Industries Order Management: Order Management Process Flow. Publication/update: date_not_disclosed.
  - URLs: https://help.salesforce.com/s/articleView?id=sf.bi_template_comms_ordertracking_dashboards.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_t_order_management_process_flow_229620.htm&language=en_US&type=5
  - Limit: This substantiates milestone status and completion-tracking aspects. Dashboards do not establish the declared internal-application REST query operation, common milestone schema, pagination/filter or timestamp contract. The evidence is specific to Salesforce Industries Communications Cloud, Industries CPQ or Industries Order Management and does not establish a suite-wide or cross-vendor contract.
- **Netcracker** (`NCK-OM-004`), `capability_only`, independent contribution 1. Netcracker Intelligent Sales Automation says Customer Order Management orchestrates and tracks customer orders. The CPQ whitepaper describes Order Status Monitoring through a centralized control panel for measuring, coordinating and managing delivery processes.
  - Source: Netcracker Intelligent Sales Automation; Netcracker Configure-Price-Quote Solution Whitepaper. Publication/update: date_not_disclosed; 2021-03-04 (PDF metadata).
  - URLs: https://www.netcracker.com/portfolio/solutions/monetization-and-customer-experience/intelligent-sales-automation.html; https://www.netcracker.com/assets/portfolio/solutions/intelligent-sales-automation/netcracker_cpq-whitepaper.pdf
  - Limit: These substantiate order-tracking capability only. No located milestone-specific REST operation, internal-application request/response schema, milestone status model or completion contract is supplied. The evidence is product-specific and does not establish a Netcracker-wide or cross-vendor contract.

### Order SLA vendor evidence

- **Amdocs BSS Suite** (`AMB-OM-001`), `partial`, independent contribution 1. The June 2026 SVO datasheet provides real-time order visibility, SLA-based milestones, jeopardy detection, configurable escalation levels and notifications. The 2022 Service Fulfillment sheet explicitly lists SLA management and service-order fulfillment tracking.
  - Source: Amdocs Service Orchestration datasheet, June 2026; Amdocs Service Fulfillment data sheet, December 2022. Publication/update: 2026-06-08 (PDF metadata); 2022-12-22 (PDF metadata).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Service-Orchestration-Datasheet-06-2026.pdf; https://www.amdocs.com/sites/default/files/2023-01/Amdocs-Service-Fulfillment-data-sheet-dec22.pdf
  - Limit: This substantiates SLA/jeopardy monitoring and escalation capability, but not the declared internal-analyst REST query operation, common metric/timestamp/severity schema or response contract. The declared system is the generic Amdocs BSS Suite; SVO, OSO and DigitalONE evidence is product-specific and is not silently treated as proof of a suite-wide common contract.
- **Salesforce Communications Cloud** (`SCC-OM-001`), `partial`, independent contribution 1. Salesforce Manage Jeopardy defines RED, YELLOW and GREEN states, calculates Earliest and Expected Completion Date, places jeopardy status on orders, orchestration items, fulfillment requests and tasks, and can populate a queue of cases in jeopardy. Order Tracking dashboards monitor SLA adherence, due dates, delayed orders and jeopardy trends.
  - Source: Salesforce Industries Order Management: Manage Jeopardy (Service Level Agreements); Salesforce Analytics for Communications: Order Tracking Dashboards. Publication/update: date_not_disclosed.
  - URLs: https://help.salesforce.com/s/articleView?id=ind.comms_t_manage_jeopardyservice_level_agreements__238386.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=sf.bi_template_comms_ordertracking_dashboards.htm&language=en_US&type=5
  - Limit: This strongly substantiates internal-analyst SLA/jeopardy monitoring semantics. It does not establish the declared REST query operation, common metric schema, aggregation interface or escalation response contract. The evidence is specific to Salesforce Industries Communications Cloud, Industries CPQ or Industries Order Management and does not establish a suite-wide or cross-vendor contract.
- **Netcracker** (`NCK-OM-001`), `capability_only`, independent contribution 1. The Netcracker CPQ whitepaper describes centralized Order Status Monitoring, task-execution tracking and management of time, budget and scope constraints, with proactive reaction to obstacles.
  - Source: Netcracker Configure-Price-Quote Solution Whitepaper. Publication/update: 2021-03-04 (PDF metadata).
  - URLs: https://www.netcracker.com/assets/portfolio/solutions/intelligent-sales-automation/netcracker_cpq-whitepaper.pdf
  - Limit: This is adjacent order-monitoring capability evidence, not explicit SLA/jeopardy monitoring against commitments. No internal-analyst REST operation, SLA metric schema, threshold/severity model or escalation contract is located; capability absence is not inferred. The evidence is product-specific and does not establish a Netcracker-wide or cross-vendor contract.

### Order Status Notification vendor evidence

- **Amdocs BSS Suite** (`AMB-OM-001`), `capability_only`, independent contribution 1. The June 2026 SVO datasheet describes model-driven status aggregation, transition and propagation across hierarchical orders plus configurable escalation levels and notifications. The Digital-to-Network brochure says OSO sends fulfillment-status notifications for error handling.
  - Source: Amdocs Service Orchestration datasheet, June 2026; Amdocs Digital-to-Network Automation brochure. Publication/update: 2026-06-08 (PDF metadata); 2020-11-20 (PDF metadata).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Service-Orchestration-Datasheet-06-2026.pdf; https://www.amdocs.com/sites/default/files/2021-07/Digital-to-Network-Automation-brochure.pdf
  - Limit: These are adjacent status-propagation and operational-notification capabilities. They do not establish external-customer recipients, a message topic, event-push delivery or a customer progress-milestone event schema. The declared system is the generic Amdocs BSS Suite; SVO, OSO and DigitalONE evidence is product-specific and is not silently treated as proof of a suite-wide common contract.
- **Salesforce Communications Cloud** (`SCC-OM-001`), `partial`, independent contribution 1. The Industries Order Management process flow sends a completed-order notification to the originating system. ODIN exposes an interface that accepts notifications from external order management systems, invoked through Apex or REST API calls, and documents sample notification payloads, reason codes and state values with custom handler hooks.
  - Source: Salesforce Industries Order Management: Order Management Process Flow; Salesforce Order Management Integration in Industries CPQ. Publication/update: date_not_disclosed.
  - URLs: https://help.salesforce.com/s/articleView?id=ind.comms_t_order_management_process_flow_229620.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_order_management_integration_in_industries_cpq.htm&language=en_US&type=5
  - Limit: This substantiates product-specific order-status notification mechanics and payload/state aspects. The located direction is between order management and the originating/CPQ system over Apex or REST, not external-customer message-topic event push; no common customer event contract is established. The evidence is specific to Salesforce Industries Communications Cloud, Industries CPQ or Industries Order Management and does not establish a suite-wide or cross-vendor contract.
- **Netcracker** (`NCK-OM-001`), `capability_only`, independent contribution 1. Netcracker Intelligent Sales Automation describes order orchestration and tracking, while the CPQ whitepaper describes centralized Order Status Monitoring and reporting/dashboards for CPQ users and/or customers.
  - Source: Netcracker Intelligent Sales Automation; Netcracker Configure-Price-Quote Solution Whitepaper. Publication/update: date_not_disclosed; 2021-03-04 (PDF metadata).
  - URLs: https://www.netcracker.com/portfolio/solutions/monetization-and-customer-experience/intelligent-sales-automation.html; https://www.netcracker.com/assets/portfolio/solutions/intelligent-sales-automation/netcracker_cpq-whitepaper.pdf
  - Limit: Tracking, monitoring and dashboards are adjacent capability evidence only. No located source establishes customer order-progress notifications over a message topic, event-push delivery semantics or a common event schema; capability absence is not inferred. The evidence is product-specific and does not establish a Netcracker-wide or cross-vendor contract.

## Coverage and next step

The living register changes only these six rows from `not_reviewed` to `reviewed_tranche_3`. Coverage becomes **130 reviewed / 497 unreviewed / 390 vendor-source rows**. Register status counts become 29 pilot / 43 T1 / 46 T2 / 12 T3 / 497 unreviewed. T3 becomes **29/51 reviewed with 22 remaining**; telecom BSS is 13/28 and telecom OSS is 16/23. The next batch is another T3 telecom OSS & BSS batch, not a new tranche.

Issue #12 remains the controlling owner-governed admission decision and issue #16 tracks this review workstream. Reviewed status does not mean evidence complete, boundary suitable or approved.
