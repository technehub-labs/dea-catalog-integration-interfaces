# CR-024 Trouble Ticketing Interface evidence review

## Scope and pinned binding

This tranche reviews the service-bound interface:

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-trouble-ticketing`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-fault-management-service-assurance-trouble-ticketing`
- Exposure relationship: `rel:if-0576-exposes`
- Declared systems: Ericsson OSS & Network Management, Nokia and Huawei.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `rest-api`, `internal-application` and `request-response`; it is `active/proposed`. The bound ISS service is also `active/proposed`, with `service_contract.contract_status: published`. Its offering is: “Opens and tracks trouble tickets for network faults.” Its declared consumers are internal OSS applications.

The pinned ISS service record lists this interface in `exposed_via`. The pinned Integration Interface relationship registry contains active `rel:if-0576-exposes` from the Trouble Ticketing Service to this interface. The binding is consistent across the interface, service and relationship registry. It establishes association and exposure, not a complete API contract or production admission.

## Vendor evidence findings

### Ericsson OSS & Network Management

Ericsson's trouble-ticketing article describes a lifecycle from issue report through ticket categorization, assignment, triage, work-log updates and closure. It also describes a REST integration in which a client passes ticket information to a prediction endpoint and receives resolution recommendations, with a feedback endpoint for verified outcomes. Ericsson Expert Analytics can identify subscriber-impacting events and trigger a next-best action such as a trouble ticket.

This supports ticket lifecycle and REST-based recommendation/feedback integration. The documented REST API is an ML recommender interface, not a canonical ticket create/read/update/close API. The current product page does not publish a ticket-management schema, lifecycle state model or exact REST endpoints for the declared boundary.

### Nokia

Nokia NSP documents public REST APIs for OSS clients, RESTCONF for state notifications, Kafka for event/alarm notifications and programmable fault-management APIs. NSP service management supports service creation, lifecycle history and workflow execution.

The reviewed public documentation does not identify a trouble-ticket entity or ticket create/update/assignment/closure API. Generic REST object CRUD, fault-management APIs and service workflows do not prove the declared Trouble Ticketing Service contract. Ticket lifecycle, work-log, SLA, assignment and resolution schemas remain unsubstantiated.

### Huawei

Huawei SmartCare SOC describes automatic trouble-ticket creation when its Smart Fault Decision Tree cannot find a satisfactory resolution. Huawei OSS case studies describe multi-vendor fault management, trouble-ticket process standardization, work-order/field-dispatch integration and ticket-driven fault-resolution workflows.

This supports ticket creation and operational workflow capability. The reviewed public sources do not publish the exact REST API, ticket resource schema, status transitions, assignment model, work-log format, SLA fields, idempotency or error semantics. The case studies are deployment examples, not reusable API specifications.

## Cross-vendor and boundary assessment

The three declared vendors support operational trouble-ticket capability, but the public evidence differs materially:

- Ericsson documents ticket lifecycle and a REST-based resolution recommender/feedback interface, not a canonical ticket resource API.
- Nokia documents generic OSS REST and fault-management APIs, but the reviewed sources do not substantiate a trouble-ticket entity or lifecycle endpoint.
- Huawei documents automatic ticket creation and ticket-driven fault-resolution workflows, but not the public API contract.

The published service contract says “Opens and tracks trouble tickets for network faults.” It does not define ticket operations, resource identity, state transitions, assignment, work logs, SLA handling or system-of-record behavior. The interface's `rest-api` and `request-response` classification is therefore not enough to establish a substitutable contract. The evidence supports the business capability, not one shared REST ticket-management API or lifecycle model.

The service binding and active exposure relationship are correct. They do not establish that materially different vendor offerings expose the same request/response boundary. The substitutability assertion is therefore not independently substantiated at the technical API level.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Specify ticket resource identity and create/read/update/close or transition operations.
2. Define request/response schemas, source alarm/incident references, fault context, category, priority and severity.
3. Define assignment, ownership, escalation, status transitions, reopen/closure, work logs and attachments.
4. Define SLA clocks, resolution codes, root-cause fields, duplicate/merge behavior and idempotency.
5. Define whether the OSS or an external ITSM platform is the system of record, including synchronization and conflict handling.
6. Specify pagination, filtering, notifications, authentication, authorization, errors, partial failures, retry behavior and audit lineage.
7. Map each vendor product endpoint and ticket lifecycle to the exact contract. If offerings are workflow-only or depend on separate ITSM products, narrow the boundary or split ticket creation from ticket tracking.

## Governance posture

This assessment is limited to the immutable source revisions listed above. It does not change the Integration Interface record, ISS service record, lifecycle state, approval state or exposure relationship. The reviewer recommendation is not an owner decision. The interface and service remain `active/proposed`; owner admission remains controlled by [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

Vendor evidence register: `vendor-source-evidence-trouble-ticketing-pilot.csv`.

Interface assessment register: `interface-boundary-assessment-trouble-ticketing-pilot.csv`.
