# CR-024 Tranche 3 batch 17 findings: telecom BSS mediation/charging and fulfillment orchestration

## Scope and decision posture

- Review date: 2026-12-30.
- Immutable pins: interfaces `814d17c1825abc6c7adbc7f729aef85db91013a3`; ISS `99ee85017e3b1ae9e77d2f471781791ff942b8c2`; ISC `1530a667a9eace490fa3344d9afa32fabfb93e64`.
- Six service-bound telecom BSS records; 18 declared vendor/project references; six boundary assessments.
- Ratings: **13 partial / 5 capability_only / 0 unsupported / 0 exact_boundary**.
- All six boundary rows recommend `remediate_vendor_evidence;remediate_boundary_definition`. Every owner decision remains `not_decided`.
- These are reviewer recommendations only. No catalogue entity, relationship, `lifecycle_status` or `governance.approval_status` was changed.

## Material cross-cutting findings

### 1. Amdocs and Matrixx are not independent publishers

Amdocs' first-party FY2026 Q1 release, dated 2026-02-03, states that it completed the Matrixx acquisition on **2025-12-23**: https://investors.amdocs.com/news-releases/news-release-details/first-quarter-results-fiscal-2026

Accordingly, the five mediation/charging records have **two independent legal publishers**, Amdocs including Matrixx and DigitalRoute, despite three declared system references. Every Matrixx row has `independent_vendor_count_contribution: 0`; Amdocs and DigitalRoute each contribute one. Fulfillment Orchestration retains three independent publishers: Amdocs, Salesforce and Netcracker.

The earlier Usage Record Collection pilot counted Amdocs and Matrixx separately. That historical CSV is **not silently rewritten**. Its three-publisher treatment is flagged here and in living `coverage-status.md` as a correction candidate for maintainer/owner review.

### 2. MC-001 identifiers are shared across three records

The independent preflight read all **51 pinned T3 interfaces**, comprising **153 external-reference rows and 96 unique identifiers**. `AMB-MC-001`, `DRZ-MC-001` and `MXX-MC-001` are each shared by:

1. Usage Record Collection, already reviewed as a pilot;
2. Mediation Assurance, reviewed in this batch;
3. Partner Settlement, reviewed in this batch.

The other 12 batch-17 identifiers are unique to their intended records in the all-51 T3 preflight. Existing collisions outside this batch were not reassessed. The relationship audit uses the interface repository's `relationships/v1-alpha/relationships.yaml` and its `rel:if-…` identifiers; separate ISS `rel:iss-…` identifiers are not substituted.

### 3. Retrieval and product-mapping limits are explicit

- DigitalRoute's current MediationZone product page was read in full. SOX Monitoring, Usage Data Record and Duplicate UDR Inspector automated documentation reads returned browser-support or otherwise unusable content. Only explicitly labeled first-party search excerpts for SOX Monitoring and Duplicate UDR Inspector are used. The UDR page is not relied on for a claim.
- Legacy Matrixx documentation and technical-datasheet URLs were blocked or unavailable. The wholesale URL redirected to the current Amdocs Matrixx page. The readable May 2026 Amdocs Matrixx Charging datasheet is used instead, with current product mapping and common ownership stated. Unavailable pages are not evidence of absence.
- Salesforce evidence is strong but product-specific. Its external-system callout direction, configurable endpoint and DataRaptor/custom payload behavior are not silently mapped to a common internal-application fulfillment-task contract.
- Netcracker's separate Commerce Management URL returned 404 and is not used. Intelligent Sales Automation is capability evidence only.
- Pages without an explicit publication/update date are marked `date_not_disclosed`; retrieval/crawl metadata is not treated as publication date.

## Per-record conclusions

### Format Transformation

- Interface: `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-format-transformation`
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; relationship `rel:if-0543-exposes`.
- Pinned offering: Aggregated service contract of the Mediation & Charging sub-system of a Telecom Business Support System (BSS): Transform usage records to standard formats.
- Direction and protocol: Declared internal-machine file-transfer batch boundary to transform usage records to standard formats. Amdocs NDF documents ingestion from flat files and transformation to a common format; DigitalRoute documents normalization and file-based/batch mediation; Amdocs Matrixx documents post-event usage ingestion, file/stream inputs and event transformation. No common file-transfer contract is verified. file-transfer/batch declared. Located evidence describes real-time stream processing, flat-file ingestion, FTP/SFTP and other product-specific interfaces. No common transfer protocol, file direction, batch identifier, schema version or acknowledgement contract is established.
- Contract and identity: No common usage-record input/output schema, standard-format definition, transformation mapping, validation/reject semantics, batch completion signal, delivery acknowledgement or replay contract is supplied. Format transformation is corroborated at capability and partial-contract level, but stream processing, normalization and event transformation are not one substitutable internal-machine batch-file boundary. AMB/DRZ/MXX-MC-003 are unique to this record in the all-51 T3 preflight.
- Corroboration: Amdocs partial; DigitalRoute partial; Matrixx partial but not independent of Amdocs.
- Independent publishers: 2 independent publishers (Amdocs incl. Matrixx; DigitalRoute); 3 declared systems.
- Material gaps: No common standard-format/schema definition, internal-machine batch-file direction, transformation error semantics or delivery/replay contract; Matrixx is under common Amdocs ownership.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Mediation Assurance

- Interface: `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-mediation-assurance`
- Declared boundary: `event-stream` / `internal-analyst` / `streaming`; relationship `rel:if-0544-exposes`.
- Pinned offering: Service contract of the Mediation & Charging sub-system of a Telecom Business Support System (BSS): Monitors mediation throughput and record loss.
- Direction and protocol: Declared internal-analyst event-stream streaming boundary to monitor mediation throughput and record loss. Amdocs NDF documents stream interrogation, tracing, lineage, statistics and metrics; DigitalRoute documents monitoring feeds and SOX counter/file reconciliation; Matrixx documents ordered continuous event streams for external monitoring. No common analyst-facing stream contract is verified. event-stream/streaming declared. Located evidence describes product telemetry, monitoring stacks, Kafka/Pub/Sub and external event-handling systems. No common event topic, analyst consumer direction, throughput/loss metric schema or streaming delivery semantics are established.
- Contract and identity: No common throughput and record-loss event schema, counter/reconciliation model, metric timestamps and dimensions, loss alarm semantics, analyst query/subscription operation or stream recovery contract is supplied. Monitoring and reconciliation capabilities are corroborated, but product telemetry and charging-event streams do not establish one internal-analyst mediation-assurance stream. AMB/DRZ/MXX-MC-001 are shared with Partner Settlement and the already-reviewed Usage Record Collection pilot.
- Corroboration: Amdocs partial; DigitalRoute partial with full product read plus labeled SOX search excerpt; Matrixx partial but not independent of Amdocs.
- Independent publishers: 2 independent publishers (Amdocs incl. Matrixx; DigitalRoute); 3 declared systems.
- Material gaps: No common internal-analyst throughput/record-loss event contract, metric/reconciliation schema or alarm semantics; MC-001 is shared across three records and Matrixx independence requires correction.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Mediation Routing

- Interface: `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-mediation-routing`
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; relationship `rel:if-0545-exposes`.
- Pinned offering: Aggregated service contract of the Mediation & Charging sub-system of a Telecom Business Support System (BSS): Route records to rating and charging systems.
- Direction and protocol: Declared internal-machine REST request-response boundary to route records to rating and charging systems. Amdocs NDF shows processed data distributed downstream including online charging; DigitalRoute documents partner-specific routing and delivery to billing/charging; Matrixx documents a Business API Gateway and charging event streams. No common routing operation is verified. rest-api/request-response declared. Located evidence describes downstream distribution, FTP/SFTP/Web Services, event streams and a product API gateway. Matrixx API routing concerns northbound apps and OSS/BSS integrations, not proven usage-record mediation routing. No common REST route operation or request/response semantics are established.
- Contract and identity: No common route-request schema, record/batch identifier, rating/charging destination model, routing-rule semantics, synchronous response codes, failure/retry behavior or dead-letter contract is supplied. Downstream delivery and charging connectivity are corroborated, but they do not establish one substitutable internal-machine REST mediation-routing boundary. Matrixx gateway routing is not silently mapped to usage-record routing. AMB/DRZ/MXX-MC-004 are unique to this record in the all-51 T3 preflight.
- Corroboration: Amdocs partial; DigitalRoute partial; Matrixx capability_only and not independent of Amdocs.
- Independent publishers: 2 independent publishers (Amdocs incl. Matrixx; DigitalRoute); 3 declared systems.
- Material gaps: No common REST mediation-route operation, destination/rule schema or synchronous failure semantics; Matrixx API-gateway routing is a different boundary and Matrixx is not independent.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Partner Settlement

- Interface: `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-partner-settlement`
- Declared boundary: `file-transfer` / `external-partner` / `batch`; relationship `rel:if-0546-exposes`.
- Pinned offering: Service contract of the Mediation & Charging sub-system of a Telecom Business Support System (BSS): Feeds interconnect and partner settlement with usage data.
- Direction and protocol: Declared external-partner file-transfer batch boundary to feed interconnect and partner settlement with usage data. DigitalRoute describes partner-settlement flows, interconnect volumes, file exchange and batch windows. Amdocs documents separate NDF distribution and Partner Management settlements; Matrixx documents settlement and data exports. No common external-partner usage-data file feed is verified. file-transfer/batch declared. Located evidence describes product-specific file/export/stream mechanisms and settlement workflows. No common external-partner file direction, transfer protocol, partner identifier, batch schedule or acknowledgement contract is established.
- Contract and identity: No common interconnect/partner usage-data file schema, partner/account/rate identifiers, settlement-period and aggregation semantics, validation/reject behavior, delivery acknowledgement or replay contract is supplied. Partner-settlement capability is corroborated, but separate settlement products and generic data exports do not establish one substitutable external-partner usage-data batch-file boundary. AMB/DRZ/MXX-MC-001 are shared with Mediation Assurance and the Usage Record Collection pilot.
- Corroboration: Amdocs capability_only; DigitalRoute partial; Matrixx capability_only and not independent of Amdocs.
- Independent publishers: 2 independent publishers (Amdocs incl. Matrixx; DigitalRoute); 3 declared systems.
- Material gaps: No common external-partner interconnect/settlement usage-file contract, direction or settlement-period semantics; MC-001 collision and Amdocs/Matrixx common ownership remain material.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Usage Correlation & Deduplication

- Interface: `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-usage-correlation-deduplication`
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; relationship `rel:if-0547-exposes`.
- Pinned offering: Aggregated service contract of the Mediation & Charging sub-system of a Telecom Business Support System (BSS): Correlate and deduplicate usage records.
- Direction and protocol: Declared internal-machine file-transfer batch boundary to correlate and deduplicate usage records. DigitalRoute explicitly documents deduplication and located correlation/aggregation wording; Amdocs NDF documents real-time correlation and filtering; Matrixx documents event consolidation but not explicit duplicate semantics. No common batch-file contract is verified. file-transfer/batch declared. Located evidence describes real-time stream processing, event consolidation and product-specific duplicate-batch inspection. No common input/output file protocol, batch direction or duplicate/correlation result delivery contract is established.
- Contract and identity: No common usage-record correlation keys, duplicate detection window, matching/precedence rules, survivorship semantics, duplicate/correlation output schema, exception handling or batch acknowledgement/replay contract is supplied. Correlation/deduplication capability is corroborated to different degrees, but stream correlation, event consolidation and duplicate-batch inspection do not establish one substitutable internal-machine batch-file boundary. AMB/DRZ/MXX-MC-002 are unique to this record in the all-51 T3 preflight.
- Corroboration: Amdocs partial for correlation but not explicit deduplication; DigitalRoute partial; Matrixx capability_only and not independent of Amdocs.
- Independent publishers: 2 independent publishers (Amdocs incl. Matrixx; DigitalRoute); 3 declared systems.
- Material gaps: No common correlation/deduplication keys, duplicate window, survivorship/output schema or internal-machine batch-file contract; Matrixx consolidation is not explicit deduplication and Matrixx is not independent.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Fulfillment Orchestration

- Interface: `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-fulfillment-orchestration`
- Declared boundary: `rest-api` / `internal-application` / `request-response`; relationship `rel:if-0549-exposes`.
- Pinned offering: Aggregated service contract of the Order Management & Orchestration sub-system of a Telecom Business Support System (BSS): Orchestrate fulfillment tasks across systems.
- Direction and protocol: Declared internal-application REST request-response boundary to orchestrate fulfillment tasks across systems. Amdocs documents cross-system fulfillment orchestration and open standards-based APIs; Salesforce documents product-specific callout POST/JSON adapters, logged payloads, HTTP handling, retries and orchestration dependencies; Netcracker documents order decomposition and orchestration. No common internal-application contract is verified. rest-api/request-response declared. Salesforce provides the strongest product-specific evidence: XOMEnhancedSystemInterface sends POST requests with JSON payloads and processes HTTP responses. The callout is to an external system from Salesforce and uses configurable/custom payloads, so it is not silently treated as the declared common internal-application boundary. Amdocs and Netcracker do not locate equivalent operation contracts.
- Contract and identity: No common fulfillment-task resource, orchestration-plan/order-item schema, operation set, dependency/transition semantics, canonical request/response model or cross-vendor error/retry contract is supplied. Fulfillment orchestration is corroborated by all three independent publishers, and Salesforce documents a real callout mechanism, but configurable product-specific external-system callouts do not establish one substitutable internal-application REST boundary. AMB/SCC/NCK-OM-003 are unique to this record in the all-51 T3 preflight.
- Corroboration: Amdocs partial; Salesforce partial with strong product-specific POST/JSON and retry evidence; Netcracker capability_only.
- Independent publishers: 3 independent publishers (Amdocs; Salesforce; Netcracker).
- Material gaps: No common internal-application fulfillment-task REST resource/schema, direction, orchestration state model or error/retry semantics; Salesforce external-system callout direction requires qualification.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

## Source appendix

### Format Transformation vendor evidence

- **Amdocs BSS Suite** (`AMB-MC-003`), `partial`, independent contribution 1. NDF describes a real-time stream processing platform that ingests from any source and transforms data to a common format for downstream distribution. Its sample processing flow lists data from databases, flat files, message queues, applications and REST endpoints, and later describes transforming a monolith mediation batch feed into a real-time stream.
  - Source: Amdocs Network Data Fabric (NDF) product datasheet. Publication/update: 2022-11-18 (PDF metadata).
  - URLs: https://www.amdocs.com/sites/default/files/2022-11/NDF-Product-Datasheet-nov22.pdf
  - Limit: This substantiates common-format transformation and flat-file/batch ingestion aspects, not the declared internal-machine file-transfer/batch boundary. No common file schema, transfer direction, batch acknowledgement or replay semantics are located.
- **DigitalRoute MediationZone** (`DRZ-MC-003`), `partial`, independent contribution 1. MediationZone collects usage events and operational data, normalizes, validates, deduplicates and enriches them, then distributes a consistent golden record. The page describes fixed batch windows and file-based exchange including FTP/SFTP, Web Services and proprietary structures.
  - Source: DigitalRoute MediationZone product page. Publication/update: date_not_disclosed.
  - URLs: https://www.digitalroute.com/products/mediationzone/
  - Limit: Normalization and file/batch support substantiate only part of the declared boundary. No common standard-format schema, internal-machine file direction, transformation reject semantics or delivery acknowledgement is established.
- **Matrixx** (`MXX-MC-003`), `partial`, independent contribution 0. The May 2026 Amdocs Matrixx Charging datasheet describes post-event ingestion of service usage, file-based/stream/TAP/Diameter/Ro/Rf/Kafka inbound integration, and solutions to transform, consolidate, vector and filter events for analysis, enrichment, correction, storage and monitoring.
  - Source: Amdocs Matrixx Charging technical data sheet, May 2026; Amdocs FY2026 Q1 results (ownership). Publication/update: 2026-05-28 (datasheet PDF metadata); 2026-02-03 (ownership release).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf; https://investors.amdocs.com/news-releases/news-release-details/first-quarter-results-fiscal-2026
  - Limit: These substantiate usage ingestion and transformation aspects, not transformation to a declared common standard format over an internal-machine batch-file contract. Event transformation is not silently equated with the declared file schema. Amdocs completed the Matrixx acquisition on 2025-12-23; this row therefore contributes zero independent publishers. Current Amdocs Matrixx product mapping is explicit, and no capability absence is inferred from unavailable legacy Matrixx pages.

### Mediation Assurance vendor evidence

- **Amdocs BSS Suite** (`AMB-MC-001`), `partial`, independent contribution 1. NDF describes real-time stream interrogation and distributed tracing, data lineage, statistics and metrics monitoring. Its processing flow includes monitoring for abnormalities and real-time correlation, supporting visibility into data traversing the network.
  - Source: Amdocs Network Data Fabric (NDF) product datasheet. Publication/update: 2022-11-18 (PDF metadata).
  - URLs: https://www.amdocs.com/sites/default/files/2022-11/NDF-Product-Datasheet-nov22.pdf
  - Limit: This substantiates stream monitoring and metrics aspects, not the declared internal-analyst event-stream contract for mediation throughput and record loss. No common loss counter, throughput metric schema, analyst topic or alarm semantics are located.
- **DigitalRoute MediationZone** (`DRZ-MC-001`), `partial`, independent contribution 1. The current MediationZone page describes collecting performance and event data and feeding a monitoring/observability stack, with Control and Execution zones distributed for throughput and resilience. A targeted first-party SOX Monitoring search excerpt states that counters and reconciliation assure no records are lost and monitoring the processing chain assures no files get lost and all are processed.
  - Source: DigitalRoute MediationZone product page; SOX Monitoring documentation. Publication/update: date_not_disclosed.
  - URLs: https://www.digitalroute.com/products/mediationzone/; https://infozone.atlassian.net/wiki/spaces/MD93/pages/205849426/SOX+Monitoring
  - Limit: The product page was read in full; the SOX wording is only a labeled first-party search excerpt because the automated documentation read was unusable. Neither establishes a common internal-analyst event-stream schema, throughput/loss metric model or subscription contract.
- **Matrixx** (`MXX-MC-001`), `partial`, independent contribution 0. The Amdocs Matrixx Charging datasheet describes ordered, unbounded and continuous event streams delivered to external event-handling systems, with event transformation/consolidation/filtering for analysis, enrichment, correction, storage and monitoring.
  - Source: Amdocs Matrixx Charging technical data sheet, May 2026; Amdocs FY2026 Q1 results (ownership). Publication/update: 2026-05-28 (datasheet PDF metadata); 2026-02-03 (ownership release).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf; https://investors.amdocs.com/news-releases/news-release-details/first-quarter-results-fiscal-2026
  - Limit: This substantiates streaming and monitoring aspects, not mediation throughput and record-loss assurance for an internal analyst. No common metric/loss schema, reconciliation semantics or analyst stream contract is located. Amdocs completed the Matrixx acquisition on 2025-12-23; this row therefore contributes zero independent publishers. Current Amdocs Matrixx product mapping is explicit, and no capability absence is inferred from unavailable legacy Matrixx pages.

### Mediation Routing vendor evidence

- **Amdocs BSS Suite** (`AMB-MC-004`), `partial`, independent contribution 1. NDF transforms source data to a common format for distribution to downstream applications. Its architecture material lists NDF processed data delivered to an Online Charging System, BSS and operations/performance systems, and describes output triggers for downstream actions.
  - Source: Amdocs Network Data Fabric (NDF) product datasheet. Publication/update: 2022-11-18 (PDF metadata).
  - URLs: https://www.amdocs.com/sites/default/files/2022-11/NDF-Product-Datasheet-nov22.pdf
  - Limit: This substantiates downstream distribution to charging aspects, not the declared internal-machine REST request-response routing operation. No common route request, destination/rule schema, response code or retry contract is located.
- **DigitalRoute MediationZone** (`DRZ-MC-004`), `partial`, independent contribution 1. MediationZone describes source-specific parsing, enrichment, filtering, aggregation, exception handling, correction, reconciliation, partner-specific routing and downstream delivery rules. It distributes consistent golden records to billing, charging, analytics and operational platforms and lists Web Services among established interfaces.
  - Source: DigitalRoute MediationZone product page. Publication/update: date_not_disclosed.
  - URLs: https://www.digitalroute.com/products/mediationzone/
  - Limit: Routing and billing/charging delivery are substantiated, but Web Services and downstream delivery are not silently treated as the declared REST request-response contract. No common route operation, schema or synchronous response semantics are established.
- **Matrixx** (`MXX-MC-004`), `capability_only`, independent contribution 0. The Amdocs Matrixx Charging datasheet describes convergent rating/charging and a Business API Gateway for northbound apps and OSS/BSS integrations with REST/XML, REST/JSON and Java APIs, including API routing, aggregation, transformation and enrichment. It separately describes charging-event streams to external event-handling systems.
  - Source: Amdocs Matrixx Charging technical data sheet, May 2026; Amdocs FY2026 Q1 results (ownership). Publication/update: 2026-05-28 (datasheet PDF metadata); 2026-02-03 (ownership release).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf; https://investors.amdocs.com/news-releases/news-release-details/first-quarter-results-fiscal-2026
  - Limit: Rating/charging and generic API-gateway routing are capability evidence only. The located gateway routes northbound API calls, not proven usage records to rating/charging systems, and the event-stream direction is not the declared REST request-response boundary. Amdocs completed the Matrixx acquisition on 2025-12-23; this row therefore contributes zero independent publishers. Current Amdocs Matrixx product mapping is explicit, and no capability absence is inferred from unavailable legacy Matrixx pages.

### Partner Settlement vendor evidence

- **Amdocs BSS Suite** (`AMB-MC-001`), `capability_only`, independent contribution 1. Amdocs Partner Management describes partner onboarding, service provisioning, transparent settlements, advanced reporting, partner analytics and revenue sharing. NDF separately describes transforming and distributing data to downstream applications.
  - Source: Amdocs Network Data Fabric datasheet; Amdocs Partner Management. Publication/update: 2022-11-18 (NDF PDF metadata); date_not_disclosed (Partner Management).
  - URLs: https://www.amdocs.com/sites/default/files/2022-11/NDF-Product-Datasheet-nov22.pdf; https://www.amdocs.com/products-services/bss-oss/monetization/partner-management
  - Limit: These are adjacent partner-settlement and data-distribution capabilities in separate materials. No located source establishes an integrated usage-data feed to interconnect/partner settlement over the declared external-partner file-transfer/batch boundary.
- **DigitalRoute MediationZone** (`DRZ-MC-001`), `partial`, independent contribution 1. MediationZone describes established CDR/xDR/counter/charging/roaming/interconnect volumes, fixed batch windows, settlement cycles, file-based exchange and partner-specific routing. It states that precise partner settlement flows replace manual reconciliation and that validated, deduplicated usage records support partner settlements.
  - Source: DigitalRoute MediationZone product page. Publication/update: date_not_disclosed.
  - URLs: https://www.digitalroute.com/products/mediationzone/
  - Limit: This substantiates interconnect/partner-settlement data-flow aspects, but does not establish the declared external-partner file direction, a common usage/settlement schema, partner identifier model or batch acknowledgement/replay contract.
- **Matrixx** (`MXX-MC-001`), `capability_only`, independent contribution 0. The current Amdocs Matrixx wholesale page describes third-party settlement in B2C, B2B, B2B2X and IoT segments. The datasheet describes daily auditable ERP posting files and data exports streamed or delivered to external storage/downstream platforms for reconciliation and integration.
  - Source: Amdocs Matrixx Charging technical data sheet; current Amdocs Matrixx wholesale page; Amdocs FY2026 Q1 results (ownership). Publication/update: 2026-05-28 (datasheet PDF metadata); 2026-02-03 (ownership release); date_not_disclosed (current wholesale page).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf; https://matrixx.com/opportunities/wholesale; https://investors.amdocs.com/news-releases/news-release-details/first-quarter-results-fiscal-2026
  - Limit: Settlement capability and generic ERP/data exports do not prove an interconnect/partner usage-data feed over the declared external-partner batch-file boundary. The wholesale URL redirected to the current Amdocs Matrixx page; no legacy page content is inferred. Amdocs completed the Matrixx acquisition on 2025-12-23; this row therefore contributes zero independent publishers. Current Amdocs Matrixx product mapping is explicit, and no capability absence is inferred from unavailable legacy Matrixx pages.

### Usage Correlation & Deduplication vendor evidence

- **Amdocs BSS Suite** (`AMB-MC-002`), `partial`, independent contribution 1. NDF describes real-time correlation with other data and reference data, filtering and aggregation as events happen, and correlation of QoS/QoE and other information streams.
  - Source: Amdocs Network Data Fabric (NDF) product datasheet. Publication/update: 2022-11-18 (PDF metadata).
  - URLs: https://www.amdocs.com/sites/default/files/2022-11/NDF-Product-Datasheet-nov22.pdf
  - Limit: This substantiates the correlation aspect only. No explicit usage-record deduplication, duplicate window, matching/survivorship rules or declared internal-machine batch-file input/output contract is located.
- **DigitalRoute MediationZone** (`DRZ-MC-002`), `partial`, independent contribution 1. The full current MediationZone page explicitly states that it normalizes, validates, deduplicates and enriches usage events and delivers validated, deduplicated usage records. A targeted first-party product-page search excerpt also locates correlation/aggregation and de-duplication. A targeted first-party Duplicate UDR Inspector excerpt describes a table of duplicate UDR batches detected in workflows containing a Duplicate UDR Agent.
  - Source: DigitalRoute MediationZone product page; Duplicate UDR Inspector documentation. Publication/update: date_not_disclosed.
  - URLs: https://www.digitalroute.com/products/mediationzone/; https://infozone.atlassian.net/wiki/spaces/MD95/pages/574982698
  - Limit: The product page was read in full; documentation wording is limited to labeled first-party search excerpts because automated documentation reads were unusable. No common correlation keys, duplicate window, survivorship rules or internal-machine batch-file contract is established.
- **Matrixx** (`MXX-MC-002`), `capability_only`, independent contribution 0. The Amdocs Matrixx Charging datasheet describes post-event usage ingestion and solutions to transform, consolidate, vector and filter events for analysis, enrichment, correction, storage and monitoring.
  - Source: Amdocs Matrixx Charging technical data sheet, May 2026; Amdocs FY2026 Q1 results (ownership). Publication/update: 2026-05-28 (datasheet PDF metadata); 2026-02-03 (ownership release).
  - URLs: https://solutions.amdocs.com/rs/647-OJR-802/images/Amdocs-Matrixx-Charging-technical-data-sheet-05-2026.pdf; https://investors.amdocs.com/news-releases/news-release-details/first-quarter-results-fiscal-2026
  - Limit: Event consolidation is adjacent capability evidence, not explicit usage-record correlation or duplicate detection. No duplicate keys/window, survivorship semantics or declared internal-machine batch-file contract is located; capability absence is not inferred. Amdocs completed the Matrixx acquisition on 2025-12-23; this row therefore contributes zero independent publishers. Current Amdocs Matrixx product mapping is explicit, and no capability absence is inferred from unavailable legacy Matrixx pages.

### Fulfillment Orchestration vendor evidence

- **Amdocs BSS Suite** (`AMB-OM-003`), `partial`, independent contribution 1. Amdocs Service Orchestration manages and monitors sales-order service fulfillment, executing manual and automatic activities across BSS, OSS, inventory, activation and third-party systems using agile interfaces. It describes model-driven workflows, dependency management, milestone tracking and open, standards-based APIs.
  - Source: Amdocs Service Orchestration. Publication/update: date_not_disclosed.
  - URLs: https://www.amdocs.com/products-services/bss-oss/service-orchestration
  - Limit: This substantiates cross-system fulfillment orchestration and API-based integration aspects, not the declared internal-application REST request-response contract. No common fulfillment-task operation, request/response schema, state model or error/retry semantics are located.
- **Salesforce Communications Cloud** (`SCC-OM-003`), `partial`, independent contribution 1. Salesforce Industries OM generates, sequences and monitors fulfillment tasks. XOMEnhancedSystemInterface prepares and logs a JSON payload, sends POST requests, processes responses and updates Salesforce records. Documented HTTP success codes complete the callout; specified error codes move it to Failed and apply retry policy; unexpected codes move it to Fatally Failed without retry. Callout definitions log request/response payloads, and orchestration plans define sequential/parallel dependencies.
  - Source: Salesforce Industries Order Management; XOMEnhancedSystemInterface; Creating a Callout Orchestration Item Definition; Orchestration Plan Definition. Publication/update: date_not_disclosed.
  - URLs: https://www.salesforce.com/communications/order-management-system/; https://help.salesforce.com/s/articleView?id=ind.comms_t_xomenhancedsysteminterface_235605.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_t_creating_a_callout_orchestration_item_definition_235909.htm&language=en_US&type=5; https://help.salesforce.com/s/articleView?id=ind.comms_t_orchestration_plan_definition_231046.htm&language=en_US&type=5
  - Limit: This is strong product-specific evidence but not an exact common boundary. The adapter calls an external system from Salesforce, allows DataRaptor/custom payload changes and does not define a canonical cross-vendor fulfillment-task schema. Internal-application direction and a shared operation/state/error contract remain unproven.
- **Netcracker** (`NCK-OM-003`), `capability_only`, independent contribution 1. Netcracker Intelligent Sales Automation describes Customer Order Management that parses, decomposes and maps validated orders to underlying services and resources to begin fulfillment, and orchestrates/tracks customer orders in multiservice and multivendor environments.
  - Source: Netcracker Intelligent Sales Automation. Publication/update: date_not_disclosed.
  - URLs: https://www.netcracker.com/portfolio/solutions/monetization-and-customer-experience/intelligent-sales-automation.html
  - Limit: This substantiates order decomposition and fulfillment-orchestration capability only. No located REST operation, internal-application request/response schema, fulfillment-task state model or error/retry contract is supplied. The separate Commerce Management URL returned 404 and is not used.

## Coverage and next step

The living register changes only these six rows from `not_reviewed` to `reviewed_tranche_3`. Coverage becomes **124 reviewed / 503 unreviewed / 372 vendor-source rows**. Register status counts become 29 pilot / 43 T1 / 46 T2 / 6 T3 / 503 unreviewed. T3 becomes **23/51 reviewed with 28 remaining**; telecom BSS is 7/28 and telecom OSS is 16/23. The next batch is another T3 telecom OSS & BSS batch, not a new tranche.

Issue #12 remains the controlling owner-governed admission decision and issue #16 tracks this review workstream. Reviewed status does not mean evidence complete, boundary suitable or approved.
