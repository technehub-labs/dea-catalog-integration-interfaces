# CR-IS-CAT-04C: Registration as the dea:IntegrationInterface Catalog Home

| Field | Value |
|---|---|
| CR id | CR-IS-CAT-04C |
| Owner | Emmanuel A. Otchere |
| Author | Emmanuel A. Otchere |
| **Reviewer** | Emmanuel A. Otchere |
| Status | Proposed |
| Date | 2026-12-06 |
| Scope | dea-catalog-integration-interfaces (README.md, change-requests/) |
| Metamodel | dea-metamodel CR-MET-023 (companion) |
| Related | CR-IS-CAT-04A/04B, CR-022F (dual-home finding  -  re-allocation resolution), dea-governance CR-023 (register v13, ordered after CR-MET-023) |

## Objective

Record this repository's registration as the canonical
`dea:IntegrationInterface` catalogue home, completing the CR-022F
dual-home resolution by re-allocation: the metamodel `catalog_repo`
pointer moves here from `dea-catalog-api-contracts` in CR-MET-023
(merges first), and the portfolio register row
(entities `[dea:IntegrationInterface]`, populated/627, `index: bespoke`)
updates in dea-governance CR-023 after it.

## The duplication question (closed)

The 2026-12-05 census settled the CR-022F concern: this catalogue's 627
`dea:integration-interface-*` records and api-contracts' 627
`dea:api-*` records correspond 1:1 on the boundary but are different
entities (interaction boundary vs API contract artefact  -  the CR-021
D-4 disposition), in different id namespaces with different record
shapes. The homes are split, not merged: this catalogue holds the
interaction-boundary entity; api-contracts keeps `dea:API`.

## Content

- README registration statement.
- No record, layout, gate, or schema changes (bespoke layout stays;
  register row carries `index: bespoke`).
- The `service_binding.service_id` edges into the ISS catalogue are
  untouched; the ISS companion (CR-IS-CAT-03F) is the sibling CR.

## Acceptance criteria

1. README carries the registration statement.
2. All gates still green (no record or layout change).
3. CI green (validate-catalogue).

## NOT-List

- Does NOT edit records, indices, relationships or schemas.
- Does NOT add a kit CATALOG.yaml (bespoke row convention).
- Does NOT land the register row (dea-governance CR-023; ordered).
