# Catalogue Exploration and Practical Usage

This guide shows how to navigate, query and interpret the Integration Interface catalogue using the repository's published files. It is intended for architects, service and component owners, analysts, engineers, governance practitioners and machine consumers.

The repository is a governed data source, not a hosted query service. The examples below use the checked-in YAML and JSON assets and the Python scripts already maintained here. They do not assume a separate catalogue API, database, viewer capability or command-line application.

## 1. Choose the right starting point

| Question | Start with | What to inspect |
|---|---|---|
| What interfaces exist for a system class? | `entities/v1-alpha/interfaces/<system-class>/index.yaml` | The class index and its `interface_ids` |
| What does a particular interface mean? | Its `interface.yaml` record | Identity, description, lifecycle, classification, binding and evidence |
| Which service or component exposes it? | The record's binding and the relationship registry | `service_binding` or `component_binding`, then `dea:exposes` |
| Which interfaces use a given classification? | The records under `entities/v1-alpha/interfaces/` | `interface_kind`, `consumer_class`, `interaction_pattern` |
| What supports an entry's admission? | The record and [Record Standard](./RECORD-STANDARD.md) | `governance.source_and_evidence`, `external_references`, `metadata` |
| Can a proposed change be relied upon? | The validation scripts and CI workflow | All eight validation gates and their findings |

The system-class directory is a navigation aid. The individual `interface.yaml` record is the authoritative catalogue instance; an index is not a substitute for reading the record.

## 2. Navigate records

Records are stored using this pattern:

```text
entities/
  v1-alpha/
    interfaces/
      <system-class>/
        index.yaml
        <interface-record-slug>/
          interface.yaml
```

For example:

- [Card Payment Network index](../entities/v1-alpha/interfaces/card-payment-network/index.yaml)
- [BIN & Account Range Resolution Interface](../entities/v1-alpha/interfaces/card-payment-network/card-payment-network-authorization-clearing-settlement-bin-account-range-resolution/interface.yaml)
- [Agent Orchestration Platform index](../entities/v1-alpha/interfaces/agent-orchestration-platform/index.yaml)
- [Agent Orchestrator Internal Interface](../entities/v1-alpha/interfaces/agent-orchestration-platform/agent-orchestrator-internal/interface.yaml)

Each index declares its `system_class`, `record_count` and list of canonical `interface_ids`. Use the ID to locate the corresponding record; do not derive semantic identity from a folder name alone.

### Find records from a local checkout

From the repository root, these commands use standard shell tools:

```bash
# List the available system-class groupings
find entities/v1-alpha/interfaces -name index.yaml -print

# Find a canonical Integration Interface ID
grep -R -l 'id: dea:integration-interface-' entities/v1-alpha/interfaces

# Find records with a particular classification value
grep -R -l '^consumer_class: external-partner$' entities/v1-alpha/interfaces

# Find records bound to a particular service ID
grep -R -l 'service_id: dea:information-system-service-' entities/v1-alpha/interfaces
```

These are text searches, not semantic validation. For analysis or automated processing, parse YAML and use the structured fields described below.

## 3. Read a record consistently

A record should be read as a connected set of concerns:

| Field or group | Interpretation |
|---|---|
| `id`, `type`, `name`, `description` | Canonical identity and the vendor-neutral meaning of the boundary |
| `version`, `lifecycle_status` | Record version and lifecycle posture |
| `interface_kind` | Kind of interaction boundary |
| `consumer_class` | Class of consumer served |
| `interaction_pattern` | Shape of the interaction |
| `service_binding` or `component_binding` | Exactly one canonical exposing service or component |
| `external_references` | External corroboration references; not canonical entity identities |
| `governance` | Ownership, approval posture, review date and source/evidence statement |
| `metadata` | Change-request and record provenance |
| `tags` | Search-friendly mirrors of the three classification fields, plus sector and system class |

The record schema is [integration-interface.schema.json](../schemas/integration-interface.schema.json); the detailed requirements are in [RECORD-STANDARD.md](./RECORD-STANDARD.md).

### Binding is not the same thing as relationship assertion

A service-bound record contains `service_binding.service_id`. A component-bound record contains `component_binding.component_id`. Exactly one of these binding objects is present.

The relationship registry separately asserts the typed edge:

- `source_id`: the exposing service or component;
- `relationship_type`: `dea:exposes`;
- `target_id`: the Integration Interface ID;
- `validity_status`, `effective_version`, `provenance` and `evidence`: the assertion's governance context.

The binding provides the record's direct target pointer. The registry provides the governed relationship assertion and its provenance. When analysing a relationship, check that the source and target IDs agree across both representations.

## 4. Understand the classification axes

Every record has one value on each of three axes:

| Field | Question answered | Controlled vocabulary |
|---|---|---|
| `interface_kind` | What kind of boundary is it? | `rest-api`, `message-topic`, `event-stream`, `file-transfer`, `rpc`, `database-access`, `mixed`, `other` |
| `consumer_class` | What class of consumer does it serve? | `internal-application`, `internal-analyst`, `internal-machine`, `external-partner`, `external-customer`, `mixed` |
| `interaction_pattern` | How is the exchange shaped? | `request-response`, `event-push`, `event-subscribe`, `streaming`, `batch`, `mixed` |

The values are controlled terms, not free-text labels. Their assignment and derivation rules are defined in [TAXONOMY.md](./TAXONOMY.md).

For service-bound records, consumer class and interaction pattern are inherited from the bound service. Interface kind is derived deterministically from the service interaction pattern using the mapping in the taxonomy. Component-bound records assert their classification directly and require corroborating evidence. Do not assume that every `request-response` interface is REST: the catalogue includes direct component-bound cases such as RPC.

A classification is useful for grouping and comparison, but it does not uniquely identify an interface. Distinct boundaries can share the same three-axis tuple. Use the canonical ID and binding context for identity.

## 5. Query the catalogue with Python

The following examples assume Python 3 and PyYAML are available. Run them from the repository root. They read the checked-in data and do not modify it.

### Load all records

```python
from pathlib import Path
import yaml

record_paths = sorted(
    Path("entities/v1-alpha").glob("**/interface.yaml")
)

records = []
for path in record_paths:
    with path.open(encoding="utf-8") as stream:
        record = yaml.safe_load(stream) or {}
    records.append((path, record))

print(f"Loaded {len(records)} interface records")
```

### Filter by classification

```python
matches = [
    (path, record)
    for path, record in records
    if record.get("consumer_class") == "external-partner"
    and record.get("interaction_pattern") == "request-response"
]

for path, record in matches:
    print(record["id"], "|", record["name"], "|", path)
```

Change the field/value predicates to explore other taxonomy cells. Use only values defined in [TAXONOMY.md](./TAXONOMY.md).

### Find interfaces bound to a service or component

```python
target_id = "dea:information-system-service-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution"

for path, record in records:
    service_id = (record.get("service_binding") or {}).get("service_id")
    component_id = (record.get("component_binding") or {}).get("component_id")

    if service_id == target_id or component_id == target_id:
        print(record["id"], "|", record["name"], "|", path)
```

For a component, set `target_id` to its canonical `dea:information-system-component-...` identifier. Do not search by vendor product name when the goal is to resolve a governed catalogue relationship.

### Inspect relationship assertions

```python
from pathlib import Path
import yaml

registry_path = Path("relationships/v1-alpha/relationships.yaml")
with registry_path.open(encoding="utf-8") as stream:
    registry = yaml.safe_load(stream) or {}

source_id = "dea:information-system-service-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution"

for edge in registry.get("relationships", []):
    if edge.get("source_id") == source_id and edge.get("relationship_type") == "dea:exposes":
        print(
            edge.get("source_id"),
            edge.get("relationship_type"),
            edge.get("target_id"),
            edge.get("validity_status"),
            edge.get("provenance"),
        )
```

To find the exposing source for an interface, filter on `target_id` instead. Preserve edge direction: `dea:exposes` runs from the exposing service or component to the interface.

## 6. Cross-catalogue resolution and impact analysis

The catalogue vendors target-ID snapshots for the Information System Services (ISS) and Application Components (ISC) catalogues at [target-id-snapshots.yaml](./is-semantic-architecture/target-id-snapshots.yaml). The snapshots include pinned source commits. They allow validation and analysis to resolve bindings reproducibly without a live network lookup.

A basic local resolution check:

```python
from pathlib import Path
import yaml

with Path("docs/is-semantic-architecture/target-id-snapshots.yaml").open(encoding="utf-8") as stream:
    snapshot_doc = yaml.safe_load(stream) or {}

snapshots = snapshot_doc.get("snapshots", {})
iss_ids = snapshots.get("dea-catalog-information-system-services", {})
isc_ids = snapshots.get("dea-catalog-application-components", {})

for path, record in records:
    service = (record.get("service_binding") or {}).get("service_id")
    component = (record.get("component_binding") or {}).get("component_id")

    if service and service not in iss_ids:
        print("UNRESOLVED ISS", record.get("id"), service)
    if component and component not in isc_ids:
        print("UNRESOLVED ISC", record.get("id"), component)
```

For a service or component change-impact investigation:

1. Identify the canonical service or component ID in its owning catalogue.
2. Find IF records whose corresponding binding field points to that ID.
3. Confirm the matching `dea:exposes` assertion in this catalogue's relationship registry.
4. Inspect each interface's lifecycle, classification, governance and evidence.
5. Follow the related catalogue's own governed relationships for further dependencies.
6. Record which links are asserted, which are inferred for analysis, and which remain unverified.

This catalogue's registry asserts the `dea:exposes` relationship. The API catalogue is separately responsible for `dea:specifies`; do not infer an API-to-interface assertion from matching names, record counts or conceptual alignment. Consumer classes describe a category of consumer, not a populated list of named consumer entities. Runtime platforms and deployed endpoints are not enumerated by these records.

The catalogue is not a substitute for runtime telemetry, deployed configuration, security review or operational dependency discovery. An architectural impact analysis should combine these records with the relevant operational evidence.

## 7. Evidence and governance interpretation

Before relying on a record in a design or assurance decision, inspect:

- `governance.approval_status` and `governance.review_date`;
- `governance.source_and_evidence` for the metamodel clause and admitting change request;
- `external_references` for at least three distinct corroborating vendor systems;
- `metadata.cr`, `metadata.created_by` and `metadata.created_date`;
- `lifecycle_status` and the binding's `binding_status`.

The presence of a record in the catalogue does not mean its `approval_status` is `approved`. Nor does `lifecycle_status: active` mean that a particular deployment is currently running. These fields express catalogue governance and semantic lifecycle posture, not live operational status.

Vendor references corroborate substitutability. They do not make the vendor, product or vendor identifier the canonical interface.

## 8. Generate analytical outputs

For repeatable catalogue profiling and downstream data consumption, use [`scripts/analyse_catalogue.py`](../scripts/analyse_catalogue.py). It emits a JSON catalogue profile or a CSV interface-to-exposer projection from the checked-in records, relationship registry and pinned source snapshots:

```bash
python3 scripts/analyse_catalogue.py --format json --output build/catalogue-profile.json
python3 scripts/analyse_catalogue.py --format csv --output build/interface-exposure-index.csv
```

These are derived, non-authoritative views. They retain canonical IDs, record paths, relationship provenance and source pins. They do not establish runtime availability, named consumer identities or API specification relationships. See [Analytical Outputs](./ANALYTICAL-OUTPUTS.md) for the output contract and interpretation limits.

## 10. Validate changes locally

The CI workflow [validate-catalogue.yml](../.github/workflows/validate-catalogue.yml) runs eight gates on pushes and pull requests targeting `main`. From the repository root, run the same commands:

```bash
python3 scripts/check_parse.py
python3 scripts/check_pointer.py
python3 scripts/check_schema_projection.py
python3 scripts/check_writing_rules.py
python3 scripts/check_record_posture.py
python3 scripts/check_record_taxonomy.py
python3 scripts/check_record_evidence.py
python3 scripts/check_reference_integrity.py
```

The scripts require Python 3 and PyYAML. The schema-projection check implements the subset of JSON Schema keywords needed by this catalogue; it does not require the external `jsonschema` package.

| Gate | What it checks |
|---|---|
| 1. YAML and JSON parsing | Tracked YAML and JSON files parse |
| 2. Pointer consistency | The metamodel pointer retains the expected entity and catalogue allocation |
| 3. Schema projection and records | The catalogue schema remains aligned to normative metamodel fields and each record conforms to the projected schema |
| 4. Writing rules | D-004 and D-005 writing constraints |
| 5. Record posture | Canonical IF identifiers and the presence of required population gates |
| 6. Taxonomy | Controlled values, tag mirrors, binding cardinality and duplicate identity checks |
| 7. Evidence | Required evidence statement, three distinct vendor systems, substantive description and exactly one binding |
| 8. Reference integrity | Service/component bindings resolve against pinned snapshots, required anchors remain present and ISS exposure coverage agrees |

Run all eight gates before submitting a change. A passing local run is useful evidence, but the pull request's own CI result is the authoritative validation of the proposed commit.

### Refreshing pinned target snapshots

Only refresh the snapshots when a governed change to the referenced ISS or ISC data requires it. The existing generator documents its arguments:

```bash
python3 scripts/build_target_snapshots.py \
  --iss-path ../dea-catalog-information-system-services \
  --isc-path ../dea-catalog-application-components \
  --iss-pin <ISS_COMMIT_SHA> \
  --isc-pin <ISC_COMMIT_SHA>
```

Use local checkouts at the exact commits supplied as pins. Do not omit either pin and do not replace the snapshots with live lookups. Review the resulting snapshot diff and the corresponding reference-integrity findings as part of the change.

## 9. Use the local query interface

For repeatable, machine-readable discovery, use [`scripts/query_catalogue.py`](../scripts/query_catalogue.py). It supports exact canonical-ID lookup, text discovery, classification filters, lifecycle and approval filters, binding resolution and exposure-relationship filters.

For example:

```bash
python3 scripts/query_catalogue.py \
  --system-class card-payment-network \
  --lifecycle-status active \
  --output build/card-payment-network-interfaces.json
```

Filters combine with AND semantics. The result envelope includes the source record, canonical identity, classification, binding, matching exposure assertions and source snapshot pins. See the [Query Interface contract](./QUERY-INTERFACE.md) for the supported options and response schema.

This is a local read-only query facility, not a hosted API. It does not infer relationship assertions from record bindings or claim runtime availability.

## 11. Guidance for AI agents and automated consumers

An agent or downstream tool consuming this repository should:

1. Treat `id` as the canonical interface identifier and `type` as the entity type.
2. Read records from `entities/v1-alpha/**/interface.yaml`; use `index.yaml` only as a navigation aid.
3. Respect the controlled classification vocabularies and their inheritance/derivation rules.
4. Resolve the single binding against the matching pinned snapshot.
5. Read typed edges from the relationship registry and preserve their source, type, target and provenance.
6. Preserve lifecycle, approval, evidence and metadata when indexing or transforming records.
7. Distinguish asserted facts from inferred links and external corroboration.
8. Avoid claiming deployment, availability, endpoint, API operation or runtime facts that are not represented by the source data.

For impact analysis, state the query criteria, source commit or snapshot pin, matching record IDs, relationship evidence and any coverage limitations. This makes the result reviewable and reproducible.

## 12. Applied reference scenarios

Use [Applied Integration Interface Reference Scenarios](./REFERENCE-SCENARIOS.md) to see the usage patterns applied to actual catalogue records. The worked cases trace a service-bound interface, a component-bound interface, compare classification derivation, conduct a bounded system-class impact scan and distinguish lifecycle from approval posture.

## 13. Related reading

- [Applied Reference Scenarios](./REFERENCE-SCENARIOS.md).
- [Query Interface](./QUERY-INTERFACE.md) for local machine-readable queries and the JSON response contract.
- [Analytical Outputs](./ANALYTICAL-OUTPUTS.md) for derived JSON and CSV projections.
- [Conceptual Model](./CONCEPTUAL-MODEL.md) for the entity boundaries and relationship model.
- [Foundations](./FOUNDATIONS.md) for scope, admission rationale and governance decisions.
- [Taxonomy](./TAXONOMY.md) for controlled classifications.
- [Record Standard](./RECORD-STANDARD.md) for field and evidence requirements.
- [Contributing](../CONTRIBUTING.md) for change-control expectations.
