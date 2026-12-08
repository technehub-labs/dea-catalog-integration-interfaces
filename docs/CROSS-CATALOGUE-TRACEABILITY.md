# Cross-Catalogue Resolution and Integration Traceability

This guide explains how to build a read-only trace from a governed Integration Interface to its exposing service or component, to API contracts that explicitly specify it, and to related Information System Functions where the source records provide evidence.

The resolver does not create relationships. It reads the IFI catalogue and its exposure registry, resolves exposers through the pinned ISS/ISC snapshots, and optionally reads local API and Information System Function catalogue checkouts.

## 1. Authority and relationship evidence

| Trace segment | Source authority | Resolution rule | Interpretation |
|---|---|---|---|
| Service/component exposes interface | This repository's `relationships/v1-alpha/relationships.yaml` | Exact `dea:exposes` assertion with target equal to the IFI ID | Asserted relationship |
| Exposing service/component record | Pinned ISS/ISC ID snapshots in this repository | Exact source ID lookup in the corresponding snapshot | Resolved catalogue reference, not a second relationship assertion |
| API contract specifies interface | API catalogue entity record | Exact `relationships[].relationship_type: specifies`, source API ID and target IFI ID | Asserted only when the edge is active and provenance verification is `verified`; other assertions remain visible but are not elevated |
| Function executes in component context | System Functions catalogue `function.yaml` | Exact component ID in `executing_components` matching an IFI exposer | Contextual association only; not a function-to-interface relationship |
| Function-to-interface relationship | System Functions catalogue `function.yaml` | Explicit typed relationship with target equal to the IFI ID | Reported separately with its original status and provenance |

A binding pointer is not a relationship assertion. An API name, interface name, matching system class, vendor reference, or matching file path is not a relationship assertion. The resolver never uses those similarities to create or fill a missing link.

The API catalogue is a separate authority for `dea:API`. Its records carry the `specifies` assertions. This IFI repository does not duplicate those edges in its own exposure registry.

## 2. Run the resolver

Clone the relevant catalogues locally. The IFI repository is the working directory; pass sibling catalogue checkout paths explicitly:

```bash
python3 scripts/resolve_cross_catalogue.py \
  --api-root ../dea-catalog-api-contracts \
  --isf-root ../dea-catalog-system-functions \
  --output build/cross-catalogue-traceability.json
```

Resolve one interface:

```bash
python3 scripts/resolve_cross_catalogue.py \
  --api-root ../dea-catalog-api-contracts \
  --isf-root ../dea-catalog-system-functions \
  --id dea:integration-interface-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution
```

The output records the checked-out Git revision for each supplied sibling catalogue where the path is a Git checkout. The IFI output also retains the pinned ISS and ISC revisions used by the existing target-ID snapshots. A missing optional source is reported as not supplied; it is not silently treated as an empty catalogue.

## 3. Output contract

The JSON envelope is `dea.if.cross-catalogue-traceability.v1`.

Each interface result contains:

- canonical interface ID, name and record path;
- binding type and target ID, plus resolution against the corresponding pinned source snapshot;
- exact `dea:exposes` assertions and resolved source names/paths;
- API `specifies` assertions, their source record paths, lifecycle status and verification provenance;
- explicit typed function-to-interface assertions, if present;
- function-to-component execution context, separately labelled as contextual evidence.

The API specification resolution states are:

| State | Meaning |
|---|---|
| `asserted_verified_active` | An exact `specifies` assertion is active and provenance is verified |
| `asserted_not_verified_or_inactive` | One or more exact assertions exist, but none meet both active and verified conditions |
| `no_assertion_found_in_supplied_api_catalogue` | API catalogue supplied and scanned, but no exact assertion targets this interface |
| `api_catalogue_not_supplied` | No API source was supplied; absence cannot be concluded |

The function trace separates explicit typed assertions from `executing_components` context. An `architecture/interfaces.yaml` entry whose target points to a field such as `function.yaml: inputs.api-request` describes a function input/output declaration. It does not identify an Integration Interface unless it carries an explicit canonical IFI target in a typed relationship.

## 4. Example interpretation

For the BIN & Account Range Resolution boundary, the IFI registry asserts that the Information System Service exposes the interface. The API catalogue record `dea:api-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution` carries an explicit `specifies` assertion targeting that IFI record, with active status and verified provenance. These are two distinct assertions in two independently governed catalogues.

The Agent Orchestrator example follows the same rule: its component exposure comes from the IFI registry, while its API specification link must be read from the API contract record. The fact that both records describe the same boundary is not enough without the typed edge.

System Function records may identify components that execute a function. The resolver can show that context when the component is also an IFI exposer. It does not claim that the function invokes, consumes, or implements the interface. Such a claim requires an explicit typed relationship in the System Functions source.

## 5. Reproducibility and limits

- Pin the IFI repository revision and retain the ISS/ISC snapshot pins.
- Retain the API and ISF source revisions emitted in the report.
- Preserve original relationship IDs, direction, status, rationale and provenance.
- Treat the report as a derived projection, not a new authority or a synchronized copy of sibling catalogues.
- Re-run the resolver when any source revision changes.
- A missing assertion is a coverage observation, not proof that no real-world integration exists.
- The resolver does not inspect deployed endpoints, API schemas, runtime routes, consumers, network reachability or operational telemetry.

The current Information System Function examples include `executing_components` and function I/O references. Those fields support context, but they do not substitute for a typed IFI relationship.
