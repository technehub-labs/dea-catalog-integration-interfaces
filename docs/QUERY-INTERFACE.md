# Query Interface

The repository provides a local, read-only query interface for engineers, architects, catalogue consumers and automation. It reads the governed Integration Interface YAML records and this catalogue's relationship registry. It does not require a hosted API, database or live connection to sibling catalogues.

## 1. Run a query

From the repository root:

```bash
python3 scripts/query_catalogue.py
```

With no filters, the command returns all records in canonical-ID order. The response is JSON using the `dea.if.query-result.v1` envelope.

## 2. Supported query dimensions

Filters can be combined. When multiple filters are supplied, they are combined with logical AND.

| Option | Meaning |
|---|---|
| `--id` | Exact canonical Integration Interface ID |
| `--text` | Case-insensitive substring match across ID, name and description |
| `--system-class` | Exact system-class tag value |
| `--interface-kind` | Exact `interface_kind` value |
| `--consumer-class` | Exact `consumer_class` value |
| `--interaction-pattern` | Exact `interaction_pattern` value |
| `--lifecycle-status` | Exact lifecycle status |
| `--approval-status` | Exact `governance.approval_status` value |
| `--binding-type` | `service` or `component` |
| `--binding-id` | Exact canonical service or component ID |
| `--exposer-id` | Exact `source_id` in a `dea:exposes` assertion |
| `--relationship-validity` | Exact relationship `validity_status` |
| `--limit` | Positive maximum number of records returned |

Classification values are controlled by [the taxonomy](./TAXONOMY.md). Canonical IDs are preferred for identity and relationship queries. Text matching is a convenience for discovery, not a substitute for canonical identity.

## 3. Query examples

Find the interface exposed by a known component:

```bash
python3 scripts/query_catalogue.py \
  --exposer-id dea:information-system-component-agent-orchestrator
```

Find external-partner request-response interfaces:

```bash
python3 scripts/query_catalogue.py \
  --consumer-class external-partner \
  --interaction-pattern request-response
```

Find active interfaces of a given system class:

```bash
python3 scripts/query_catalogue.py \
  --system-class card-payment-network \
  --lifecycle-status active
```

Resolve a specific record and retain its exposure assertion:

```bash
python3 scripts/query_catalogue.py \
  --id dea:integration-interface-agent-orchestrator-internal
```

Limit a broad discovery query:

```bash
python3 scripts/query_catalogue.py --interface-kind rest-api --limit 25
```

Save output for a downstream process:

```bash
python3 scripts/query_catalogue.py \
  --binding-type component \
  --output build/component-bound-interfaces.json
```

The CLI writes JSON to standard output. To save it, use shell redirection:

```bash
python3 scripts/query_catalogue.py --binding-type component > build/component-bound-interfaces.json
```

## 4. Response contract

Each response contains:

- `schema`: the response contract identifier, `dea.if.query-result.v1`;
- `authority`: source paths, authority posture and pinned ISS/ISC commits;
- `query`: the effective filter values;
- `result_count`: total matches before applying `--limit`;
- `returned_count`: records included in this response;
- `results`: canonical ID, name, repository-relative record path, classification, lifecycle and approval posture, binding, matching exposure assertions and the full source record.

Each exposure assertion is included as stored in the relationship registry. The query tool does not reconstruct or infer relationship edges from record bindings. This preserves the distinction between a record's binding pointer and the separately governed `dea:exposes` assertion.

A query with no matches returns an empty `results` array and a zero count. It is not an execution error.

## 5. Consumer integration and limits

The CLI is suitable for local scripts, CI jobs, notebooks, architecture analysis and AI-agent workflows that can execute repository tooling. Consumers should:

1. pin the repository revision they query;
2. use canonical IDs for stable references;
3. retain the response's source pins and record paths;
4. treat the result envelope as a read-only projection;
5. re-resolve decisions against the authoritative record and relationship assertion.

This is not a network API or a service-level availability contract. It does not resolve live sibling-catalogue content, API specifications, consumers, deployed endpoints or runtime connectivity. It does not write records, register relationships or replace the analytical profile and CSV projection documented in [Analytical Outputs](./ANALYTICAL-OUTPUTS.md).
