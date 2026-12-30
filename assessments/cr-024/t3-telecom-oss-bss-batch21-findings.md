# CR-024 Tranche 3 batch 21 findings: revenue assurance, usage rating and OSS assurance/provisioning

Review date: 2026-12-30. Scope: Telecom BSS/OSS Tranche 3 batch 21: invoice generation, revenue assurance, usage rating, threshold breach detection, activation audit, bulk provisioning.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 51 pinned T3 interfaces, 153 external-reference rows and 96 unique identifiers. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 14 partial / 4 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- AMB/ERI/OCO-RB-002 complete a five-record identifier-collision review across Billing Adjustment, Billing Inquiry, Collection & Dunning, Discount & Promotion and Revenue Assurance. The collision requires class-wide owner/maintainer remediation, not silent identifier rewriting.
- ERO/NOK/NCK-PA-002 are shared by Activation Audit, Bulk Provisioning and Service Activation. The first two are reviewed here; Service Activation remains for batch 22, so the three-record collision review is not yet complete.
- The declared invoice, revenue-assurance, activation-audit and bulk-provisioning file-transfer boundaries are not established by the located evidence. Oracle and Nokia document product-specific flat-file, batch or SOAP mechanics, but these do not create a common cross-vendor contract.
- Nokia provides explicit threshold-alarm email and SNMP-trap notification evidence. Ericsson and Huawei remain capability-only for the declared threshold message-topic event-push boundary; no common topic or event schema is established.
- Fourteen unavailable or unusable reads and six truncated reads are excluded from claim support. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Invoice Generation

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-invoice-generation`.
- Declared boundary: `file-transfer` / `external-customer` / `batch`; Provider billing/invoicing function to external customer; the declared batch-file direction is not verified by the located evidence..
- Pinned offering: Aggregated service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Generate recurring and one-time billing invoices; Run billing cycle cut-off and invoicing.
- Protocol and contract: Amdocs describes automated invoice distribution and interactive documents; Ericsson describes batch and on-demand customer documents with open TMF-compliant interfaces; Oracle BRM records pin_inv_accts invoice statistics and Billing Care retrieves an invoice PDF through a product-specific REST GET. None establishes the declared external-customer file-transfer batch protocol. No common invoice file name, schema, delivery endpoint, batch lifecycle or acknowledgement contract is established.
- Boundary identity: Invoice-generation capability is corroborated, but generation, distribution and retrieval are different boundary mechanics; no shared external-customer file-interface identity is verified.
- Corroboration: Three independent publishers provide partial product-specific evidence; no exact boundary or common cross-vendor contract is established.
- Material gaps: The declared file-transfer batch protocol, external-customer file direction, invoice schema, batch scheduling and delivery acknowledgements remain unverified; RB-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Amdocs / AMB-RB-003**: `partial`. Kenan describes an integrated rating and billing solution with invoicing, automated invoice distribution, interactive invoice documents, invoice-driven customer self-service and cross-platform invoice-data access.
    - Limit: Named Kenan 7 product evidence is qualified against the generic declared system. The located page does not establish an external-customer invoice file-transfer batch interface, common file schema or suite-wide contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Kenan 7: https://www.amdocs.com/products-services/kenan

  - **Ericsson / ERI-RB-003**: `partial`. Ericsson Billing supports batch and on-demand billing modes for customer and partner documents, split billing for corporate and private invoices, and open TMF-compliant interfaces.
    - Limit: Named Ericsson Billing product evidence is qualified against the generic declared system. Batch document generation and open interfaces do not verify the declared external-customer file-transfer protocol, delivery direction or a common invoice schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Billing: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/billing

  - **Oracle / OCO-RB-003**: `partial`. Oracle BRM Revenue Assurance Manager records pin_inv_accts statistics for invoices generated, including processed, successful and failed records. Billing Care 15.1 documents a GET operation that retrieves an invoice PDF from BI Publisher by bill ID.
    - Limit: Dated BRM 7.5 and Billing Care 15.1 product/release evidence is qualified against the generic declared system. Invoice statistics and product-specific PDF retrieval do not establish invoice generation or delivery through the declared external-customer file-transfer batch boundary. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle BRM 7.5 Revenue Assurance Manager; Oracle Billing Care 15.1 Invoice PDF REST operation: https://docs.oracle.com/cd/E16754_01/doc.75/e16713/rev_understanding.htm; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-bills-invoice-id-get.html

### Revenue Assurance

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-revenue-assurance`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Provider rating/billing functions to internal analyst; product-specific reports, alerts and flat files do not verify one declared batch-file direction..
- Pinned offering: Service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Detects revenue leakage across rating and billing.
- Protocol and contract: Amdocs describes leakage detection, correction, prevention and recovery; Ericsson describes a customer-specific CDR-file reconciliation case; Oracle BRM describes batch-rating statistics, reports, alerts and FCT_AggreGate flat files loaded by UE Loader. These are heterogeneous product mechanisms, not a common internal-analyst file-transfer batch protocol. No common revenue-assurance dataset, file schema, control-point mapping, batch schedule or analyst delivery contract is established across the three declared systems.
- Boundary identity: Revenue-leakage and billing-integrity capabilities are corroborated, but the located evidence does not verify a single internal-analyst batch-file boundary identity.
- Corroboration: Three independent publishers provide partial evidence with materially different product, release and customer-case mechanics; no exact boundary is established.
- Material gaps: The common internal-analyst file contract and cross-vendor dataset are unverified. AMB/ERI/OCO-RB-002 are shared by Billing Adjustment, Billing Inquiry, Collection & Dunning, Discount & Promotion and Revenue Assurance, now reviewed across batches 20-21 and requiring class-wide identifier remediation.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Amdocs / AMB-RB-002**: `partial`. Amdocs Revenue Guard describes machine-learning-based detection, correction, prevention and recovery of revenue and cost leakages. Smart Bill QA is described as operational analytics that automatically assures accurate rating and billing processes.
    - Limit: Dated Amdocs Revenue Guard product evidence is qualified against the generic declared system. The brochure does not establish the declared internal-analyst file-transfer batch interface, dataset schema or generic Amdocs BSS Suite contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Revenue Guard brochure: https://www.amdocs.com/sites/default/files/2018-02/amdocs-revenue-guard-brochure-feb18.pdf

  - **Ericsson / ERI-RB-002**: `partial`. Ericsson describes a Tier-1 customer case in which CDR files flow from network to mediation and billing, and AI Operations Engine analytics reconcile mediation and billing data to identify CDR leakage and billing anomalies.
    - Limit: Customer-specific Ericsson AI Operations Engine case evidence is qualified against the generic declared system. The near-real-time managed-service case does not establish a generic declared Ericsson internal-analyst batch-file contract or a cross-vendor reconciliation schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson AI use case for reducing revenue leakages: https://www.ericsson.com/en/blog/2020/9/an-ai-use-case-for-reducing-revenue-leakages

  - **Oracle / OCO-RB-002**: `partial`. Oracle BRM Revenue Assurance Manager verifies completeness, accuracy and integrity of billing and pipeline batch-rating results, provides reports and threshold alerts, and collects EDR statistics at control points. FCT_AggreGate outputs flat files that UE Loader parses into the BRM database.
    - Limit: Dated BRM 7.5 optional product/release evidence is qualified against the generic declared system. These product-specific batch statistics and flat files do not establish a current generic Oracle Communications or cross-vendor internal-analyst file contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle BRM 7.5 Understanding Revenue Assurance Manager: https://docs.oracle.com/cd/E16754_01/doc.75/e16713/rev_understanding.htm

### Usage Rating

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-usage-rating`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal rating/charging provider to internal machine consumer; located online, batch and file mechanics do not verify the declared REST request-response direction..
- Pinned offering: Aggregated service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Rate usage events against price plans.
- Protocol and contract: Amdocs describes real-time usage rating and charge calculation; Ericsson Billing describes a convergent rating engine with online and batch modes and open TMF-compliant interfaces; Oracle BRM describes pipeline batch-rating control points and EDR statistics. No located read establishes the declared internal-machine REST operation. No common rating request, price-plan reference, rated-event response, error schema or REST resource is established across the declared systems.
- Boundary identity: Usage-rating capability is corroborated, but real-time charging, batch rating and assurance statistics are not sufficient to establish the declared REST boundary identity.
- Corroboration: Three independent publishers provide partial rating evidence; none verifies the complete declared internal-machine request-response contract.
- Material gaps: The REST resource, request/response schemas, synchronous rating semantics, price-plan references and common errors remain unverified; RB-001 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Amdocs / AMB-RB-001**: `partial`. Amdocs Charging describes a cloud-native real-time convergent charging system that rates, charges and manages service usage instantly, with real-time charge calculation and flexible pricing configuration.
    - Limit: Named Amdocs Charging product evidence is qualified against the generic declared system. Real-time charging capability does not establish an operation-level internal-machine REST rating resource, request/response schema or generic suite contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Amdocs Charging: https://www.amdocs.com/products-services/bss-oss/monetization/charging

  - **Ericsson / ERI-RB-001**: `partial`. Ericsson Billing incorporates a convergent rating engine for voice, data, content and event-based transactions. Usage charges are calculated in online or batch mode using configurable tariff models, and the product describes open TMF-compliant interfaces.
    - Limit: Named Ericsson Billing product evidence is qualified against the generic declared system. Online and batch rating plus general open interfaces do not verify a specific internal-machine REST rating operation or common request/response schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Billing: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/billing

  - **Oracle / OCO-RB-001**: `partial`. Oracle BRM Revenue Assurance Manager collects pipeline batch-rating statistics for EDR batches, including duration, charges and discounts, at configurable rating, rerating and written-off control points.
    - Limit: Dated BRM 7.5 optional product/release evidence is qualified against the generic declared system. Batch-rating assurance statistics do not establish the declared synchronous internal-machine REST rating contract or a current generic Oracle Communications interface. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Oracle BRM 7.5 Understanding Revenue Assurance Manager: https://docs.oracle.com/cd/E16754_01/doc.75/e16713/rev_understanding.htm

### Threshold Breach Detection

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-performance-management-threshold-breach-detection`.
- Declared boundary: `message-topic` / `internal-machine` / `event-push`; Performance-management provider to internal machine consumer; only Nokia explicitly documents northbound alarm notifications, and no common message-topic direction is verified..
- Pinned offering: Aggregated service contract of the Performance Management sub-system of a Telecom Operations Support System (OSS): Detect performance threshold breaches.
- Protocol and contract: Ericsson documents performance statistics, file interfaces and anomaly analytics; Nokia NPM documents configurable threshold-crossing alarms, email notification and SNMP traps to northbound systems; Huawei describes SLA and performance-indicator-triggered orchestration. None establishes a common message-topic event-push protocol. No common topic name, threshold-breach event schema, severity model, payload key or delivery semantics is established.
- Boundary identity: Performance monitoring and threshold-related capabilities are present to different degrees, but a shared internal-machine threshold-breach event identity is not verified.
- Corroboration: Nokia provides partial notification evidence; Ericsson and Huawei are capability-only for the declared boundary. Three independent publishers do not establish an exact common contract.
- Material gaps: The message topic, event-push mechanics, threshold-breach payload, common severity semantics and cross-vendor contract remain unverified; PM-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Ericsson / ERO-PM-003**: `capability_only`. Ericsson Network IQ Statistics provides multi-vendor performance-statistics management, reporting and ASCII, XML and ASN.1 data interfaces, usually over file interface or through a network element manager. Network Manager describes real-time analytics for monitoring, anomaly detection and prediction.
    - Limit: Named Ericsson Network IQ Statistics and Network Manager products evidence is qualified against the generic declared system. General performance and anomaly capabilities do not locate an explicit threshold-breach message-topic event-push operation or common event schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Network IQ Statistics; Ericsson Network Manager: https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-iq-statistics; https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-manager

  - **Nokia / NOK-PM-003**: `partial`. Nokia Performance Manager documents configurable threshold-crossing alarms, email notification of threshold alarms, and SNMP traps with alarm details sent to multiple northbound systems.
    - Limit: Dated Nokia Performance Manager product evidence is qualified against the generic declared system. Email and SNMP trap notifications are product-specific mechanics and do not establish the declared message-topic event-push contract or a cross-vendor payload. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia Performance Manager VitalSuite software: https://www.nokia.com/asset/i/184451/

  - **Huawei / HWE-PM-003**: `capability_only`. Huawei describes real-time service-assurance analysis using SLAs and KPIs/KQIs, with service orchestration automatically triggered by enterprise-user SLA and performance indicators for dynamic optimization and self-healing.
    - Limit: Conceptual Huawei next-generation OSS publication evidence is qualified against the generic declared system. The conceptual orchestration example does not establish a product-specific threshold-breach message topic, event-push interface or common schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Huawei next-generation OSS publication: https://www.huawei.com/en/huaweitech/publication/75/next-gen-oss-unleashing-network-potential

### Activation Audit

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-activation-audit`.
- Declared boundary: `file-transfer` / `internal-analyst` / `batch`; Activation/assurance provider to internal analyst; located consistency and assurance capabilities do not verify the declared order-outcome audit-file direction..
- Pinned offering: Service contract of the Service Provisioning & Activation sub-system of a Telecom Operations Support System (OSS): Audits activation outcomes against order requests.
- Protocol and contract: Ericsson Dynamic Activation describes activation assurance and database consistency checking; Nokia 5529 describes service-configuration consistency audits and separate real-time or batch XML/SOAP alarm dispatch with TM Forum MTOSI formatting; Netcracker describes closed-loop fulfillment and assurance. No common internal-analyst audit-file batch protocol is established. No common order-request reference, activation-outcome record, audit-file schema, batch schedule or analyst retrieval contract is established.
- Boundary identity: Activation assurance and consistency auditing are related capabilities, but they do not establish the declared audit of activation outcomes against order requests as one file boundary.
- Corroboration: Ericsson and Nokia provide partial adjacent evidence; Netcracker is capability-only. No exact boundary or common contract is established.
- Material gaps: Order-to-activation correlation, outcome audit dataset, file schema and analyst batch delivery remain unverified. ERO/NOK/NCK-PA-002 are shared by Activation Audit, Bulk Provisioning and the still-unreviewed Service Activation record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Ericsson / ERO-PA-002**: `partial`. Ericsson Dynamic Activation provides end-to-end activation design, execution and assurance, high-volume transaction handling with advanced error handling, and a consistency-checking tool that identifies data inconsistencies across databases.
    - Limit: Named Ericsson Dynamic Activation product evidence is qualified against the generic declared system. Activation assurance and database consistency checking do not establish an order-request outcome audit file or the declared internal-analyst batch-transfer contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Dynamic Activation: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/dynamic-activation

  - **Nokia / NOK-PA-002**: `partial`. Nokia 5529 documents advanced service-configuration consistency audits. Its separate OSS Alarm Dispatcher aggregates and formats alarms for real-time or batch dispatch to client OSS applications over XML/SOAP using TM Forum MTOSI formatting.
    - Limit: Named Nokia 5529 product evidence is qualified against the generic declared system. Configuration consistency audits and alarm dispatch do not establish an activation-outcome audit against order requests or a common internal-analyst audit-file schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5529 Access Provisioning Center: https://www.nokia.com/broadband-access/5529-access-provisioning-center/

  - **Netcracker / NCK-PA-002**: `capability_only`. Netcracker describes closed-loop fulfillment and assurance with assurance data informing automated provisioning. The Vivo case describes Activation Manager capabilities for automated service activation, fulfillment and timely SLA commitments.
    - Limit: General Netcracker convergence material and customer-specific Activation Manager case evidence is qualified against the generic declared system. These sources do not locate an explicit audit of activation outcomes against order requests or an internal-analyst batch-file contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Netcracker service fulfillment and assurance convergence; Netcracker Vivo Activation Manager case: https://netcracker.com/blog/view-all/the-convergence-of-service-fulfillment-and-assurance-in-next-generation-oss.html; https://www.netcracker.com/news/press-releases/vivo-accelerates-service-delivery/

### Bulk Provisioning

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-bulk-provisioning`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Internal provisioning provider to internal machine consumer; located high-volume and bulk capabilities do not verify the declared fleet-parameter file direction..
- Pinned offering: Service contract of the Service Provisioning & Activation sub-system of a Telecom Operations Support System (OSS): Provisions parameter changes across element fleets.
- Protocol and contract: Ericsson describes high-throughput flow-through activation; Nokia 5529 explicitly supports granular and bulk service provisioning; Netcracker describes automated activation and fulfillment. None establishes the declared internal-machine file-transfer batch protocol for fleet parameter changes. No common fleet selector, parameter-change file schema, batch endpoint, execution status or rollback contract is established.
- Boundary identity: Bulk and high-volume provisioning capability is corroborated to different degrees, but the declared fleet-parameter file boundary identity is not verified.
- Corroboration: Ericsson and Nokia provide partial provisioning evidence; Netcracker is capability-only for the declared bulk file boundary. No exact common contract is established.
- Material gaps: Fleet scope, parameter-change schema, file-transfer mechanics, batch execution semantics and common status or rollback handling remain unverified; PA-002 is shared with Activation Audit and Service Activation.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Ericsson / ERO-PA-002**: `partial`. Ericsson Dynamic Activation describes rapid flow-through provisioning, high-throughput and high-volume service activation, multi-vendor and multi-technology activation, and a single entry point for BSS.
    - Limit: Named Ericsson Dynamic Activation product evidence is qualified against the generic declared system. High-volume flow-through activation does not establish bulk fleet parameter changes through the declared internal-machine file-transfer batch interface. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Dynamic Activation: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/dynamic-activation

  - **Nokia / NOK-PA-002**: `partial`. Nokia 5529 explicitly supports OSS-driven and operator-driven service-provisioning requests, granular and bulk service provisioning, and high-performance provisioning throughput.
    - Limit: Named Nokia 5529 product evidence is qualified against the generic declared system. Bulk service provisioning is corroborated, but the located page does not establish fleet parameter-change files, internal-machine file transfer or a common batch schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5529 Access Provisioning Center: https://www.nokia.com/broadband-access/5529-access-provisioning-center/

  - **Netcracker / NCK-PA-002**: `capability_only`. Netcracker describes automated workflows that proceed through modern systems to VNF management and service activation. The Vivo case describes more automated service-activation capabilities with Activation Manager.
    - Limit: General Netcracker convergence material and customer-specific Activation Manager case evidence is qualified against the generic declared system. General automated activation does not establish explicit bulk provisioning across element fleets or the declared internal-machine file-transfer batch contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Netcracker service fulfillment and assurance convergence; Netcracker Vivo Activation Manager case: https://netcracker.com/blog/view-all/the-convergence-of-service-fulfillment-and-assurance-in-next-generation-oss.html; https://www.netcracker.com/news/press-releases/vivo-accelerates-service-delivery/

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://docs.oracle.com/en/industries/communications/billing-revenue/15.0/revenue-assurance/understanding-revenue-assurance-manager1.html | unavailable_or_unusable | Direct read returned only an 86-character failure shell. |
| https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/revenue-assurance/collecting-revenue-assurance-data.pdf | truncated | Automated PDF read was truncated and is not used for claim support. |
| https://docs.oracle.com/en/industries/communications/billing-revenue/15.2/set-pipeline-ratg-discg/setting-revenue-assurance-manager-pipeline-batch-rating1.html | unavailable_or_unusable | Direct read returned only an 86-character failure shell. |
| https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/brm-pdc-rest-api/op-pricing-get.html | truncated | Automated read was truncated and is not used for claim support. |
| https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/charging/generating-cdrs-external-systems.html | unavailable_or_unusable | Direct read returned only an 86-character failure shell. |
| https://docs.oracle.com/en/industries/communications/launch-cloud-service/26d/user-guide/product-offer-pricing.html | unavailable_or_unusable | Direct read returned only an 86-character failure shell. |
| https://documentation.nokia.com/html/365-372-301R10.0/365-372-301R10.0/dmxplore-uog-task8-5.html | unavailable_or_unusable | Direct read returned only an 86-character failure shell. |
| https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/3HE18989AAABTQZZA_V1_NSP%2023.8%20Service%20Fulfillment%20Application%20Help.pdf | truncated | Automated NSP 23.8 PDF read was truncated and is not used for claim support. |
| https://support.huawei.com/enterprise/en/doc/EDOC1100192921/fd7545bb/performance-monitoring | unavailable_or_unusable | Direct read returned no usable page content. |
| https://support.huawei.com/enterprise/en/doc/EDOC1100044378/97a0716c/setting-remote-alarm-or-event-notification | unavailable_or_unusable | Direct read returned no usable page content. |
| https://support.huawei.com/enterprise/en/doc/EDOC1000178166/c51fdc9c/example-for-implementing-esight-based-zero-touch-provisioning-for-the-campus-headquarters | unavailable_or_unusable | Direct read returned no usable page content. |
| https://carrier.huawei.com/en/technical-topics/service/SolutionTopic/OSS/OSS1 | unavailable_or_unusable | Direct read returned 404 Not Found. |
| https://www.netcracker.com/insights/general/what-provisioning-means-in-next-gen-oss.html | unavailable_or_unusable | Direct read returned 404 Not Found. |
| https://pages.netcracker.com/rs/937-BYM-547/images/Netcracker_active_resource_inventory_on_AWS.pdf | truncated | Automated PDF read was truncated and is not used for claim support. |
| https://carrier.huawei.com/en/products/fixed-network/single-oss/imanager-u2000 | unavailable_or_unusable | Direct read returned 404 Not Found. |
| https://info.support.huawei.com/hedex/api/pages/EDOC1100413634/FEN1022J/03/resources/en-us_topic_0160002008.html | unavailable_or_unusable | Direct read returned no usable page content. |
| https://carrier.huawei.com/~/media/CNBG/Downloads/Services/SolutionTopic/oss/HUAWEI_MV_OSS-GLOBAL_CASE_STORIES1.pdf | unavailable_or_unusable | Direct read returned 404 Not Found. |
| https://info.support.huawei.com/storage/docs/en-us/dorado-6.0.1/performance-monitoring-guide/perf_config_target.html | unavailable_or_unusable | Retrieved content was garbled base64-like text and is not reliable claim evidence. |
| https://docs.oracle.com/cd/E70765_01/doc.113/e70766/cpt_chrg.htm | truncated | Automated read was truncated and is not used for claim support. |
| https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/charging/ece-implementing-charging.pdf | truncated | Automated PDF read was truncated and is not used for claim support. |

## Source appendix

- https://www.amdocs.com/products-services/kenan
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/billing
- https://docs.oracle.com/cd/E16754_01/doc.75/e16713/rev_understanding.htm
- https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-bills-invoice-id-get.html
- https://www.amdocs.com/sites/default/files/2018-02/amdocs-revenue-guard-brochure-feb18.pdf
- https://www.ericsson.com/en/blog/2020/9/an-ai-use-case-for-reducing-revenue-leakages
- https://www.amdocs.com/products-services/bss-oss/monetization/charging
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-iq-statistics
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/network-management-and-automation/ericsson-network-manager
- https://www.nokia.com/asset/i/184451/
- https://www.huawei.com/en/huaweitech/publication/75/next-gen-oss-unleashing-network-potential
- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/dynamic-activation
- https://www.nokia.com/broadband-access/5529-access-provisioning-center/
- https://netcracker.com/blog/view-all/the-convergence-of-service-fulfillment-and-assurance-in-next-generation-oss.html
- https://www.netcracker.com/news/press-releases/vivo-accelerates-service-delivery/

## Coverage and handoff

Coverage becomes 148 reviewed / 479 unreviewed / 444 vendor-source rows. T3 is 47/51 with four remaining; BSS is 28/28 and OSS is 19/23. Batch 22 should review only the final four OSS provisioning records after updated main and green CI are confirmed. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
