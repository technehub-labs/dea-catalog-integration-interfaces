# Analytical Outputs

This guide describes reproducible analytical views generated from the Integration Interface catalogue. These outputs support architecture analysis, reporting and downstream tooling. They are **derived, non-authoritative projections**. The individual interface records, relationship registry and pinned target snapshots remain the governed sources.

## 1. Generate a catalogue profile

From the repository root:

```bash
python3 scripts/analyse_catalogue.py --format json
```

The JSON profile reports:

- total records, unique IDs and relationship assertions;
- service-originating, component-originating and other exposure assertions;
- distributions for the three classification axes;
- lifecycle, approval and binding posture distributions;
- relationship validity distribution;
- structural observations including duplicate IDs, missing exposure edges, multiple exposure edges, unresolved relationship targets, binding mismatches and binding targets absent from the pinned ISS or ISC snapshots;
- the exact ISS and ISC source commit pins used by the analysis.

To save the profile:

```bash
python3 scripts/analyse_catalogue.py --format json --output build/catalogue-profile.json
```

The report's `schema` is `dea.if.catalogue-analysis.v1`. Its `integrity_observations` are diagnostic findings, not a replacement for the eight normative catalogue validation gates.

## 2. Generate the interface-to-exposer projection

```bash
python3 scripts/analyse_catalogue.py --format csv --output build/interface-exposure-index.csv
```

The CSV joins each interface record to the relationship assertions targeting it. It includes:

- canonical interface identity and record path;
- system-class and three-axis classification;
- lifecycle, approval and binding posture;
- relationship ID, type, validity and effective version;
- exposing source ID and source catalogue;
- relationship provenance;
- ISS and ISC pinned source commits.

An interface with no matching exposure assertion is retained as a row with empty relationship columns. If more than one assertion targets an interface, the projection emits one row per assertion. This preserves the underlying data shape rather than silently collapsing relationships.

The CSV is an analytical join, not a new relationship registry. It does not assert consumer identities, deployed endpoints, runtime connectivity, API specification links or operational availability.

## 3. Reproducibility and interpretation

The script:

1. reads the checked-in `interface.yaml` records;
2. reads `relationships/v1-alpha/relationships.yaml`;
3. reads `docs/is-semantic-architecture/target-id-snapshots.yaml`;
4. performs local parsing and joins only;
5. emits JSON or CSV to standard output or a caller-selected path.

It performs no network access and does not modify source records. Re-run it after changing any source record, relationship assertion or pinned snapshot. Preserve the generated output's source pins when storing or distributing a report.

The outputs must not be interpreted as:

- evidence that an interface is deployed or currently reachable;
- evidence that a proposed governance approval is approved;
- a substitute for runtime telemetry, security review or operational dependency discovery;
- a source of new semantic relationships;
- a replacement for the schema, record, taxonomy, evidence or reference-integrity checks.

## 4. Intended consumers

| Consumer | Analytical use |
|---|---|
| Enterprise and integration architects | Compare classification distributions and identify interface exposure scope |
| Service and component owners | Resolve interfaces exposed by a canonical source ID and inspect binding posture |
| Governance and assurance practitioners | Review lifecycle and approval distributions alongside integrity observations |
| Data engineers and tool builders | Consume a stable JSON profile or flat CSV projection without scraping prose |
| AI agents | Use canonical IDs, source paths, provenance and source pins to ground summaries and impact-analysis preparation |

The generated views are suitable for repeatable analysis and downstream presentation. Any decision made from them should be traced back to the authoritative record and relationship assertion.
