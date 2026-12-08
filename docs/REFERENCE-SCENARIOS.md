# Applied Integration Interface Reference Scenarios

This document applies the catalogue's records, bindings, typed relationships, classifications and evidence rules to concrete architecture questions. Each scenario is grounded in the checked-in catalogue population and, where relevant, the pinned source records from the Information System Services (ISS) and Application Components (ISC) catalogues.

The scenarios demonstrate what can be concluded from the governed assets and where an analyst must stop. They are not runtime observations, deployment inventories or API specifications.

## Evidence and interpretation conventions

The following distinctions apply throughout:

- **Record fact**: a field present in an admitted Integration Interface record or a referenced source record.
- **Asserted relationship**: a typed edge present in `relationships/v1-alpha/relationships.yaml`.
- **Derived conclusion**: a conclusion reached by joining or analysing those governed facts.
- **Not established**: a proposition for which this catalogue does not provide an asserted relationship or operational evidence.

A record's `service_binding` or `component_binding` is a cross-catalogue pointer. The registry's `dea:exposes` entry is the typed relationship assertion. A defensible analysis checks both.

## Scenario 1. Trace a service contract to its integration boundary

**Architecture question:** A change is proposed to the BIN & Account Range Resolution Service. Which Integration Interface record is explicitly exposed by that service, and what evidence supports the link?

### Source evidence

| Artefact | Governed value |
|---|---|
| ISS service ID | `dea:information-system-service-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution` |
| ISS service name | BIN & Account Range Resolution Service |
| ISS `exposed_via` | `dea:integration-interface-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution` |
| IFI record | [BIN & Account Range Resolution Interface](../entities/v1-alpha/interfaces/card-payment-network/card-payment-network-authorization-clearing-settlement-bin-account-range-resolution/interface.yaml) |
| IFI binding | `service_binding.service_id` points to the service ID above; `binding_status: bound` |
| IFI relationship | `rel:if-0003-exposes`, source = service ID, type = `dea:exposes`, target = IFI ID |
| Relationship posture | `validity_status: active`, `effective_version: '1.0'` |

The source service record is available at the [pinned ISS commit](https://github.com/technehub-labs/dea-catalog-information-system-services/blob/99ee85017e3b1ae9e77d2f471781791ff942b8c2/entities/v1-alpha/services/card-payment-network/dea-information-system-service-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution/service.yaml). The IFI registry entry records provenance against the same pinned ISS commit.

### Trace

```mermaid
flowchart LR
    S["ISS: BIN & Account Range Resolution Service"]
    B["IFI record binding<br/>service_binding.service_id"]
    E["Registry edge<br/>rel:if-0003-exposes<br/>dea:exposes"]
    I["IFI: BIN & Account Range<br/>Resolution Interface"]

    S -->|"exposed_via"| I
    S --> B
    B -. "must agree with" .-> E
    E -->|"target_id"| I
```

### Analysis and conclusion

The ISS record declares one `exposed_via` identifier for this service. The corresponding IFI record binds back to the same service ID, and the IF relationship registry contains the matching active `dea:exposes` edge. The source record, IFI binding and typed edge therefore agree.

For a change scoped to this service contract, the catalogue identifies this one directly exposed interface as the explicit IFI impact point.

### Limits

This trace does not establish which applications currently call the interface, whether a deployed endpoint is live, what operations or schemas are in use, or which runtime components route traffic. Those questions require consumer, API-contract, deployment and operational evidence from their respective authoritative sources.

## Scenario 2. Trace a component-exposed interface

**Architecture question:** How should an architect analyse an integration boundary exposed directly by an Information System Component rather than by an Information System Service?

### Source evidence

| Artefact | Governed value |
|---|---|
| ISC component ID | `dea:information-system-component-agent-orchestrator` |
| ISC component name | Agent Orchestrator |
| IFI record | [Agent Orchestrator Internal Interface](../entities/v1-alpha/interfaces/agent-orchestration-platform/agent-orchestrator-internal/interface.yaml) |
| IFI binding | `component_binding.component_id` points to the component ID above; `binding_status: bound` |
| IFI relationship | `rel:if-0001-exposes`, source = component ID, type = `dea:exposes`, target = IFI ID |
| Classification | `rpc`, `internal-machine`, `request-response` |

The component record is available at the [pinned ISC commit](https://github.com/technehub-labs/dea-catalog-application-components/blob/1530a667a9eace490fa3344d9afa32fabfb93e64/entities/v1-alpha/components/ai-native/components/agent-orchestrator/component.yaml).

### Trace

```mermaid
flowchart LR
    C["ISC: Agent Orchestrator"]
    B["IFI component_binding.component_id"]
    R["rel:if-0001-exposes<br/>dea:exposes"]
    I["IFI: Agent Orchestrator<br/>Internal Interface"]

    C --> B
    C --> R
    R -->|"target_id"| I
    B -. "must agree with" .-> I
```

### Analysis and conclusion

The Agent Orchestrator Internal Interface is component-bound. Its record does not carry a `service_binding`; it carries exactly one `component_binding`. The relationship registry asserts that the Agent Orchestrator component exposes this interface.

This is a valid catalogue pattern, not a missing service record. An architect should preserve the component as the exposing entity and should not invent an intermediate service merely to make the record look like a service-bound example.

The IFI record describes a vendor-neutral internal agentic execution boundary. Its three external references corroborate the boundary across distinct vendor systems; they are evidence, not canonical identities or a claim that any one vendor product is the interface.

### Population context

The registry contains three component-originating `dea:exposes` assertions:

| Relationship | Exposing component | Interface target |
|---|---|---|
| `rel:if-0001-exposes` | `dea:information-system-component-agent-orchestrator` | `dea:integration-interface-agent-orchestrator-internal` |
| `rel:if-0240-exposes` | `dea:information-system-component-employee-portal-platform` | `dea:integration-interface-employee-portal-internal` |
| `rel:if-0395-exposes` | `dea:information-system-component-identity-broker` | `dea:integration-interface-identity-broker-public` |

These are the component-originating edges present in this registry population. They should not be generalized into a claim that all components expose interfaces or that the catalogue contains every possible component boundary.

## Scenario 3. Use classification to discover and compare boundaries

**Architecture question:** Can two interfaces serve the same consumer class and interaction pattern while representing different kinds of boundary?

Compare the two records already examined:

| Attribute | BIN & Account Range Resolution | Agent Orchestrator Internal |
|---|---|---|
| Binding type | Service | Component |
| Consumer class | `internal-machine` | `internal-machine` |
| Interaction pattern | `request-response` | `request-response` |
| Interface kind | `rest-api` | `rpc` |
| Classification basis | Derived from the bound service's interaction pattern | Directly asserted and corroborated for the component-bound boundary |

### Analysis

Both records serve internal machine consumers through request-response interaction. Their interface kinds differ.

For the service-bound record, the taxonomy maps a service interaction pattern of `request-response` to the interface kind `rest-api`. For the component-bound Agent Orchestrator record, `rpc` is directly asserted and supported by the component-bound evidence.

The distinction demonstrates why classification must be interpreted together with binding type and taxonomy derivation. A query for `consumer_class = internal-machine` and `interaction_pattern = request-response` may return records with different interface kinds. That is expected, not a taxonomy defect.

### Reproducible query

From the repository root, the following query returns records matching the two shared axes and prints the binding type and interface kind for comparison:

```python
from pathlib import Path
import yaml

for path in sorted(Path("entities/v1-alpha").glob("**/interface.yaml")):
    with path.open(encoding="utf-8") as stream:
        record = yaml.safe_load(stream) or {}

    if (
        record.get("consumer_class") == "internal-machine"
        and record.get("interaction_pattern") == "request-response"
    ):
        binding_type = (
            "service" if record.get("service_binding")
            else "component" if record.get("component_binding")
            else "unbound"
        )
        print(
            record.get("id"),
            "|", binding_type,
            "|", record.get("interface_kind"),
            "|", record.get("name"),
        )
```

This is a live query over the checked-out catalogue revision. Its output may change as governed records are added or revised; do not treat this document as a frozen enumeration of all matching records.

## Scenario 4. Conduct a bounded system-class impact scan

**Architecture question:** A programme is reviewing the Card Payment Network system class. Which Integration Interface records are in the catalogue's current scope for that class?

The [Card Payment Network class index](../entities/v1-alpha/interfaces/card-payment-network/index.yaml) declares eight records. These are eight distinct interface boundaries, not eight interfaces asserted against one common service.

| Interface record ID | Interface name |
|---|---|
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution` | BIN & Account Range Resolution Interface |
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-chargeback-representment` | Chargeback & Representment Interface |
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-clearing-file-exchange` | Clearing File Exchange Interface |
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-dispute-case-management` | Dispute Case Management Interface |
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-interchange-scheme-fee-calculation` | Interchange & Scheme Fee Calculation Interface |
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-network-settlement-obligation` | Network Settlement Obligation Interface |
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-settlement-reconciliation` | Settlement Reconciliation Interface |
| `dea:integration-interface-card-payment-network-authorization-clearing-settlement-transaction-authorization` | Transaction Authorization Interface |

### Analysis procedure

1. Read the class index and capture its eight canonical interface IDs.
2. Resolve each ID to its individual IFI record.
3. Read the binding type and canonical source ID from each record.
4. Find the corresponding `dea:exposes` assertion in the relationship registry.
5. Resolve each service or component source against the appropriate pinned snapshot.
6. Inspect lifecycle, approval posture, classification and evidence for each record.
7. Record the results as a bounded catalogue impact set, then augment them with consumer, API-contract, runtime and deployment evidence as required by the change.

The index defines the catalogue's current system-class grouping. It does not prove that the eight boundaries exhaust every deployed integration in a real Card Payment Network environment.

### Query the class index

```python
from pathlib import Path
import yaml

index_path = Path(
    "entities/v1-alpha/interfaces/card-payment-network/index.yaml"
)
with index_path.open(encoding="utf-8") as stream:
    index = yaml.safe_load(stream) or {}

print("System class:", index["system_class"])
print("Declared records:", index["record_count"])

for interface_id in index["interface_ids"]:
    print(interface_id)
```

## Scenario 5. Separate lifecycle posture from approval posture

**Architecture question:** Does an IFI record marked `lifecycle_status: active` necessarily have approved governance status?

No. The two fields answer different questions.

The BIN & Account Range Resolution Interface and Agent Orchestrator Internal Interface records both carry:

- `lifecycle_status: active`;
- `governance.approval_status: proposed`;
- `service_binding.binding_status: bound` or `component_binding.binding_status: bound`, respectively.

This combination is present in the current source records. It should be reported as written, not silently normalized to "approved" because the lifecycle state is active.

| Field | What it describes | What it does not establish |
|---|---|---|
| `lifecycle_status` | Semantic lifecycle state of the catalogue record | Formal governance approval or live deployment |
| `governance.approval_status` | Approval posture recorded by governance | Runtime availability |
| Binding `binding_status` | State of the record's binding to its exposing service or component | Approval of the IFI record or deployment of the source |
| Relationship `validity_status` | Validity posture of the typed relationship assertion | Whether consumers are currently using the interface |

For assurance, architecture review and procurement use, report these dimensions separately. If the approval posture is material to a decision, obtain clarification through the catalogue's governance process rather than inferring approval from lifecycle or relationship status.

## Consolidated analysis pattern

The scenarios can be applied through a common sequence:

```mermaid
flowchart TD
    Q["Architecture or change question"]
    S["Identify canonical service or component ID,<br/>or classification/system-class criteria"]
    R["Locate matching IFI records"]
    B["Check exactly one record binding"]
    E["Verify dea:exposes registry assertion"]
    P["Resolve source against pinned ISS/ISC snapshot"]
    G["Inspect lifecycle, approval, evidence and provenance"]
    C["State bounded conclusion and limitations"]
    O["Augment with API, consumer, runtime<br/>and operational sources where needed"]

    Q --> S --> R --> B --> E --> P --> G --> C --> O
```

A useful analysis output should include:

1. The question and scope of the investigation.
2. The catalogue revision and pinned snapshot commits used.
3. Canonical source and target identifiers.
4. The matching IFI records and typed relationship assertions.
5. Classification, lifecycle, approval and evidence observations.
6. The conclusion supported by those facts.
7. Inferred associations, unresolved links and operational evidence still required.

## What these scenarios do not establish

The Integration Interface catalogue is not a live integration monitoring or endpoint discovery system. The scenarios do not establish:

- named consuming applications, partners or users;
- API operations, payload schemas, protocol versions or endpoint URLs;
- deployed gateways, brokers, adapters or runtime routes;
- production availability, traffic, latency, error rates or usage;
- a complete inventory of all interfaces in a deployed enterprise;
- API contract-to-interface assertions unless separately present in the API catalogue's governed relationship data.

Use the owning catalogues and operational sources for those facts. Preserve the distinction between an asserted OpenDEA relationship and an analytical hypothesis that requires corroboration.

## Related material

- [Conceptual Model](./CONCEPTUAL-MODEL.md)
- [Catalogue Exploration and Practical Usage](./EXPLORATION-AND-USAGE.md)
- [Foundations](./FOUNDATIONS.md)
- [Taxonomy](./TAXONOMY.md)
- [Record Standard](./RECORD-STANDARD.md)
- [Relationship registry](../relationships/v1-alpha/relationships.yaml)
- [Pinned ISS and ISC target snapshots](./is-semantic-architecture/target-id-snapshots.yaml)
