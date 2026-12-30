# CR-024 Tranche 3 batch 22 findings: final OSS provisioning and activation boundaries

Review date: 2026-12-30. Scope: Telecom OSS Tranche 3 batch 22: network element configuration, provisioning rollback, provisioning validation, service activation.

## Scope and method

This batch reviews 4 pinned interface records and 12 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers all 51 pinned T3 interfaces, 153 external-reference rows and 96 unique identifiers. The batch contains 12 vendor rows but 12 unique declared identifiers. Ratings are 5 partial / 7 capability_only / 0 unsupported / 0 exact_boundary. Every cited vendor claim comes from a saved full first-party read. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- ERO/NOK/NCK-PA-002 complete a three-record identifier-collision review across Activation Audit, Bulk Provisioning and Service Activation. The collision requires class-wide owner/maintainer remediation, not silent identifier rewriting.
- No saved full first-party read establishes explicit failed-provisioning rollback through the declared internal-machine REST request-response boundary. Ericsson error handling, Nokia provisioning and audits, and Netcracker workflow automation remain capability-only for that record.
- Netcracker API Management describes rollback for API updates and automated API testing and validation (https://netcracker.com/portfolio/products/netcracker-api-management-and-integration.html). Those API-lifecycle mechanics are not provisioning rollback or service-configuration prerequisite validation and are not used to fill those boundary gaps.
- Cradlepoint provides explicit product-specific eSIM activation HTTP operations and preview validation. This is qualified against the generic Ericsson OSS & Network Management reference and does not establish a common subscriber-profile activation contract.
- Two unavailable Netcracker reads and five truncated Nokia reads are excluded from claim support. No missing operation, schema or capability is inferred from those exclusions.

## Record assessments

### Network Element Configuration

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-network-element-configuration`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal provisioning provider to internal machine consumer; located product request mechanisms do not verify one declared REST configuration direction..
- Pinned offering: Aggregated service contract of the Service Provisioning & Activation sub-system of a Telecom Operations Support System (OSS): Configure services on network elements.
- Protocol and contract: Ericsson describes resource activation and configuration with logical abstraction and minimal northbound parameters. Nokia Net-Net EMS documents a SOAP/XML client-server API that accepts and responds to requests to read or update configuration data and apply configurations to SBCs. Netcracker describes general zero-touch provisioning orchestration. None establishes the declared common REST operation. No common network-element selector, configuration request or response schema, REST resource, error model or acknowledgement contract is established.
- Boundary identity: Network configuration capability is corroborated, but product-specific SOAP, HTTP and general orchestration mechanics do not verify one REST boundary identity.
- Corroboration: Ericsson and Nokia provide partial product-specific configuration evidence; Netcracker is capability-only. No exact common contract is established.
- Material gaps: The REST resource, network-element scope, configuration payload, response and common error semantics remain unverified; PA-001 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Ericsson / ERO-PA-001**: `partial`. Ericsson Dynamic Activation provides resource activation and resource configuration through automated provisioning, logical network abstraction and a minimal set of parameters to northbound systems. The overview describes pre-verified provisioning for Ericsson 2G/3G/4G/IMS/Charging and dual-mode 5G core solutions.
    - Limit: Named Ericsson Dynamic Activation product and conceptual provisioning overview evidence is qualified against the generic declared system. These capabilities do not establish an operation-level REST network-element configuration resource, request/response schema or generic declared-system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Dynamic Activation; Ericsson automated provisioning overview: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/dynamic-activation; https://www.ericsson.com/en/blog/2019/8/why-is-automated-provisioning-so-important

  - **Nokia / NOK-PA-001**: `partial`. The Net-Net EMS SOAP/XML Provisioning API uses a client/server model. The EMS server accepts and responds to client requests to read and update configuration data in the EMS database or apply configurations to Net-Net Session Border Controllers.
    - Limit: Dated Acme Packet Net-Net EMS release 6.0 product evidence is qualified against the generic declared system. The explicit SOAP/XML request-response mechanism does not establish the declared REST protocol, a current generic Nokia contract or a common network-element configuration schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Net-Net EMS SOAP/XML Provisioning API User Guide Release 6.0: https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/420007160REV.1.0.0_V1_Net-Net_EMS_6.0_SOAP_XML_Provisioning_API_User_Guide.pdf.pdf

  - **Netcracker / NCK-PA-001**: `capability_only`. Netcracker describes service orchestration at machine-processing speeds and a zero-touch workflow from order management so provisioning, activation and optimization tasks can be performed for new or changing digital services.
    - Limit: General Netcracker OSS workflow material evidence is qualified against the generic declared system. General provisioning orchestration does not locate an explicit network-element configuration REST operation or common request/response schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Netcracker OSS workflow automation overview: https://netcracker.com/blog/view-all/oss-workflow-automation-is-critical-to-realizing-roi-models-in-sdn-nfv.html

### Provisioning Rollback

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-provisioning-rollback`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal provisioning provider to internal machine consumer; located error-handling and provisioning capabilities do not verify a declared REST rollback direction..
- Pinned offering: Aggregated service contract of the Service Provisioning & Activation sub-system of a Telecom Operations Support System (OSS): Roll back failed provisioning transactions.
- Protocol and contract: Ericsson documents advanced error handling and consistency checking. Nokia documents service provisioning, mass-configuration changes and consistency audits. Netcracker documents zero-touch provisioning workflows. No saved full first-party read establishes an explicit failed-provisioning rollback operation through the declared REST boundary. No common rollback request, transaction or checkpoint reference, compensation schema, REST resource, rollback status or error contract is established.
- Boundary identity: Adjacent error-handling and provisioning capabilities do not establish the boundary identity of rolling back failed provisioning transactions.
- Corroboration: All three publishers are capability-only for the declared rollback boundary. No exact boundary or common contract is established.
- Material gaps: Explicit provisioning rollback semantics, transaction correlation, compensation or checkpoint behavior, REST operation and common status model remain unverified; PA-004 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Ericsson / ERO-PA-004**: `capability_only`. Ericsson Dynamic Activation describes a high-performance engine for high-volume transactions with high availability and advanced error handling. Its consistency-checking tool identifies data inconsistencies across databases.
    - Limit: Named Ericsson Dynamic Activation product evidence is qualified against the generic declared system. Advanced error handling and consistency checking do not establish explicit rollback of failed provisioning transactions or a REST rollback operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Dynamic Activation: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/dynamic-activation

  - **Nokia / NOK-PA-004**: `capability_only`. Nokia 5529 describes OSS-driven and operator-driven service-provisioning requests, granular and bulk provisioning, targeted mass-configuration changes and advanced service-configuration consistency audits.
    - Limit: Named Nokia 5529 product evidence is qualified against the generic declared system. These provisioning and audit capabilities do not establish failed-transaction rollback. Truncated Nokia NSP and NETCONF reads are excluded and do not support a rollback claim. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5529 Access Provisioning Center: https://www.nokia.com/broadband-access/access-management-system/5529-access-provisioning-center/

  - **Netcracker / NCK-PA-004**: `capability_only`. Netcracker describes zero-touch provisioning workflows from order management and machine-speed service orchestration for activation and optimization tasks.
    - Limit: General Netcracker OSS workflow material evidence is qualified against the generic declared system. General workflow automation does not establish failed-provisioning rollback. Netcracker API Management rollback concerns API updates and is not used as provisioning-rollback evidence. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Netcracker OSS workflow automation overview: https://netcracker.com/blog/view-all/oss-workflow-automation-is-critical-to-realizing-roi-models-in-sdn-nfv.html

### Provisioning Validation

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-provisioning-validation`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal provisioning provider to internal machine consumer; located preview, audit and workflow capabilities do not verify one declared REST prerequisite-validation direction..
- Pinned offering: Aggregated service contract of the Service Provisioning & Activation sub-system of a Telecom Operations Support System (OSS): Validate service configuration prerequisites.
- Protocol and contract: Ericsson Cradlepoint documents an eSIM profile activation API with validation, preview and execution operations. Nokia 5529 documents service-configuration consistency audits. Netcracker describes zero-touch provisioning workflows. These product-specific or general capabilities do not establish a common service-configuration prerequisite validation contract. No common prerequisite rule set, validation request, configuration reference, REST resource, validation-result schema or error contract is established.
- Boundary identity: Validation-related capabilities are present, but eSIM preview, post-configuration consistency audit and general workflow automation are not one declared prerequisite-validation boundary.
- Corroboration: Ericsson provides partial product-specific validation and execution evidence; Nokia and Netcracker are capability-only. No exact common contract is established.
- Material gaps: Prerequisite semantics, configuration scope, validation request and result schemas, REST operation and common errors remain unverified; PA-003 identifiers are unique to this record.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Ericsson / ERO-PA-003**: `partial`. The Cradlepoint NetCloud Manager API v3 Beta esim_profile_activations endpoint performs validation and execution related to activating carrier profiles on eSIMs. It documents GET operations for activation jobs, POST execution with a preview option and PUT execution of an operation set to preview.
    - Limit: Named Cradlepoint eSIM product and API v3 Beta release evidence is qualified against the generic declared system. These eSIM activation preview and validation operations do not establish generic service-configuration prerequisite validation, the declared Ericsson OSS and Network Management system contract or a common REST schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Cradlepoint NetCloud Manager API v3 Beta: eSIM profile activations: https://cradlepoint.ericsson.com/developer/api/esim-profile-activations/

  - **Nokia / NOK-PA-003**: `capability_only`. Nokia 5529 describes advanced service-configuration consistency audits alongside OSS-driven and operator-driven service-provisioning requests.
    - Limit: Named Nokia 5529 product evidence is qualified against the generic declared system. Configuration consistency audits do not establish pre-provisioning prerequisite validation or the declared internal-machine REST request-response operation. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5529 Access Provisioning Center: https://www.nokia.com/broadband-access/access-management-system/5529-access-provisioning-center/

  - **Netcracker / NCK-PA-003**: `capability_only`. Netcracker describes zero-touch provisioning workflows from order management and machine-speed service orchestration for new or changing digital services.
    - Limit: General Netcracker OSS workflow material evidence is qualified against the generic declared system. General workflow automation does not locate explicit service-configuration prerequisite validation. Netcracker API testing and validation concerns API lifecycle quality and is not used as that missing operation evidence. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Netcracker OSS workflow automation overview: https://netcracker.com/blog/view-all/oss-workflow-automation-is-critical-to-realizing-roi-models-in-sdn-nfv.html

### Service Activation

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-service-activation`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Internal activation provider to internal machine consumer; located activation requests and product HTTP operations do not verify one common subscriber-profile REST direction..
- Pinned offering: Aggregated service contract of the Service Provisioning & Activation sub-system of a Telecom Operations Support System (OSS): Activate service features per subscriber profile.
- Protocol and contract: Ericsson Dynamic Activation describes real-time network and service activation requests, while Cradlepoint documents product-specific GET, POST and PUT eSIM activation jobs. Nokia documents web-service provisioning requests and a SOAP/XML configuration API. Netcracker describes general workflows and a customer-specific mobile activation case. No common REST contract is established. No common subscriber-profile reference, service-feature activation request, REST resource, activation-job response, status model or error schema is established.
- Boundary identity: Service-activation capability is corroborated, but general activation requests, eSIM jobs, SOAP provisioning and customer-case evidence do not verify one declared REST boundary identity.
- Corroboration: Ericsson and Nokia provide partial product-specific evidence; Netcracker is capability-only. No exact common contract is established.
- Material gaps: The common subscriber-profile and service-feature schema, REST operation, activation status model and errors remain unverified. ERO/NOK/NCK-PA-002 complete a three-record collision review across Activation Audit, Bulk Provisioning and Service Activation in batches 21-22.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Ericsson / ERO-PA-002**: `partial`. Ericsson Dynamic Activation describes real-time responses to network and service activation requests on a single platform, high-throughput activation and a single entry point for BSS. Cradlepoint NetCloud Manager API v3 Beta documents GET, POST and PUT operations for eSIM profile activation jobs, including preview validation and execution.
    - Limit: Named Ericsson Dynamic Activation and Cradlepoint eSIM product/API release evidence evidence is qualified against the generic declared system. General activation requests and product-specific eSIM HTTP jobs do not establish the generic declared-system REST contract for activating service features per subscriber profile. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Ericsson Dynamic Activation; Cradlepoint NetCloud Manager eSIM profile activations API: https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/dynamic-activation; https://cradlepoint.ericsson.com/developer/api/esim-profile-activations/

  - **Nokia / NOK-PA-002**: `partial`. Nokia 5529 supports OSS-driven and operator-driven service-provisioning requests with a web-services-based OSS interface. The Net-Net EMS SOAP/XML API accepts and responds to client requests to apply configurations to Net-Net Session Border Controllers.
    - Limit: Named Nokia 5529 and dated Acme Packet Net-Net EMS release 6.0 product evidence evidence is qualified against the generic declared system. Web-service provisioning and SOAP/XML configuration requests do not establish the declared REST operation or a common subscriber-profile service-activation schema. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Nokia 5529 Access Provisioning Center; Net-Net EMS SOAP/XML Provisioning API User Guide: https://www.nokia.com/broadband-access/access-management-system/5529-access-provisioning-center/; https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/420007160REV.1.0.0_V1_Net-Net_EMS_6.0_SOAP_XML_Provisioning_API_User_Guide.pdf.pdf

  - **Netcracker / NCK-PA-002**: `capability_only`. Netcracker describes zero-touch workflows from order management for activation and optimization. The Vivo customer case describes standardized provisioning and activation for B2B and B2C mobile services.
    - Limit: General Netcracker workflow material and customer-specific Vivo case evidence is qualified against the generic declared system. General automation and the customer case do not locate an explicit REST activation operation, subscriber-profile request schema or generic declared-system contract. Suite-wide, current-release and cross-vendor proof is not inferred.
    - Source: Netcracker OSS workflow automation; Netcracker Vivo service-management expansion: https://netcracker.com/blog/view-all/oss-workflow-automation-is-critical-to-realizing-roi-models-in-sdn-nfv.html; https://www.netcracker.com/news/press-releases/vivo-expands-netcrackers-service-management-as-part-of-large-scale-digital-transformation

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/420007360REV.1.0.0_V1_Net-Net_EMS_6.0_4000_SOAP_XML_Provisioning_API_Parameter_Guide.pdf.pdf | truncated | Automated PDF read was truncated and is not used for claim support. |
| https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/3HE18124AAADTQZZA_V1_NSP%2022.9%20Device%20Administrator | truncated | Automated NSP 22.9 PDF read was truncated and is not used for claim support. |
| https://netcracker.com/portfolio/solutions/automated-operations-and-orchestration/open-vran-domain-orchestration.html | unavailable_or_unusable | Direct read failed and returned no usable page content. |
| https://netcracker.com/insights/general/what-provisioning-means-in-next-gen-oss.html | unavailable_or_unusable | Direct read returned 404 Not Found. |
| https://documentation.nokia.com/html/0_add-h-f/93-0071-HTML/7750_SR_OS_System_Management_Guide/NETCONF-Intro.html | truncated | Automated NETCONF page read was truncated and is not used for rollback or configuration claims. |
| https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/3HE16070AAADTQZZA_V1_NSP%2020.11%20Service%20Fulfillment%20Application%20Help.pdf | truncated | Automated NSP 20.11 PDF read was truncated and is not used for validation or activation claims. |
| https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/3HE18124AAAETQZZA_V1_NSP%2022.11%20Device%20Administrator%20Application%20Help.pdf | truncated | Automated NSP 22.11 PDF read was truncated and is not used for rollback or configuration claims. |

## Source appendix

- https://www.ericsson.com/en/portfolio/cloud-software-and-services/cloud-core/communication-services-udm-and-exposure/cloud-udm--activation/dynamic-activation
- https://www.ericsson.com/en/blog/2019/8/why-is-automated-provisioning-so-important
- https://documentation.nokia.com/cgi-bin/dbaccessfilename.cgi/420007160REV.1.0.0_V1_Net-Net_EMS_6.0_SOAP_XML_Provisioning_API_User_Guide.pdf.pdf
- https://netcracker.com/blog/view-all/oss-workflow-automation-is-critical-to-realizing-roi-models-in-sdn-nfv.html
- https://www.nokia.com/broadband-access/access-management-system/5529-access-provisioning-center/
- https://cradlepoint.ericsson.com/developer/api/esim-profile-activations/
- https://www.netcracker.com/news/press-releases/vivo-expands-netcrackers-service-management-as-part-of-large-scale-digital-transformation

## Coverage and handoff

Coverage becomes 152 reviewed / 475 unreviewed / 456 vendor-source rows. T3 is complete at 51/51; BSS is 28/28 and OSS is 23/23. Batch 23 should review the first six T4 mobile core and RAN records after updated main and green CI are confirmed. Batches 23-29 cover all 42 T4 records; no batch 30 is authorized. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
