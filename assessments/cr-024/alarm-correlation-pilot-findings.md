# CR-024 Alarm Correlation Interface evidence review

## Scope and pinned binding

This tranche reviews the service-bound interface:

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-alarm-correlation`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-fault-management-service-assurance-alarm-correlation`
- Exposure relationship: `rel:if-0572-exposes`
- Declared systems: Ericsson OSS & Network Management, Nokia and Huawei.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `rest-api`, `internal-machine` and `request-response`; it is `active/proposed`. The bound ISS service is also `active/proposed`, with `service_contract.contract_status: published`. Its offering is: “Correlate alarms into service incidents.” Its declared consumers are internal machines and integrations of the Telecom Operations Support System.

The pinned ISS service record lists this interface in `exposed_via`. The pinned Integration Interface relationship registry contains active `rel:if-0572-exposes` from the Alarm Correlation Service to this interface. The binding is consistent across the interface, service and relationship registry. It establishes association and exposure, not a complete API contract or production admission.

## Vendor evidence findings

### Ericsson OSS & Network Management

Ericsson Expert Analytics describes near-real-time multivendor and cross-domain analytics that correlate metrics and events from network nodes, probes, devices and OSS/BSS sources to prioritize and resolve subscriber-impacting events. Ericsson's NOC article describes alarm enrichment, aggregation, deduplication and correlation to group alarms into incidents and support root-cause identification.

This supports the declared correlation and incident-analysis capability. The NOC article is historical technical context, not current API documentation. The public product material reviewed does not define the exact REST API operations, request/response schema, incident identity or correlation policy semantics for this interface.

### Nokia

Nokia NSP publishes REST/RESTCONF APIs for OSS clients and Kafka notifications for network events and alarms. Its Fault Management documentation identifies REST API support for fault-management functions and alarm-correlation rules. NSP provides alarm monitoring, correlation, troubleshooting, root-cause identification and impact analysis.

This is the clearest public evidence of an API surface directly associated with fault management and alarm-correlation rules. However, the specific fault-management endpoints are documented through an installation-specific API portal and are not fully specified in the public pages reviewed. API availability depends on the deployed NSP options. The public sources do not establish the same operations, payloads or correlation semantics as Ericsson and Huawei.

### Huawei

Huawei describes alarm-correlation rules that identify root alarms and correlative alarms, group or suppress related alarms, and clear correlated alarms when the root alarm clears. Its Autonomous Driving Network overview describes open APIs through which OSS can invoke cross-domain service management, including fault-correlation analysis.

This supports the correlation function and open-API integration concept. The reviewed public sources do not publish the exact Alarm Correlation REST API endpoint, request/response schema, correlation result object, rule semantics or error model.

## Cross-vendor and boundary assessment

The three declared vendors support the broad capability of correlating alarms and identifying incidents or root causes. Their public evidence differs materially:

- Nokia provides the strongest evidence of a REST/RESTCONF API surface and fault-management correlation rules, with exact fault-management endpoints dependent on the deployed NSP installation.
- Ericsson provides near-real-time multivendor event/metric correlation and incident/root-cause analysis capability, but the reviewed public sources do not specify the declared REST API.
- Huawei documents root/correlative alarm rules and open API integration, but not the exact request/response schema.

The service contract says “Correlate alarms into service incidents.” It does not define what the caller submits, which correlation policy is applied, whether the call completes synchronously, or what incident/result object is returned. The interface's `rest-api` and `request-response` classification is therefore not enough to establish a substitutable contract. Vendor evidence supports the business capability, not one shared API operation set, input model, output schema or correlation decision semantics.

The service binding and active exposure relationship are correct. They do not establish that materially different vendor implementations expose the same request/response boundary. The substitutability assertion is therefore not independently substantiated at the technical API level.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Specify the API operations, HTTP methods, request/response schemas and versioning rules.
2. Define input alarm references, validation, time window, topology/service context and correlation policy selection.
3. Define root-cause candidates, related-alarm mapping, incident identity, confidence, impact, severity and lifecycle outputs.
4. State whether execution is synchronous or asynchronous, including completion, retrieval and notification behavior.
5. Define idempotency, duplicate request handling, pagination, filtering, errors, partial results and retry semantics.
6. Define authentication, authorization, operator/tenant isolation, audit lineage and explainability of correlation decisions.
7. Map each vendor product endpoint and correlation engine to the exact contract. If processing models or API capabilities differ materially, narrow the interface or split the service/API boundary.

## Governance posture

This assessment is limited to the immutable source revisions listed above. It does not change the Integration Interface record, ISS service record, lifecycle state, approval state or exposure relationship. The reviewer recommendation is not an owner decision. The interface and service remain `active/proposed`; owner admission remains controlled by [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

Vendor evidence register: `vendor-source-evidence-alarm-correlation-pilot.csv`.

Interface assessment register: `interface-boundary-assessment-alarm-correlation-pilot.csv`.
