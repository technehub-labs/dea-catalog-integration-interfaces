# CR-024 record-population reconciliation

## Scope and authority

This is a derived assessment register, not a new catalogue authority and not an approval decision.

- Interface population baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`.
- Record authority: `entities/v1-alpha/interfaces/**/interface.yaml`.
- Relationship authority: `relationships/v1-alpha/relationships.yaml`.
- Binding-resolution authority: `docs/is-semantic-architecture/target-id-snapshots.yaml`.
- ISS source pin: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`.
- ISC source pin: `1530a667a9eace490fa3344d9afa32fabfb93e64`.

The CSV contains one row for each of the 627 interface records and its corresponding `dea:exposes` assertion.

## Reconciliation results

| Check | Result |
|---|---:|
| Interface record paths in baseline | 627 |
| Exposure assertions | 627 |
| Unique exposure targets | 627 |
| Service-originating assertions | 624 |
| Component-originating assertions | 3 |
| Targets without a matching interface record path | 0 |
| Duplicate exposure targets | 0 |
| Exposing source IDs unresolved in pinned snapshots | 0 |
| Exposing source paths absent from pinned snapshots | 0 |

The three component-bound records were additionally read directly at the baseline revision. Their `component_binding.component_id` values match the corresponding exposure-registry source IDs, and each has `governance.approval_status: proposed`.

## Approval and evidence interpretation

The baseline population assessment found all 627 interface records at:

- `lifecycle_status: active`;
- `governance.approval_status: proposed`.

Consequently, none is eligible for a new normative consumer reference under the owner-confirmed conjunctive admission rule. The register records `retain_proposed` for every row and makes no source-record changes.

The `vendor_evidence_structural_check` column is deliberately conservative. The catalogue's Gate 7 checks the presence of the required evidence fields and at least three distinct vendor-system names; that is not independent verification that the cited sources are authoritative, current, materially different implementations, or evidence of the exact interface boundary.

The `upstream_lifecycle_status` and `upstream_approval_status` columns are `not_assessed`. This tranche reconciles the complete interface-to-exposer mapping and pinned source resolution; it does not claim to have inspected every upstream source record's governance content. That is a subsequent evidence-review task.

## Disposition

No approval state or lifecycle state is changed. Do not infer approval from `active` lifecycle, `bound` binding, `active` relationship validity, source-record existence, or a resolvable snapshot reference.

The register is reproducible from the pinned record tree, relationship registry and target snapshots. Rebuild it whenever any of those source revisions changes, and retain the exact pins in any subsequent decision record.


## Upstream source assessment automation

The catalogue validation workflow now checks out the exact ISS and ISC revisions recorded above and runs `scripts/build_cr024_upstream_source_assessment.py`. The generated CSV and JSON summary are retained as the `cr-024-upstream-source-assessment` workflow artifact.

For each of the 627 interface rows, the assessment extracts the bound upstream record's source-native lifecycle/status, approval field when present, service contract status where applicable, declared owner/steward, vendor-reference counts and evidence-text presence. It also verifies that each service-bound interface ID is declared by the source service's `exposed_via` list. Missing source files or missing service exposure declarations fail the assessment.

The report intentionally does not translate ISC `status` into ISS `lifecycle_status`, and it does not treat an absent source approval field as approval. It does not independently verify vendor sources, operational ownership, or whether the vendor references substantiate the precise interface boundary. Those remain substantive review activities and are not satisfied by this automated extraction.


### Documented legacy-anchor exception

The automated source check distinguishes ordinary service exposure declarations from a narrowly scoped legacy-anchor case. At the pinned baseline, `dea:integration-interface-identity-api` is marked as a legacy anchor, is bound to `dea:information-system-service-identity-service`, and has a matching active `dea:exposes` assertion in the pinned Integration Interface relationship registry. The ISS record's own `exposed_via` list does not repeat that anchor. The report records this as `legacy_anchor_registry_only`, not as an ordinary source declaration and not as a new approval. Any other missing service declaration remains a CI failure. This exception preserves the existing legacy anchor while making the source/registry asymmetry visible for governance review.


## Independent evidence-review pilots

The following registers are reviewer assessments against the immutable baseline above. They do not amend catalogue records or grant admission.

| Pilot | Interfaces | Evidence registers |
|---|---:|---|
| BIN and account-range resolution | 1 | `vendor-source-evidence-pilot.csv`, `interface-boundary-assessment-pilot.csv` |
| Identity and employee experience | 2 | `vendor-source-evidence-cross-domain-pilot.csv`, `interface-boundary-assessment-cross-domain-pilot.csv` |
| Audit events and stream processing | 2 | `vendor-source-evidence-event-stream-pilot.csv`, `interface-boundary-assessment-event-stream-pilot.csv`, `event-stream-pilot-findings.md` |
| Card payment transaction authorization | 1 | `vendor-source-evidence-transaction-authorization-pilot.csv`, `interface-boundary-assessment-transaction-authorization-pilot.csv`, `transaction-authorization-pilot-findings.md` |
| 3DS challenge routing | 1 | `vendor-source-evidence-3ds-challenge-routing-pilot.csv`, `interface-boundary-assessment-3ds-challenge-routing-pilot.csv`, `3ds-challenge-routing-pilot-findings.md` |
| Agent Orchestrator internal interface | 1 | `vendor-source-evidence-agent-orchestrator-pilot.csv`, `interface-boundary-assessment-agent-orchestrator-pilot.csv`, `agent-orchestrator-pilot-findings.md` |
| Claim Adjudication Decision | 1 | `vendor-source-evidence-claim-adjudication-decision-pilot.csv`, `interface-boundary-assessment-claim-adjudication-decision-pilot.csv`, `claim-adjudication-decision-pilot-findings.md` |
| Usage Record Collection | 1 | `vendor-source-evidence-usage-record-collection-pilot.csv`, `interface-boundary-assessment-usage-record-collection-pilot.csv`, `usage-record-collection-pilot-findings.md` |
| Alarm Collection | 1 | `vendor-source-evidence-alarm-collection-pilot.csv`, `interface-boundary-assessment-alarm-collection-pilot.csv`, `alarm-collection-pilot-findings.md` |
| Alarm Correlation | 1 | `vendor-source-evidence-alarm-correlation-pilot.csv`, `interface-boundary-assessment-alarm-correlation-pilot.csv`, `alarm-correlation-pilot-findings.md` |
| Trouble Ticketing | 1 | `vendor-source-evidence-trouble-ticketing-pilot.csv`, `interface-boundary-assessment-trouble-ticketing-pilot.csv`, `trouble-ticketing-pilot-findings.md` |
| Customer Impact Notification | 1 | `vendor-source-evidence-customer-impact-notification-pilot.csv`, `interface-boundary-assessment-customer-impact-notification-pilot.csv`, `customer-impact-notification-pilot-findings.md` |
| Field Dispatch | 1 | `vendor-source-evidence-field-dispatch-pilot.csv`, `interface-boundary-assessment-field-dispatch-pilot.csv`, `field-dispatch-pilot-findings.md` |
| SLA Assurance | 1 | `vendor-source-evidence-sla-assurance-pilot.csv`, `interface-boundary-assessment-sla-assurance-pilot.csv`, `sla-assurance-pilot-findings.md` |

The event-stream pilot also extends the publisher-authority vocabulary with `project_maintainer`, so Apache Kafka project documentation is not misclassified as commercial-vendor documentation.

See `coverage-status.md` for the consolidated reviewed/unreviewed population and current exceptions. Recommendations remain separate from owner decisions; issue #12 is the controlling admission decision record.


### Financial message acknowledgement

The Message Acknowledgement Interface pilot reviews SWIFT FIN, ACI Financial Messaging and Finastra Global PAYplus. It distinguishes network-level FIN receipt/validation ACK/NAK from application-level feeder persistence/status responses. The public ACI product overview does not establish an ACK/NACK technical contract. See `vendor-source-evidence-message-acknowledgement-pilot.csv`, `interface-boundary-assessment-message-acknowledgement-pilot.csv` and `message-acknowledgement-pilot-findings.md`. The recommendation is to remediate the boundary definition and obtain further ACI/Finastra evidence; no owner decision or catalogue admission is implied.

### Card payment transaction authorization

The Transaction Authorization Interface pilot reviews Visa and Mastercard network authorization and their separately documented issuer risk-scoring capabilities. It finds that the three external-reference rows represent only two independent publishers, and that the evidence does not establish one substitutable REST API contract. The recommendation is `remediate_boundary_definition`; no owner decision or catalogue admission is implied. See `vendor-source-evidence-transaction-authorization-pilot.csv`, `interface-boundary-assessment-transaction-authorization-pilot.csv` and `transaction-authorization-pilot-findings.md`.


### 3DS challenge routing

The 3DS Challenge Routing Interface pilot reviews Stripe, PayPal and Adyen. All three support EMV 3DS challenge handling, but their payment and authentication APIs use different state, action, redirect and client-SDK models. EMVCo supplies the common protocol, not a common PSP REST contract. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-3ds-challenge-routing-pilot.csv`, `interface-boundary-assessment-3ds-challenge-routing-pilot.csv` and `3ds-challenge-routing-pilot-findings.md`. No owner decision or catalogue admission is implied.


### Agent Orchestrator internal interface

The Agent Orchestrator pilot reviews AWS Bedrock Agents, Google Vertex AI Agent Engine and Microsoft AI Foundry Agent Service against the component-bound legacy anchor. The pinned ISC relationship confirms that the Agent Orchestrator exposes the interface, but the component record does not define an RPC contract. The vendor products expose distinct managed-agent invocation, resource/session and protocol surfaces; AWS Bedrock Agents is now labelled Classic and is no longer open to new customers, while Google has renamed Agent Engine to Agent Runtime. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-agent-orchestrator-pilot.csv`, `interface-boundary-assessment-agent-orchestrator-pilot.csv` and `agent-orchestrator-pilot-findings.md`. No catalogue record or approval/lifecycle state was changed.


### Claim Adjudication Decision

The Claim Adjudication Decision pilot reviews Guidewire ClaimCenter, Duck Creek Claims and Sapiens ClaimsPro against the bound published ISS contract and active `rel:if-0011-exposes` assertion. The vendors substantiate broad claims adjudication and workflow capability, but the public evidence does not establish a common REST decision operation, outcome schema or authority model. Guidewire provides the strongest operation-level public API evidence; Duck Creek and Sapiens public material remains product/integration-level. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-claim-adjudication-decision-pilot.csv`, `interface-boundary-assessment-claim-adjudication-decision-pilot.csv` and `claim-adjudication-decision-pilot-findings.md`. No catalogue record or approval/lifecycle state was changed.


### Usage Record Collection

The Usage Record Collection pilot reviews Amdocs BSS Suite, DigitalRoute MediationZone and MATRIXX against the bound published ISS contract and active `rel:if-0548-exposes` assertion. DigitalRoute provides the clearest public usage collection and mediation evidence; MATRIXX documents post-event usage ingestion and real-time charging; Amdocs supports BSS charging and usage processing at suite level, with older material and no current event-stream API contract. None of the sources establishes the declared interface's event schema, transport, ordering, replay, acknowledgement or delivery semantics, nor that all three products implement one substitutable event-stream boundary. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-usage-record-collection-pilot.csv`, `interface-boundary-assessment-usage-record-collection-pilot.csv` and `usage-record-collection-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Alarm Collection

The Alarm Collection pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the bound published ISS contract and active `rel:if-0571-exposes` assertion. Nokia provides the clearest public northbound protocol evidence (SOAP/XML with MTOSI, plus optional SNMP traps and real-time or batch dispatch); Ericsson documents alarm collection through network nodes or ENM and a heterogeneous alarm-interface landscape; Huawei documents multi-vendor EMS alarm management but not the technical protocol. These sources substantiate broad alarm-management capability, not one common event-stream contract. The records also leave the direction ambiguous between southbound NE/EMS collection and northbound normalized alarm delivery to internal OSS consumers. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-alarm-collection-pilot.csv`, `interface-boundary-assessment-alarm-collection-pilot.csv` and `alarm-collection-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Alarm Correlation

The Alarm Correlation pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the bound published ISS contract and active `rel:if-0572-exposes` assertion. Nokia provides the clearest public evidence of REST/RESTCONF fault-management APIs and alarm-correlation rules, although exact endpoints are installation-specific. Ericsson supports near-real-time multivendor event/metric correlation and incident/root-cause analysis; Huawei supports root/correlative alarm rules and open-API integration. The sources substantiate correlation capability but do not establish common API operations, request/response schemas, incident identity or decision semantics. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-alarm-correlation-pilot.csv`, `interface-boundary-assessment-alarm-correlation-pilot.csv` and `alarm-correlation-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Trouble Ticketing

The Trouble Ticketing pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the bound published ISS contract and active `rel:if-0576-exposes` assertion. Ericsson documents ticket lifecycle and a REST-based resolution recommender/feedback interface, not a canonical ticket resource API. Nokia documents generic OSS REST and fault-management APIs, but the reviewed material does not substantiate a trouble-ticket entity or lifecycle endpoint. Huawei documents automatic ticket creation and ticket-driven fault-resolution workflows, but not a public API contract. The evidence supports the operational capability, not one shared REST ticket-management API or lifecycle model. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-trouble-ticketing-pilot.csv`, `interface-boundary-assessment-trouble-ticketing-pilot.csv` and `trouble-ticketing-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Customer Impact Notification

The Customer Impact Notification pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the bound published ISS contract and active `rel:if-0573-exposes` assertion. Ericsson supports subscriber-impact analytics and prioritized provider/service-provider notifications; Nokia documents event/alarm notifications to OSS clients; Huawei supports customer-facing corrective actions through a self-care application. These are adjacent but different recipient classes and notification purposes. The sources do not establish a common external-customer message-topic/event-push contract, customer targeting model, consent/preferences or delivery semantics. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-customer-impact-notification-pilot.csv`, `interface-boundary-assessment-customer-impact-notification-pilot.csv` and `customer-impact-notification-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Field Dispatch

The Field Dispatch pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the bound published ISS contract and active `rel:if-0574-exposes` assertion. All three sources substantiate telecom field-operations or workforce-dispatch capability: Ericsson field operations and work-order optimisation; Nokia pre/post-dispatch workforce management and smart dispatching; Huawei task, engineer, site and vehicle management. None of the reviewed first-party sources establishes a common REST API, dispatch operations, work-item schema, resource model or assignment lifecycle. The catalogue's claim that the substitutability test passes is therefore not independently substantiated at the technical boundary level. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-field-dispatch-pilot.csv`, `interface-boundary-assessment-field-dispatch-pilot.csv` and `field-dispatch-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### SLA Assurance

The SLA Assurance pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the bound published ISS contract and active `rel:if-0575-exposes` assertion. Ericsson documents SLA-driven assurance, KPI correlation and API exposure at architecture level; Nokia documents continuous SLA compliance and service-level tests, with REST/RESTCONF OSS APIs but its Service Assurance Agent results exposed through SNMP tables; Huawei documents per-service SLA measurement, exception location, telemetry and northbound API integration. These sources establish SLA assurance capability and partial API integration evidence, but do not establish a common SLA assurance REST resource model, operations, SLO/SLI schema or breach-query contract for internal analysts. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-sla-assurance-pilot.csv`, `interface-boundary-assessment-sla-assurance-pilot.csv` and `sla-assurance-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Capacity Reporting

The Capacity Reporting Interface pilot reviews Ericsson OSS & Network Management, Nokia and Netcracker against the bound published ISS contract and active `rel:if-0577-exposes` assertion. Ericsson Network IQ Statistics documents multi-vendor performance statistics, historical capacity-utilization trends, standard/custom reports and file-based data transfer; Nokia NSP documents utilization reports and export/distribution; Netcracker documents active resource inventory and capacity capabilities. The sources substantiate adjacent capacity analytics and reporting capabilities but do not establish one common regional batch file-transfer contract, report schema, regional aggregation model or delivery semantics. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-capacity-reporting-pilot.csv`, `interface-boundary-assessment-capacity-reporting-pilot.csv` and `capacity-reporting-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Impact Analysis

The Impact Analysis Interface pilot reviews Ericsson OSS & Network Management, Nokia and Netcracker against the bound published Impact Analysis Service contract and active `rel:if-0578-exposes` assertion. Nokia NSP CPAM directly documents impact analysis for services, IP paths and LSPs under failure, configuration and reroute scenarios. Ericsson Expert Analytics supports subscriber-impacting event analysis and topology dependency reasoning. Netcracker describes service-level impact analysis in cross-domain service assurance/orchestration, supported by inventory and topology. The sources corroborate the broad capability but do not establish a common standalone REST request-response operation, request/response schema or affected-service result model. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-impact-analysis-pilot.csv`, `interface-boundary-assessment-impact-analysis-pilot.csv` and `impact-analysis-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Inventory Synchronization

The Inventory Synchronization Interface pilot reviews Ericsson Adaptive Inventory, Nokia NSP and Netcracker Active Resource Inventory against the pinned Inventory Synchronization Service contract and active `rel:if-0579-exposes` assertion. All three vendors substantiate network discovery, reconciliation or inventory synchronization. However, their public materials primarily describe adapter-based, near-real-time or dynamic protocol-mediated synchronization, not a common batch file-transfer boundary. The declared `file-transfer` / `batch` interface therefore requires boundary remediation: either define a real file-exchange contract or have the accountable owner reconsider the interaction pattern and interface kind through a separate catalogue change. See `vendor-source-evidence-inventory-synchronization-pilot.csv`, `interface-boundary-assessment-inventory-synchronization-pilot.csv` and `inventory-synchronization-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Resource Inventory

The Resource Inventory Interface pilot reviews Ericsson Adaptive Inventory, Nokia NSP and Netcracker Active Resource Inventory against the pinned Resource Inventory Service contract and active `rel:if-0580-exposes` assertion. All three vendors substantiate network resource inventory and topology capabilities. Ericsson explicitly describes standards-based REST APIs; Nokia documents RESTCONF access to network-element inventory; Netcracker describes federated multi-layer resource inventory and dynamic discovery/integration. This corroborates the service capability and broad API-access pattern, but not a common canonical REST contract, resource model, operations or semantics. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-resource-inventory-pilot.csv`, `interface-boundary-assessment-resource-inventory-pilot.csv` and `resource-inventory-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Resource Lifecycle

The Resource Lifecycle Interface pilot reviews Ericsson Adaptive Inventory, Nokia NSP and Netcracker against the pinned Resource Lifecycle Service contract and active `rel:if-0581-exposes` assertion. Ericsson directly documents lifecycle management for physical, logical and virtual inventory resources and standards-based REST APIs. Nokia documents service and service-tunnel lifecycle states with programmable API access, while Netcracker documents lifecycle orchestration for services and VNFs/CNFs supported by Active Resource Inventory. These capabilities concern different managed subjects and do not establish a common resource lifecycle REST contract, state vocabulary, transition graph or authority model. The recommendation is `remediate_boundary_definition`; see `vendor-source-evidence-resource-lifecycle-pilot.csv`, `interface-boundary-assessment-resource-lifecycle-pilot.csv` and `resource-lifecycle-pilot-findings.md`. No source catalogue record or approval/lifecycle state was changed.


### Topology Discovery & Modeling

The Topology Discovery & Modeling Interface pilot reviews Ericsson Adaptive Inventory, Nokia NSP and Netcracker against the pinned Topology Discovery & Modeling Service contract and active `rel:if-0582-exposes` assertion. All three vendors corroborate topology discovery and modelling, but their documented mechanisms are adapter-based near-real-time discovery/reconciliation, database-backed topology synchronization and REST operations, or protocol-driven real-time discovery. Nokia also documents CSV export of inventory object lists, which is not evidence of a complete topology batch-exchange contract. The declared `file-transfer` / `batch` boundary therefore remains unsubstantiated as a common vendor contract. Recommendation: `remediate_boundary_definition`. See `vendor-source-evidence-topology-discovery-modeling-pilot.csv`, `interface-boundary-assessment-topology-discovery-modeling-pilot.csv` and `topology-discovery-modeling-pilot-findings.md`. No source catalogue record or lifecycle/approval/relationship was changed.


### Chargeback & Representment

The Chargeback & Representment Interface pilot reviews Visa and Mastercard evidence against the pinned service contract and active rel:if-0004-exposes assertion. Visa documents an acquirer-mediated representment process and related Visa Direct transaction message types; Mastercard documents its rules-based dispute lifecycle and Mastercom platform. The composite Card Networks reference duplicates Visa and Mastercard and does not represent a third independent publisher. The sources do not establish one common REST case-management contract, participant direction or evidence/document lifecycle. Recommendation: remediate_boundary_definition. See vendor-source-evidence-chargeback-representment-pilot.csv, interface-boundary-assessment-chargeback-representment-pilot.csv and chargeback-representment-pilot-findings.md. No source catalogue record or lifecycle/approval/relationship was changed.


### Network Quality Analytics

The Network Quality Analytics Interface pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the pinned Network Quality Analytics Service contract and active `rel:if-0583-exposes` assertion. All three vendors substantiate network performance and quality analytics, including KPI monitoring, trend analysis and reporting. Nokia documents RESTCONF telemetry collection/aggregation APIs; Ericsson documents performance queries and reporting with ASCII/XML/ASN.1 data interfaces and file/element-manager transfer; Huawei describes performance-management integration and KPI analysis but no current public REST contract. These are distinct product surfaces and do not establish a common analyst-facing REST query/report contract. Recommendation: `remediate_boundary_definition`. See `vendor-source-evidence-network-quality-analytics-pilot.csv`, `interface-boundary-assessment-network-quality-analytics-pilot.csv` and `network-quality-analytics-pilot-findings.md`. No source catalogue record or lifecycle/approval/relationship was changed.


### Performance Aggregation & Reporting

The Performance Aggregation & Reporting Interface pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the pinned published ISS contract and active `rel:if-0584-exposes` assertion. All three corroborate performance aggregation/reporting. Ericsson documents KPI reports and file-mediated data interfaces; Nokia documents hourly/daily/monthly aggregation, scheduled/rerunnable reports and export formats; Huawei documents automatic/manual report generation and distribution through the U2000 product family, whose current support status is not established by the reviewed page. The evidence does not establish a common interoperable batch file-transfer contract, shared report schema or delivery/reconciliation semantics. Recommendation: `remediate_boundary_definition`. See `vendor-source-evidence-performance-aggregation-reporting-pilot.csv`, `interface-boundary-assessment-performance-aggregation-reporting-pilot.csv` and `performance-aggregation-reporting-pilot-findings.md`. No source catalogue record or lifecycle/approval/relationship was changed.


### Clearing File Exchange

The Clearing File Exchange pilot reviews Visa and Mastercard against the pinned published ISS offering and active `rel:if-0005-exposes` assertion. Visa documents the TC 33.A capture-file structure and validation controls; Mastercard documents GCMS/IPM clearing formats and logical/physical file structures. The formats are network-specific and do not establish a common vendor-neutral file schema or transfer protocol. The service offering spans multiple directions and file classes, but the interface does not specify sender/recipient roles, exact flows, transport, acknowledgements, rejects or settlement/reconciliation semantics. The composite Card Networks reference duplicates Visa and Mastercard and does not represent a third independent publisher. Recommendation: `remediate_boundary_definition`; Mastercard technical currency and participant transport arrangements require confirmation through its authoritative channel. See `vendor-source-evidence-clearing-file-exchange-pilot.csv`, `interface-boundary-assessment-clearing-file-exchange-pilot.csv` and `clearing-file-exchange-pilot-findings.md`. No source catalogue record or lifecycle/approval/relationship was changed.


### Performance Counter Collection

The Performance Counter Collection Interface pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the pinned published ISS contract and active `rel:if-0585-exposes` assertion. All three corroborate network performance-counter collection. Nokia documents gNMI/gRPC telemetry subscriptions and Kafka-based subscriber notification; Ericsson documents PM counters and time-series use at configured granularity; Huawei eSight documents periodic NE reporting and database-backed performance data. The evidence does not establish a common vendor-neutral event-stream contract, and the current service contract does not distinguish network-element-to-OSS collection from OSS-to-internal-consumer publication. Recommendation: `remediate_boundary_definition`. See `vendor-source-evidence-performance-counter-collection-pilot.csv`, `interface-boundary-assessment-performance-counter-collection-pilot.csv` and `performance-counter-collection-pilot-findings.md`. No source catalogue record or lifecycle/approval/relationship was changed.


### Service KPI Dashboard

The Service KPI Dashboard Interface pilot reviews Ericsson OSS & Network Management, Nokia and Huawei against the pinned published ISS offering and active `rel:if-0586-exposes` assertion. All three corroborate KPI monitoring and reporting, but their documented product surfaces differ: Ericsson describes KPI retrieval and reporting; Nokia documents an operator-facing dashboard with service KPI drill-down and refresh behaviour; Huawei documents KPI dashboard presentation and RESTful northbound APIs for network performance monitoring. The reviewed evidence does not establish one shared REST API contract or clarify whether the interface returns KPI data, dashboard definitions or a hosted dashboard surface. Recommendation: `remediate_boundary_definition`. See `vendor-source-evidence-service-kpi-dashboard-pilot.csv`, `interface-boundary-assessment-service-kpi-dashboard-pilot.csv` and `service-kpi-dashboard-pilot-findings.md`. No source catalogue record or lifecycle/approval/relationship was changed.


## Tranche-based evidence review (from 2026-12-29)

The CR-024 independent evidence review now runs in 10 domain tranches covering all 627 records. See `tranche-plan.md` for the program, `tranche-register.csv` for per-record tranche assignment and review status, and `coverage-status.md` for consolidated coverage. The first batch under this program reviews the four remaining card-payment-network records (dispute case management, interchange & scheme fee calculation, network settlement obligation, settlement reconciliation); see `vendor-source-evidence-t1-card-payment-network.csv`, `interface-boundary-assessment-t1-card-payment-network.csv` and `t1-card-payment-network-findings.md`. Recommendations remain separate from owner decisions; no catalogue record or approval/lifecycle state was changed.


### Tranche 1 batch 2: payment-processing-platform (2026-12-29)

Six payment-processing-platform records reviewed (payment intent, refund, payment webhook, payment retry, transaction tax, payment fraud scoring); see `vendor-source-evidence-t1-payment-processing-batch2.csv`, `interface-boundary-assessment-t1-payment-processing-batch2.csv` and `t1-payment-processing-batch2-findings.md`. Findings include genuine three-vendor independence in this group, reference-identifier collisions across the class, a message-topic kind mismatch on payment webhook, a contradicted file-transfer/batch declaration on payment retry, and an unsupported PayPal tax-calculation claim. No catalogue record or approval/lifecycle state was changed.


### Tranche 1 batch 3: payment-processing-platform (2026-12-29)

Six further payment-processing-platform records reviewed (bank debit, card tokenization charge, payment reconciliation, payment reporting, checkout order, payment capture); see `vendor-source-evidence-t1-payment-processing-batch3.csv`, `interface-boundary-assessment-t1-payment-processing-batch3.csv` and `t1-payment-processing-batch3-findings.md`. Findings include a second unsupported PayPal capability claim (bank debit), the PMT-009 identifier collision spanning three reviewed records, and the closest match yet to a declared file-transfer/batch kind (PayPal SFTP reports). No catalogue record or approval/lifecycle state was changed.


### Tranche 1 batch 4: payment-processing-platform checkout-wallet (2026-12-29)

Six checkout-wallet records reviewed (express checkout, wallet, buyer risk assessment, dispute resolution, mass payout, platform ledger); see `vendor-source-evidence-t1-payment-processing-batch4.csv`, `interface-boundary-assessment-t1-payment-processing-batch4.csv` and `t1-payment-processing-batch4-findings.md`. Findings include the CHK-004 identifier collision across three records, repeated declared-kind mismatches (UI components vs REST, API batch vs file-transfer), strong dispute-API corroboration with a direction mismatch, and three distinct ledger models. No catalogue record or approval/lifecycle state was changed.

### Tranche 1 batch 5: payment-processing-platform platform token and subscription billing (2026-12-29)

Six further payment-processing-platform records reviewed (platform OAuth token, subscription billing agreement, connected account payout, dunning & retry, payment method vault, payout reconciliation); see `vendor-source-evidence-t1-payment-processing-batch5.csv`, `interface-boundary-assessment-t1-payment-processing-batch5.csv` and `t1-payment-processing-batch5-findings.md`. Findings include an Adyen authentication-model contradiction, an unsupported Zuora connected-account payout claim, the BIL-001 identifier collision across three records, and repeated file-transfer/batch declarations contradicted by API- or report-based evidence. No catalogue record or approval/lifecycle state was changed.

### Tranche 1 batch 6: payment-processing-platform reporting, analytics and subscription lifecycle (2026-12-29)

Four further payment-processing-platform records reviewed (reporting & reconciliation extract, subscription analytics, subscription billing cycle, subscription lifecycle); see `vendor-source-evidence-t1-payment-processing-batch6.csv`, `interface-boundary-assessment-t1-payment-processing-batch6.csv` and `t1-payment-processing-batch6-findings.md`. Findings include close vendor-level boundary matches for PayPal SFTP balance reconciliation and Stripe Metrics API, the BIL-001 collision now confirmed across three reviewed records, repeated external-customer/file-transfer mismatches, and strong subscription-lifecycle API corroboration without a common state model. Payment-processing-platform is now fully reviewed at 29/29. No catalogue record or approval/lifecycle state was changed.

### Tranche 1 batch 7: financial-messaging-network directory, processing, reporting and authorization (2026-12-29)

Six financial-messaging-network records reviewed (BIC directory, duplicate message detection, ISO 20022 message processing, message traffic reporting, messaging relationship authorization, MT customer credit transfer); see `vendor-source-evidence-t1-financial-messaging-batch7.csv`, `interface-boundary-assessment-t1-financial-messaging-batch7.csv` and `t1-financial-messaging-batch7-findings.md`. Findings include partial SWIFT BIC/RMA evidence, unsupported ACI/Finastra claims for several records, strong but channel-specific ISO 20022 corroboration, online/reporting evidence that does not match batch file transfer, and capability-only MT103 evidence. Six additional SWIFT technical pages/PDF editions blocked full automated retrieval and are explicitly recorded as unavailable contract evidence; no `exact_boundary` claim is verified. Financial-messaging-network is now 7/12 reviewed with five records remaining. No catalogue record or approval/lifecycle state was changed.

### Tranche 1 batch 8: financial-messaging-network governance, screening, validation and exceptions (2026-12-29)

Five remaining financial-messaging-network records reviewed (network governance reporting, sanctions screening, standards-level message validation, store-and-forward message, transaction monitoring exception); see `vendor-source-evidence-t1-financial-messaging-batch8.csv`, `interface-boundary-assessment-t1-financial-messaging-batch8.csv` and `t1-financial-messaging-batch8-findings.md`. Findings confirm the MSG-006 identifier collision across three reviewed records, capability-only governance/reporting evidence, partial sanctions/validation/monitoring corroboration without a common REST contract, and an explicit store-and-forward versus REST pattern conflict with unsupported Finastra evidence. Three additional SWIFT technical pages blocked full automated retrieval and are recorded as unavailable contract evidence; no `exact_boundary` claim is verified. Tranche 1 is complete at 49/49; T2 core banking is next. No catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 9: core-banking customer-deposit accounts (2026-12-29)

Six core-banking-system records reviewed (account opening, account statement generation, balance & interest enquiry, cheque clearing, dormancy & escheatment, end-of-day batch processing); see `vendor-source-evidence-t2-core-banking-batch9.csv`, `interface-boundary-assessment-t2-core-banking-batch9.csv` and `t2-core-banking-batch9-findings.md`. Temenos provides one narrow exact POST Create Account example; other evidence is partial, capability-only or unsupported and does not establish common contracts. Findings record the CDA-005 collision with Interest Accrual & Capitalization, generic FIS Core Banking product ambiguity, and Finastra Universal Banking ownership/reference currency following the 2026-06-19 acquisition announcement; no first-party completion notice was located. An identifier-only preflight also queued later T2 collisions without marking those records reviewed. T2 is 6/46; no catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 10: core-banking ledger, interest, reporting, transfers, teller and posting (2026-12-29)

Six core-banking-system records reviewed (general ledger interface, interest accrual & capitalization, regulatory reporting extraction, standing order & scheduled transfer, teller cash management, transaction posting); see `vendor-source-evidence-t2-core-banking-batch10.csv`, `interface-boundary-assessment-t2-core-banking-batch10.csv` and `t2-core-banking-batch10-findings.md`. No `exact_boundary` claim is verified. Findings confirm the CDA-005 collision across Account Statement Generation and Interest Accrual & Capitalization, file-versus-API boundary conflicts, and missing common regulatory-extract, teller cash-position/denomination and combined overdraft/posting contracts. Generic FIS product mapping and Finastra UB ownership/reference currency remain unresolved. The living Account Statement Generation and End-of-Day recommendations are updated without rewriting historical batch-9 CSVs. T2 is 12/46; no catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 11: core-banking deposits and payments (2026-12-29)

Six core-banking-system records reviewed (account charges & fees, account mandate & signatory, bulk payment file, certificate of deposit, deposit account origination, deposit interest rate administration); see `vendor-source-evidence-t2-core-banking-batch11.csv`, `interface-boundary-assessment-t2-core-banking-batch11.csv` and `t2-core-banking-batch11-findings.md`. Findings confirm the DPM-003 collision across four service offerings, with Deposit Regulatory Reporting still unreviewed and queued for batch 12. Temenos provides one narrow exact POST Create Account documentary example; other evidence is partial, capability-only or unsupported. Bulk-file evidence has consumer-direction and product/version mapping gaps, mandate evidence is narrower than declared, and five ACI claims are unsupported. T2 is 18/46; no catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 12: core-banking regulatory reporting, payment orders and lending servicing (2026-12-29)

Six core-banking-system records reviewed (deposit regulatory reporting, payment order & fund transfer, arrears & collection, collateral registration & valuation, credit limit & exposure checking, early settlement & restructuring); see `vendor-source-evidence-t2-core-banking-batch12.csv`, `interface-boundary-assessment-t2-core-banking-batch12.csv` and `t2-core-banking-batch12-findings.md`. Findings complete the DPM-003 collision assessment across four reviewed records and identify a new LEN-001 collision across Arrears & Collection and two still-unreviewed lending records (Loan Disbursement, Loan Origination & Decision). No `exact_boundary` claim is verified: evidence is partial, capability-only or unsupported, with regime-specific regulatory reporting, dated Oracle REST evidence, read-only delinquency retrieval, US-specific collateral creation, limit administration rather than exposure checking, and out-of-domain FIS collateral/risk-limit material. Deposits-payments is now fully reviewed at 8/8 and T2 is 24/46; no catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 13: core-banking loan lifecycle and interbank credit transfer (2026-12-30)

Six core-banking-system records reviewed (loan disbursement, loan origination decision, loan repayment schedule, loan accrual & recalculation, external credit scoring integration, interbank credit transfer); see `vendor-source-evidence-t2-core-banking-batch13.csv`, `interface-boundary-assessment-t2-core-banking-batch13.csv` and `t2-core-banking-batch13-findings.md`. Findings complete the LEN-001 collision assessment across three reviewed records and identify a separate PAY-003 collision among three still-unreviewed payments records queued for batch 14. No `exact_boundary` claim is verified: Temenos provides partial disbursement, schedule and MT SWIFT evidence; Finastra provides partial origination, schedule, accrual and credit-bureau evidence; FIS evidence is mixed partial/capability-only; Temenos external scoring and ACI interbank origination are unsupported. Lending is complete at 9/9 and T2 is 30/46; no catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 14: core-banking payments and financial messaging (2026-12-30)

Six core-banking-system records reviewed (intraday liquidity monitoring, ISO 20022 payment origination, payment sanctions screening, KYC screening, nostro/vostro reconciliation, secure financial message routing); see `vendor-source-evidence-t2-core-banking-batch14.csv`, `interface-boundary-assessment-t2-core-banking-batch14.csv` and `t2-core-banking-batch14-findings.md`. The 18 vendor rows comprise 11 partial, 5 capability-only and 2 unsupported assessments; no `exact_boundary` claim is verified. Findings complete the PAY-003 collision assessment across three reviewed records and identify a separate TRF-003 collision among three still-unreviewed trade-finance records queued for the next batch. Real-time liquidity, ISO-native payment, screening, reconciliation and routing capabilities do not establish the declared common contracts. Finastra product/reference-currency mapping and ACI Universal Payments product mapping remain unresolved. Payments-financial-messaging is 7/8 and T2 is 36/46; no catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 15: core-banking SEPA/ACH and trade finance/treasury (2026-12-30)

Six core-banking-system records reviewed (SEPA & ACH payment file, FX deal capture, guarantee & avalisation, treasury position & risk reporting, bill collection, counterparty limit enforcement); see `vendor-source-evidence-t2-core-banking-batch15.csv`, `interface-boundary-assessment-t2-core-banking-batch15.csv` and `t2-core-banking-batch15-findings.md`. The 18 vendor rows comprise 12 partial, 4 capability-only and 2 unsupported assessments; no `exact_boundary` claim is verified. Findings complete the TRF-003 collision assessment across three reviewed records and confirm PAY-001, TRF-002 and TRF-006 are unique in the all-46 preflight. Payment-order APIs, dealing-room upload, guarantee APIs, position/reporting capabilities, outward-collection batches and limit administration do not establish the declared common contracts. Finastra and ACI product mapping and FIS generic Core Banking mapping remain unresolved. Payments-financial-messaging is complete at 8/8, trade-finance-treasury is 5/9 and T2 is 42/46; no catalogue record or approval/lifecycle state was changed.

### Tranche 2 batch 16: final core-banking trade finance and treasury records (2026-12-30)

Four core-banking-system records reviewed (FX netting & settlement, letter of credit issuance, money market placement, treasury end-of-period batch); see `vendor-source-evidence-t2-core-banking-batch16.csv`, `interface-boundary-assessment-t2-core-banking-batch16.csv` and `t2-core-banking-batch16-findings.md`. The 12 vendor rows comprise 8 partial and 4 capability-only assessments; no `exact_boundary` claim is verified. FX-netting, import-LC, money-market and EOD/EOM capabilities do not establish the declared common file or REST contracts. FIS product mapping and Temenos BCES/Data Hub mapping remain explicit limitations. All 12 target identifiers are unique in the all-46 preflight. Coverage becomes 118 reviewed / 509 unreviewed / 354 vendor rows; T2 is complete at 46/46, trade-finance-treasury at 9/9 and payments-financial-messaging at 8/8. T3 is next; no catalogue record or approval/lifecycle state was changed.

### Supplementary pilot: Settlement Reconciliation (2026-12-30)

This supplementary pilot revisits the Settlement Reconciliation interface (`dea:integration-interface-card-payment-network-authorization-clearing-settlement-settlement-reconciliation`) already reviewed in the Tranche 1 card-payment-network batch (`t1-card-payment-network-findings.md`). It located Visa first-party developer documentation (VisaNet Connect - Acceptance, Get Settlement API, product terms) that was not publicly located during the T1 review, plus Mastercard Switching Services and Pay by Account EOS specifications. Visa documents daily settlement reports to acquiring banks and a settlement-position API with interim/final position semantics. Mastercard distinguishes GCMS clearing from SAM settlement, with net-position advisements and funds transfer; its Pay by Account EOS file is a product-specific reconciliation output. The evidence supports the broad reconciliation capability but not one common batch file-transfer contract or a clearly identified internal analyst interface. The composite Card Networks reference duplicates Visa and Mastercard and does not represent a third publisher. Recommendation: `remediate_boundary_definition`. See `vendor-source-evidence-settlement-reconciliation-pilot.csv`, `interface-boundary-assessment-settlement-reconciliation-pilot.csv` and `settlement-reconciliation-pilot-findings.md`. No source catalogue record or lifecycle/approval/relationship was changed.

### Tranche 3 batch 17: telecom BSS mediation/charging and fulfillment orchestration (2026-12-30)

Six telecom-business-support-system-bss records reviewed (format transformation, mediation assurance, mediation routing, partner settlement, usage correlation & deduplication, fulfillment orchestration); see `vendor-source-evidence-t3-telecom-oss-bss-batch17.csv`, `interface-boundary-assessment-t3-telecom-oss-bss-batch17.csv` and `t3-telecom-oss-bss-batch17-findings.md`. The 18 vendor rows comprise 13 partial and 5 capability-only assessments; no `exact_boundary` or unsupported claim is recorded. DigitalRoute provides the strongest mediation evidence and Salesforce documents product-specific POST/JSON callouts, HTTP handling and retries, but none of the six declared common contracts is established.

Amdocs announced on 2026-02-03 that it completed the Matrixx acquisition on 2025-12-23. The five mediation records therefore have two independent legal publishers, not three, and Matrixx rows contribute zero. The earlier Usage Record Collection pilot's separate Amdocs/Matrixx publisher treatment is flagged as a correction candidate without rewriting that historical pilot. AMB/DRZ/MXX-MC-001 are shared by Usage Record Collection, Mediation Assurance and Partner Settlement; the other 12 batch-17 identifiers are unique to their intended records in the all-51 T3 preflight. DigitalRoute documentation reads were unusable, so only labeled first-party search excerpts are used where stated; unavailable legacy Matrixx pages and the Netcracker 404 are not evidence of absence. Coverage becomes 124 reviewed / 503 unreviewed / 372 vendor rows; T3 is 23/51 with 28 remaining, BSS 7/28 and OSS 16/23. The next batch is another T3 batch; no catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 3 batch 18: telecom BSS order management and orchestration (2026-12-30)

Six telecom-business-support-system-bss records reviewed (order capture, order decomposition, order fallout management, order milestone tracking, order SLA, order status notification); see `vendor-source-evidence-t3-telecom-oss-bss-batch18.csv`, `interface-boundary-assessment-t3-telecom-oss-bss-batch18.csv` and `t3-telecom-oss-bss-batch18-findings.md`. The 18 vendor rows comprise 13 partial and 5 capability-only assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from full first-party reads. Amdocs SVO/OSO/DigitalONE evidence is explicitly qualified against the generic Amdocs BSS Suite reference. Salesforce ODIN documents product-specific Apex/REST notification integration with external order management, not external-customer message-topic delivery. No declared common contract is established.

AMB/SCC/NCK-OM-001 are each shared by Order Capture, Order SLA, Order Status Notification and the still-unreviewed Quote-to-Order record. The other nine distinct batch-18 identifiers are unique to their intended records; the batch has 18 rows but 12 unique identifiers. Three unusable Salesforce direct reads and one Netcracker 404 are recorded without inferring absence. A separate Salesforce Order Management platform-events page concerns a different product and is not mapped to Communications Cloud. Prior Amdocs/Matrixx and MC-001 caveats remain unchanged. Coverage becomes 130 reviewed / 497 unreviewed / 390 vendor rows; T3 is 29/51 with 22 remaining, BSS 13/28 and OSS 16/23. The next batch is another T3 batch; no catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 3 batch 19: quote-to-order and product/offer catalog management (2026-12-30)

Six telecom-business-support-system-bss records reviewed (quote-to-order, catalog publication, catalog search, offer composition, pricing setup, product catalog); see `vendor-source-evidence-t3-telecom-oss-bss-batch19.csv`, `interface-boundary-assessment-t3-telecom-oss-bss-batch19.csv` and `t3-telecom-oss-bss-batch19-findings.md`. The 18 vendor rows comprise 16 partial and 2 capability-only assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from full first-party reads. Oracle PDC/Launch documentation provides explicit TMF 620 REST and initiative-publishing evidence, but it does not prove the declared Catalog Publication file-transfer batch boundary or a cross-vendor common contract. Product-specific Amdocs, Salesforce, Netcracker and Oracle evidence remains qualified against the declared system references.

AMB/SCC/NCK-OM-001 are shared by Order Capture, Order SLA, Order Status Notification and Quote-to-Order, now reviewed across batches 18-19. AMB/NCK/OCO-PC-002 are shared by Catalog Search, Offer Composition and Pricing Setup. PC-001 and PC-004 identifiers are unique to their intended records; batch 19 has 18 rows but 12 unique identifiers. Eight unavailable/unusable reads and five truncated, secondary or general reads are excluded from claim support without inferring capability absence. Prior Amdocs/Matrixx, MC-001 and batch-18 caveats remain unchanged. Coverage becomes 136 reviewed / 491 unreviewed / 408 vendor rows; T3 is 35/51 with 16 remaining, BSS 19/28 and OSS 16/23. The next batch is another T3 batch only when requested; no catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 3 batch 20: product lifecycle and rating/billing (2026-12-30)

Six telecom-business-support-system-bss records reviewed (product lifecycle, balance & payment processing, billing adjustment, billing inquiry, collection & dunning, discount & promotion); see `vendor-source-evidence-t3-telecom-oss-bss-batch20.csv`, `interface-boundary-assessment-t3-telecom-oss-bss-batch20.csv` and `t3-telecom-oss-bss-batch20-findings.md`. The 18 vendor rows comprise 17 partial and 1 capability-only assessment; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Oracle Billing Care provides explicit product-specific REST operations, but these do not establish generic Oracle Communications or cross-vendor contracts. In particular, located collections REST evidence does not verify the declared external-customer file-transfer batch boundary.

AMB/ERI/OCO-RB-002 are each shared by Billing Adjustment, Billing Inquiry, Collection & Dunning, Discount & Promotion and the still-unreviewed Revenue Assurance record. PC-003 and RB-004 identifiers are unique to their intended records; batch 20 has 18 rows but 9 unique identifiers. Three unavailable/unusable reads and five truncated or secondary reads are excluded without inferring absence. Coverage becomes 142 reviewed / 485 unreviewed / 426 vendor rows; T3 is 41/51 with 10 remaining, BSS 25/28 and OSS 16/23. Batch 21 is next in the authorized sequence, subject to updated main and green CI; no catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 3 batch 21: revenue assurance, usage rating and OSS assurance/provisioning (2026-12-30)

Three telecom-business-support-system-bss and three telecom-operations-support-system-oss records reviewed (invoice generation, revenue assurance, usage rating, threshold breach detection, activation audit, bulk provisioning); see `vendor-source-evidence-t3-telecom-oss-bss-batch21.csv`, `interface-boundary-assessment-t3-telecom-oss-bss-batch21.csv` and `t3-telecom-oss-bss-batch21-findings.md`. The 18 vendor rows comprise 14 partial and 4 capability-only assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Dated Oracle BRM 7.5, product-specific Nokia and customer-specific Ericsson or Netcracker evidence does not establish generic declared-system or cross-vendor contracts. Located rating, invoice, alarm, audit and provisioning capabilities do not verify every declared REST, file-transfer or message-topic boundary.

AMB/ERI/OCO-RB-002 are shared by five Rating & Billing records, now reviewed across batches 20-21. ERO/NOK/NCK-PA-002 are shared by Activation Audit, Bulk Provisioning and the still-unreviewed Service Activation record; batch 21 has 18 rows but 15 unique identifiers. Fourteen unavailable/unusable reads and six truncated reads are excluded without inferring absence. Coverage becomes 148 reviewed / 479 unreviewed / 444 vendor rows; T3 is 47/51 with 4 remaining, BSS 28/28 and OSS 19/23. Batch 22 is next in the authorized sequence, subject to updated main and green CI; no catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 3 batch 22: final OSS provisioning and activation boundaries (2026-12-30)

Four telecom-operations-support-system-oss records reviewed (network element configuration, provisioning rollback, provisioning validation, service activation); see `vendor-source-evidence-t3-telecom-oss-bss-batch22.csv`, `interface-boundary-assessment-t3-telecom-oss-bss-batch22.csv` and `t3-telecom-oss-bss-batch22-findings.md`. The 12 vendor rows comprise 5 partial and 7 capability-only assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Named Ericsson, Cradlepoint, Nokia and Netcracker product, API-release and customer-case evidence does not establish generic declared-system or cross-vendor REST contracts.

ERO/NOK/NCK-PA-002 complete a three-record collision review across Activation Audit, Bulk Provisioning and Service Activation in batches 21-22; batch 22 has 12 rows and 12 unique identifiers. No saved full read establishes explicit failed-provisioning rollback through the declared REST boundary. Netcracker API Management rollback and validation concern API lifecycle quality and are not used as provisioning operation evidence. Two unavailable Netcracker reads and five truncated Nokia reads are excluded without inferring absence. Coverage becomes 152 reviewed / 475 unreviewed / 456 vendor rows; T3 is complete at 51/51, BSS 28/28 and OSS 23/23. Batch 23 starts T4 only after updated main and green CI; no catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 4 batch 23: mobile core charging boundaries (2026-12-30)

Six mobile-core-network-epc-5gc charging records reviewed (balance management, charging data record generation, charging mediation, online charging authorization, quota reservation, rating engine interface); see `vendor-source-evidence-t4-mobile-core-ran-batch23.csv`, `interface-boundary-assessment-t4-mobile-core-ran-batch23.csv` and `t4-mobile-core-ran-batch23-findings.md`. The 18 vendor rows comprise 13 partial and 5 capability-only assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Named Nokia, Ericsson and Amdocs Matrixx product and release evidence does not establish generic declared-system or cross-vendor contracts.

NKC/ERI/MXX-OC-001 complete a four-record collision review across Balance Management, Charging Mediation, Online Charging Authorization and Rating Engine Interface; OC-002 and OC-003 are unique to their intended records, giving 18 rows and 9 unique identifiers. Amdocs states that it closed the Matrixx acquisition, so Matrixx evidence is published as Amdocs-owned and counted once as independent from Nokia and Ericsson; no separate Amdocs reference exists in these six records. One unavailable Amdocs read, three truncated reads and one secondary Nokia-hosted Analysys Mason article are excluded without inferring absence. Coverage becomes 158 reviewed / 469 unreviewed / 474 vendor rows; T4 is 6/42, mobile core 6/25 and RAN 0/17. Batch 24 starts only after updated main and green CI; no catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 4 batch 24: mobile core mobility and session management boundaries (2026-12-30)

6 T4 records reviewed (bearer & pdu continuity, detach management, handover execution, mobility registration update, paging, registration & authentication); see `vendor-source-evidence-t4-mobile-core-ran-batch24.csv`, `interface-boundary-assessment-t4-mobile-core-ran-batch24.csv` and `t4-mobile-core-ran-batch24-findings.md`. The 18 vendor rows comprise 10 partial / 8 capability_only / 0 unsupported / 0 exact_boundary assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Named product, release and conceptual evidence does not establish generic declared-system or cross-vendor contracts.

NKC/ERI/ZTE-MS-001 complete a three-record collision review across Mobility Registration Update, Paging and Registration & Authentication; MS-003, MS-004 and MS-005 are unique to their intended records, giving 18 rows and 12 unique identifiers. No saved full read establishes explicit inactive-UE detach through the declared REST boundary. Four truncated Nokia or Ericsson reads are excluded without inferring absence. Coverage becomes 164 reviewed / 463 unreviewed / 492 vendor rows; T4 is 12/42, mobile core 12/25 and RAN 0/17. Batch 25 is next with six T4 records: mobility session management session establishment, policy control charging policy control, policy control policy decision delivery, policy control policy reporting, policy control qos policy enforcement, policy control sponsorship policy, subject to updated main and green CI. No catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 4 batch 25: mobile core session establishment and policy control boundaries (2026-12-30)

6 T4 records reviewed (session establishment, charging policy control, policy decision delivery, policy reporting, qos policy enforcement, sponsorship policy); see `vendor-source-evidence-t4-mobile-core-ran-batch25.csv`, `interface-boundary-assessment-t4-mobile-core-ran-batch25.csv` and `t4-mobile-core-ran-batch25-findings.md`. The 18 vendor rows comprise 8 partial / 10 capability_only / 0 unsupported / 0 exact_boundary assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Named product, release and conceptual evidence does not establish generic declared-system or cross-vendor contracts.

NKC/ERI/HWE-PC-002 are shared by Charging Policy Control, Policy Reporting, Sponsorship Policy and Usage Quota Enforcement. The first three records are reviewed here; Usage Quota Enforcement remains for batch 26, so the four-record collision review is not complete. PC-001 and PC-003 identifiers are unique to their intended records, and MS-002 completes the session-establishment record, giving 18 rows and 12 unique identifiers. All three publishers provide partial session-establishment evidence, but no saved full read establishes the complete establishment-and-release REST boundary. Policy Reporting remains a declared file-transfer/internal-analyst/batch boundary without supporting batch-report evidence, and no saved full read explicitly establishes sponsored-data handling. Three unavailable Huawei reads and three truncated Nokia reads are excluded without inferring absence. Coverage becomes 170 reviewed / 457 unreviewed / 510 vendor rows; T4 is 18/42, mobile core 18/25 and RAN 0/17. Batch 26 is next with six T4 records: policy control usage quota enforcement, subscriber data management authentication vector provisioning, subscriber data management consent management, subscriber data management family group subscription, subscriber data management subscriber data replication, subscriber data management subscriber profile management, subject to updated main and green CI. No catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 4 batch 26: mobile core usage quota and subscriber data boundaries (2026-12-30)

6 T4 records reviewed (usage quota enforcement, authentication vector provisioning, consent management, family & group subscription, subscriber data replication, subscriber profile management); see `vendor-source-evidence-t4-mobile-core-ran-batch26.csv`, `interface-boundary-assessment-t4-mobile-core-ran-batch26.csv` and `t4-mobile-core-ran-batch26-findings.md`. The 18 vendor rows comprise 7 partial / 11 capability_only / 0 unsupported / 0 exact_boundary assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Named product, release and conceptual evidence does not establish generic declared-system or cross-vendor contracts.

NKC/ERI/HWE-PC-002 complete a four-record collision review across Charging Policy Control, Policy Reporting, Sponsorship Policy and Usage Quota Enforcement over batches 25-26. NKC/ERI/HWE-SD-002 complete a three-record collision review across Authentication Vector Provisioning, Consent Management and Family & Group Subscription in this batch. SD-001 and SD-004 are unique to their intended records, giving 18 rows and 12 unique identifiers. Nokia provides explicit adaptive-quota and spending-limit evidence. All three publishers provide partial replication or resilience and subscriber-profile evidence. No saved full read establishes the declared batch authentication-vector file transfer, subscriber-consent recording, family or group shared plans, or any common cross-vendor REST contract. These limitations do not imply that the named products lack the capabilities. Coverage becomes 176 reviewed / 451 unreviewed / 528 vendor rows; T4 is 24/42, mobile core 24/25 and RAN 0/17. Batch 27 is next with six T4 records: subscriber data management subscription change, cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, cell radio resource management cell configuration, cell radio resource management load balancing, subject to updated main and green CI. No catalogue record, relationship, lifecycle or approval state was changed.

### Tranche 4 batch 27: subscription change and RAN resource-management boundaries (2026-12-30)

6 T4 records reviewed (subscription change, admission control policy, carrier aggregation, cell capacity reporting, cell configuration, load balancing); see `vendor-source-evidence-t4-mobile-core-ran-batch27.csv`, `interface-boundary-assessment-t4-mobile-core-ran-batch27.csv` and `t4-mobile-core-ran-batch27-findings.md`. The 18 vendor rows comprise 10 partial / 8 capability_only / 0 unsupported / 0 exact_boundary assessments; no `exact_boundary` or unsupported claim is recorded. All cited vendor claims come from saved full first-party reads. Named product, release and conceptual evidence does not establish generic declared-system or cross-vendor contracts.

HWR/ERI/NOK-RR-002 are shared by Admission Control Policy, Carrier Aggregation, Cell Capacity Reporting and Radio Bearer Admission. The first three records are reviewed here; Radio Bearer Admission remains for batch 28, so the four-record collision review is not complete. SD-003, RR-001 and RR-004 identifiers are unique to their intended records, giving 18 rows and 12 unique identifiers. All three publishers provide partial carrier-aggregation evidence. Ericsson provides explicit cell-level load-balancing and capacity-insight evidence, while Nokia provides explicit carrier-level load balancing. No saved full read establishes per-slice admission control or any common declared REST or event-stream contract. Six unavailable reads and two truncated reads are excluded without inferring absence. Coverage becomes 182 reviewed / 445 unreviewed / 546 vendor rows; T4 is 30/42, mobile core 25/25 and RAN 5/17. Batch 28 is next with six T4 records: cell radio resource management radio bearer admission, cell radio resource management radio resource scheduling, handover mobility optimization coverage kpi, handover mobility optimization handover execution, handover mobility optimization handover parameter optimization, handover mobility optimization mobility robustness, subject to updated main and green CI. No catalogue record, relationship, lifecycle or approval state was changed.
