# Consumer Integration Profiles and Reference Implementation

This guide defines repeatable consumption patterns for architecture tools, AI agents, data pipelines and catalogue viewers. It connects the repository's local query and analytical interfaces to practical downstream use without introducing another authority or a hosted service.

## 1. Consumer integration model

Consumers should select the narrowest interface that meets their need:

| Consumer | Preferred input | Output or use | Reference profile |
|---|---|---|---|
| Enterprise or integration architecture tool | Query CLI, filtered by canonical exposer or classification | Bounded exposure scope for impact-analysis preparation | [architecture-impact.yaml](../examples/consumer-profiles/architecture-impact.yaml) |
| AI agent | Query CLI and governed source records | Evidence-grounded discovery and analysis | [ai-agent-discovery.yaml](../examples/consumer-profiles/ai-agent-discovery.yaml) |
| Data pipeline | Analytical CSV projection or JSON profile | Reproducible reporting, indexing and analytical joins | [data-pipeline-export.yaml](../examples/consumer-profiles/data-pipeline-export.yaml) |
| Catalogue viewer | Query CLI response envelope | Search, filter and detail presentation | [catalogue-viewer.yaml](../examples/consumer-profiles/catalogue-viewer.yaml) |

The YAML profiles are declarative integration guidance. They are examples of consumer intent and constraints, not deployed integrations, runtime configuration or a new API specification.

```mermaid
flowchart LR
    A[Governed IFI records] --> Q[Local query CLI]
    R[dea:exposes registry] --> Q
    S[Pinned source snapshots] --> Q
    A --> P[Analytical outputs]
    R --> P
    S --> P
    Q --> C1[Architecture tools]
    Q --> C2[AI agents]
    Q --> C3[Catalogue viewers]
    P --> C4[Data pipelines]
    C1 -.-> V[Re-resolve against governed sources]
    C2 -.-> V
    C3 -.-> V
    C4 -.-> V
```

## 2. Architecture impact reference consumer

The executable example at [examples/consumers/architecture-impact.py](../examples/consumers/architecture-impact.py) accepts one canonical service or component ID and delegates selection to `scripts/query_catalogue.py`.

Run from the repository root:

```bash
python3 examples/consumers/architecture-impact.py \
  --exposer-id dea:information-system-component-agent-orchestrator
```

Write a report to a file:

```bash
python3 examples/consumers/architecture-impact.py \
  --exposer-id dea:information-system-component-agent-orchestrator \
  --output build/agent-orchestrator-interface-impact.json
```

The response uses `dea.if.consumer-impact.v1`. It retains the exposer ID, source pins, canonical interface IDs, record paths, classification, lifecycle and approval posture, binding and the exact matching `dea:exposes` assertions.

The report is deliberately bounded. It identifies catalogue exposure assertions for the supplied source. It does not identify every consumer, deployed endpoint, runtime dependency, network path or operational impact. Those require evidence from their respective authoritative sources.

## 3. Common integration patterns

### Architecture tools

1. Accept a canonical service or component ID from an architecture change record.
2. Query by `--exposer-id`.
3. retain interface IDs, record paths, classification and exact exposure assertions.
4. Present the result as catalogue exposure scope.
5. Require the architect to resolve operational dependencies and consumers through their authoritative sources before making a complete impact decision.

### AI agents

1. Retrieve the query result and retain the `authority` block.
2. Use canonical IDs and record paths in explanations.
3. Distinguish lifecycle from approval status.
4. Treat relationship assertions as facts only when present in the registry.
5. Mark inferred dependencies and incomplete coverage explicitly as hypotheses or unknowns.
6. Recheck material conclusions against the underlying record and registry entry.

An agent must not convert a binding pointer into a relationship assertion, infer an API specification link, or treat vendor evidence as proof of deployment or reachability.

### Data pipelines

Use `scripts/analyse_catalogue.py --format csv` when a flat interface-to-exposer join is required. Use its JSON profile for population counts, distributions and integrity observations. Preserve the source commit pins and the projection's non-authoritative status in downstream datasets.

Do not write generated projections back into the governed records or relationship registry. Rebuild them from a pinned repository revision when source data changes.

### Catalogue viewers

Use the query envelope to drive list and detail views. Use canonical IDs as stable selection keys and record paths as provenance links. Keep relationship assertions visibly distinct from binding pointers and contextual relationships.

The local query CLI supports filters and a result limit but not offset or cursor pagination. A viewer can use bounded local queries or load a pinned full result set; it must not imply that this interface is a hosted search service.

## 4. Consumer contract and authority rules

| Concern | Consumer obligation |
|---|---|
| Identity | Preserve canonical entity and record IDs; do not derive identity from names or file paths |
| Source authority | Treat YAML records and the relationship registry as authoritative for this catalogue |
| Query result | Treat `dea.if.query-result.v1` as a read-only projection |
| Analytical result | Treat `dea.if.catalogue-analysis.v1` and CSV as derived, non-authoritative outputs |
| Relationships | Preserve type, direction, ID, validity and provenance; do not infer missing edges |
| Cross-catalogue references | Preserve source pins and resolve against the declared pinned snapshot or an explicitly versioned source |
| Governance | Keep lifecycle, approval and binding status separate |
| Operational claims | Do not infer deployment, runtime availability, consumer identity or reachability |

The query envelope and analytical projections are separate contracts. The consumer-impact report is a further derived view over the query result, not a source of new relationship authority.

## 5. Reproducibility and validation

Pin the repository revision used by a consumer job. Record the query arguments, output contract identifier and source pins with any retained result. Re-run consumers when the pinned revision changes.

The repository CI smoke test exercises the architecture impact example against the component-bound Agent Orchestrator interface. It verifies the output contract and that the report retains the expected canonical source and exposure assertion. This test checks the example's local data path; it does not claim runtime integration with an external architecture platform.

## 6. Cross-catalogue resolution

For a reproducible trace beyond the IFI query envelope, use the [Cross-Catalogue Traceability guide](./CROSS-CATALOGUE-TRACEABILITY.md) and `scripts/resolve_cross_catalogue.py`. It resolves exact `dea:exposes` assertions and API catalogue `specifies` assertions, while keeping System Function execution context separate from interface relationships.

Consumers must not infer an API specification from matching names or classifications. Function input/output declarations and `executing_components` are contextual evidence unless a typed relationship explicitly targets the canonical IFI ID.

## 7. Deliberate non-goals

This tranche does not add:

- a hosted HTTP API, database or service-level availability commitment;
- write operations or automated catalogue admission;
- live synchronization with sibling catalogues;
- inferred consumer, deployment or runtime relationship records;
- platform-specific plugins or adapters.

Those capabilities require separate authority, operational, security and lifecycle decisions.
