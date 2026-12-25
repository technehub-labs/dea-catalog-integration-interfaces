# CR-024 Field Dispatch Interface evidence review

## Scope and pinned binding

This tranche reviews the service-bound interface:

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-field-dispatch`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-fault-management-service-assurance-field-dispatch`
- Exposure relationship: `rel:if-0574-exposes`
- Declared systems: Ericsson OSS & Network Management, Nokia and Huawei.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `rest-api`, `internal-application` and `request-response`; it is `active/proposed`. The bound ISS service is also `active/proposed`, with `service_contract.contract_status: published`. Its offering is: “Dispatch field teams for network repairs.” Its declared consumers are internal OSS applications.

The pinned ISS service record lists this interface in `exposed_via`. The pinned Integration Interface relationship registry contains active `rel:if-0574-exposes` from the Field Dispatch Service to this interface. The binding is consistent across the interface, service and relationship registry. It establishes association and exposure, not a complete dispatch contract or production admission.

## Vendor evidence findings

### Ericsson OSS & Network Management

Ericsson's Network Service Operations and Optimization and Managed Network Services materials describe multi-vendor telecom network and field operations. The portfolio describes operational workflows, reduced work orders and truck rolls, faster restoration and more focused field-force activity.

This supports telecom field-operations capability. It does not document a Field Dispatch REST API, dispatch request/response schema, work-order assignment operations, workforce/resource identifiers, scheduling constraints, acknowledgement or state-transition contract. Managed-services delivery capability is not proof of a vendor-neutral API exposed by the OSS service.

### Nokia

Nokia's Field Intelligence and Sustainability Services solution brief describes unified automation for field workflows, pre- and post-dispatch workforce management, smart dispatching, and SLA oversight/performance reporting.

This supports managed field-dispatch capability and workforce management. It does not establish an NSP or OSS REST interface for dispatching field teams, public operation names, request/response models, work-order lifecycle, assignment/acceptance semantics or integration ownership. The described offering is a field operations service portfolio, not a published API contract.

### Huawei

Huawei's OSS Integration Service describes Workforce Management for telecommunications field maintenance. It includes visual management of tasks, engineers, sites and vehicles, GIS/mobile technology, and assignment of the right engineer to the right job at the right time and place.

This supports telecom field-maintenance dispatch and workforce allocation. It does not publish a REST API contract, dispatch operations, task/work-order schemas, resource qualification model, scheduling/acceptance transitions, error handling or delivery guarantees. Capability evidence is not technical boundary evidence.

## Cross-vendor and boundary assessment

The three vendors substantiate a recognisable telecom field operations and workforce dispatch capability. The evidence is materially weaker than the catalogue's technical claim:

- Ericsson describes field operations and work-order/field-force optimisation.
- Nokia describes pre/post-dispatch workforce management and smart dispatching.
- Huawei describes task, engineer, site and vehicle management with field-maintenance assignment.

None of the reviewed first-party sources establishes a common REST API exposed to internal OSS applications. None specifies the operations, work-item schema, resource model, assignment lifecycle, scheduling semantics or error/acknowledgement contract. The vendor evidence therefore supports the business capability but not the declared technical boundary.

The interface record's prose states that the substitutability test passes. That assertion is not independently substantiated by the cited vendor evidence. The pinned service/interface binding and exposure relationship are correct, but those checks do not prove API-level substitutability.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Define the dispatchable work item and its source-of-truth relationship to trouble tickets/work orders.
2. Define fault, site and network-resource references; priority; skills/certifications; crew and geographic eligibility.
3. Define workforce availability, scheduling and assignment strategy.
4. Specify assignment, offer, acceptance/rejection, reassignment, cancellation and escalation transitions.
5. Define travel, arrival and completion states, completion evidence, parts/equipment and safety prerequisites.
6. Specify API operations and request/response schemas, idempotency, concurrency, error handling, authorization and audit lineage.
7. Clarify whether the intended boundary is a REST command API, work-order exchange or WFM integration. Distinguish the OSS service boundary from vendor-managed field operations and any separate WFM system of record.

## Governance posture

This assessment is limited to the immutable source revisions listed above. It does not change the Integration Interface record, ISS service record, lifecycle state, approval state or exposure relationship. The reviewer recommendation is not an owner decision. The interface and service remain `active/proposed`; owner admission remains controlled by [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

Vendor evidence register: `vendor-source-evidence-field-dispatch-pilot.csv`.

Interface assessment register: `interface-boundary-assessment-field-dispatch-pilot.csv`.
