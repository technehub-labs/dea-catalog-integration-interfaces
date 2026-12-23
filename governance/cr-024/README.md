# CR-024 consumer adoption — Application Components

This repository adopts the owner-approved Application Components snapshot pair
for build-time cross-catalogue reference validation.

## Pinned catalogue

- Catalogue: `urn:opendea:catalog:application-components`
- Owner declaration: record-per-file at
  `entities/v1-alpha/components/*/components/*/component.yaml`
- Canonical identifier: `id`
- Lifecycle: `status`
- Admission field: none; eligibility remains subject to the catalogue's
  conformance and admission gates.
- Historical and current label: `snapshot-2026-12-23`
- Immutable revision: `8a688a168b3e5c7ba244801d186eb0dfc408aaa4`

The same revision supplies both temporal views because it was the latest
owner-approved main snapshot at approval time. The label is a governance
traceability identifier, not a release tag or semantic version.

## Validation boundary

The workflow checks the consumer repository for explicit `catalog_ref`
blocks, prepares the exact detached snapshots, and runs the central CR-024
validator. A controlled acceptance fixture separately references a real
`active` Application Component to exercise historical resolution and
production-referenceability.

The fixture is test evidence, not a production catalogue record. No existing
interface record is rewritten or given a new cross-catalogue reference by this
adoption change.

## Temporal semantics

A later upstream revision does not retroactively invalidate the rooted identity
of an artifact pinned to this snapshot. A new current comparison revision
requires a separately owner-approved label and full immutable SHA; drift
triggers continued-use revalidation rather than historical identity breakage.

All resolution and validation are build-time operations. The consumer does not
perform runtime catalogue lookup.
