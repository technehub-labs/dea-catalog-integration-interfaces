# Contributing to the Integration Interface catalogue

## Before you propose a record

Population is gated. No record may be admitted before `CR-IS-CAT-04B` ratifies
the classification taxonomy and the documentation standard. A pull request
that adds a record before that lands will fail the record-posture gate.

Read [`docs/FOUNDATIONS.md`](./docs/FOUNDATIONS.md) first. It carries the
cardinal scope, the classification axes, the admission criteria, and the
decision register that later change requests cite by number.

## The one test

> Can the same boundary be operationalised by two materially different vendor
implementations?

If no, you are describing an implementation detail, not an interaction boundary.
The service contract belongs in `dea-catalog-information-system-services`; the
API contract artefact belongs in the API catalogue.

## Change control

| Artefact | Authority |
|---|---|
| `metamodel-pointer.yaml` | OpenDEAM root model. Never hand-edited; a finding from the pointer gate means the allocation drifted |
| `schemas/*.json` | This repository, by CR, mirroring the metamodel |
| Records | This repository, by CR, gated on the taxonomy CR |

## Local validation

Run all eight normative validation gates, the analytical and query smoke checks, the consumer integration smoke check, and the cross-catalogue traceability tests before opening a pull request. These are the same commands used by the [catalogue validation workflow](./.github/workflows/validate-catalogue.yml).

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

The scripts require Python 3 and PyYAML. The schema-projection gate implements the JSON Schema subset required by this catalogue and does not require the external `jsonschema` package. For non-authoritative JSON and CSV analytical views, run `python3 scripts/analyse_catalogue.py --format json` or `python3 scripts/analyse_catalogue.py --format csv`. For the read-only query interface, run `python3 scripts/query_catalogue.py --id <canonical-interface-id>`. To exercise the reference consumer, run `python3 examples/consumers/architecture-impact.py --exposer-id <canonical-service-or-component-id>`. Run `python3 -m unittest discover -s tests -p 'test_*.py'` for the resolver's relationship-resolution tests. See [Analytical Outputs](./docs/ANALYTICAL-OUTPUTS.md), [Query Interface](./docs/QUERY-INTERFACE.md), [Consumer Integration](./docs/CONSUMER-INTEGRATION.md) and [Cross-Catalogue Traceability](./docs/CROSS-CATALOGUE-TRACEABILITY.md) for the respective contracts and examples.

## Writing rules

D-004: no en-dash, em-dash, two-em dash, or ellipsis in any artefact. D-005: no
triple semicolon in prose. Both are enforced by
`scripts/check_writing_rules.py`.

## Authorship

Commits are authored by the repository owner. See the programme cardinal rules.
