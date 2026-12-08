# Integration Interface Catalogue

> The canonical OpenDEA catalogue of interaction boundaries through which information systems and their components exchange information or functionality with internal and external consumers.

An **Integration Interface** is a defined interaction boundary between an information system (or one of its components) and one or more internal or external consumers or providers. It describes the means and interaction pattern through which an exchange takes place, while remaining distinct from both the service or component that exposes the boundary and the API contract that may specify it.

| Identity | Allocation |
|---|---|
| OpenDEA entity | `dea:IntegrationInterface` |
| Entity identifier | `dea:entity-integration-interface` |
| Class alias | `IFI` |
| Architecture layer | L5 |
| Building block | `L5-integration` |
| Metamodel | [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) |
| Canonical catalogue repository | `technehub-labs/dea-catalog-integration-interfaces` |
| Catalogue state | Populated |

[Explore the entity in the Metamodel Explorer](https://technehub-labs.github.io/metamodel/?entity=IFI).

## Start here

This repository serves several audiences. Choose the path that matches the question you are trying to answer.

| If you are... | Start with... | You should be able to... |
|---|---|---|
| An executive, service owner or business stakeholder | [What the catalogue represents](#what-the-catalogue-represents) and [Business and operational uses](#business-and-operational-uses) | Understand where integration boundaries exist, what they connect, and why they matter to service delivery and change |
| A business architect, process owner or analyst | [Business and operational uses](#business-and-operational-uses) and [Classification](#classification) | Relate service and process needs to the interfaces through which systems exchange information or functionality |
| An enterprise, solution, domain or integration architect | [Position in OpenDEA](#position-in-opendea) and [Relationships to other catalogues](#relationships-to-other-catalogues) | Trace the boundary to its exposing service or component, its API specification, and its consumers |
| An engineer, API designer or platform specialist | [Technical use and engineering](#technical-use-and-engineering), [Exploration and practical usage](./docs/EXPLORATION-AND-USAGE.md), [Analytical outputs](./docs/ANALYTICAL-OUTPUTS.md), [Query interface](./docs/QUERY-INTERFACE.md), [Record standard](./docs/RECORD-STANDARD.md) and [Schemas](./schemas/) | Navigate records, query classifications, resolve bindings, generate machine-readable projections and validate changes |
| A governance, security, risk or assurance practitioner | [Record anatomy and admission](#record-anatomy-and-admission) and [Foundations](./docs/FOUNDATIONS.md) | Evaluate the evidence and controls supporting catalogue entries and their relationships |
| A researcher, educator or learner | [Learning path](#learning-path) and [Repository contents](#repository-contents) | Understand the concept, its boundaries and how the catalogue is structured |
| An AI agent or machine consumer | [Machine consumption](#machine-consumption) and the [schema](./schemas/integration-interface.schema.json) | Consume structured records and relationship data with explicit identity, provenance and validation constraints |

## What the catalogue represents

The catalogue describes **interaction boundaries**, not every technology or artefact involved in integration.

An interface is the boundary through which a service contract or component is made available for interaction. It captures the kind and pattern of exchange at a level that remains meaningful when the underlying vendor products or implementation technologies change.

The catalogue therefore helps answer questions such as:

- Which interfaces are exposed by a particular information system service?
- Which interfaces are exposed by a system component?
- What kinds of interactions are supported: request-response, event-driven, streaming or batch?
- Are the consumers internal applications, internal analysts, internal machines, external partners or external customers?
- What integration boundaries may be affected when a service or component changes?
- Which records have sufficient evidence and valid references to be relied upon?

### Distinguishing the related concepts

These concepts are related, but they are not interchangeable.

| Concept | What it represents | Catalogue or authority |
|---|---|---|
| Information System Service (ISS) | A service contract or externally meaningful service offering | [Information System Services](https://github.com/technehub-labs/dea-catalog-information-system-services) |
| Information System Component (ISC) | A component with defined structure and responsibility | [Application Components](https://github.com/technehub-labs/dea-catalog-application-components) |
| Integration Interface (IFI) | The interaction boundary exposed by a service or component | **This repository** |
| API | A contract artefact that specifies an interface, such as its request and response structure | [API Contracts](https://github.com/technehub-labs/dea-catalog-api-contracts) |
| Integration runtime or platform | Infrastructure that implements or operationalises an integration boundary, such as a broker, gateway or bus | Implementation and vendor evidence; not an IF entity record |

**An API is not the interface itself.** The interface is the interaction boundary; the API contract specifies that boundary. This distinction follows the D-4 disposition in [metamodel CR-021](https://github.com/technehub-labs/dea-metamodel). Likewise, a broker or gateway may implement an interaction, but it is not thereby the canonical interface entity.


## Visual guide

The [Integration Interface Conceptual Models](./docs/CONCEPTUAL-MODEL.md) provide four complementary diagrams:

1. **OpenDEA positioning and authority boundaries:** shows the separation between semantic definition, architecture allocation, governed catalogue instances and consuming tools.
2. **Service, component, interface and API contract:** clarifies what exposes an interface, what specifies it, and what remains implementation infrastructure.
3. **Cross-catalogue relationships:** shows the current asserted service/component exposure relationships separately from the API specification relationship.
4. **Classification and admission:** explains the three classification axes, binding rules, evidence threshold and CI assurance path.

The diagrams distinguish asserted relationships from conceptual or separately governed relationships. For example, this catalogue currently contains 627 asserted `dea:exposes` edges: 624 from Information System Services and 3 from Application Components. The API catalogue's `dea:specifies` relationship is semantically defined but is not represented as an asserted edge in this repository's relationship registry.

## Position in OpenDEA

OpenDEA separates semantic definition, architectural allocation, governed catalogue instances and tools that present or consume those instances. This repository is the **instance catalogue** for `dea:IntegrationInterface`; it does not redefine the metamodel or act as the general OpenDEA architecture framework.

| OpenDEA concern | Responsibility | Relevant asset |
|---|---|---|
| Semantic definition | Defines the meaning, identity and relationships of the entity | [dea-metamodel](https://github.com/technehub-labs/dea-metamodel) |
| Architecture and allocation | Establishes the architecture context and allocation of concepts to architectural building blocks | [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework) |
| Governed instances | Maintains the admitted Integration Interface records and their typed relationships | **This repository** |
| Exploration and presentation | Makes published OpenDEA assets easier to browse and navigate; it does not replace their source authority | [dea-web-viewer](https://github.com/technehub-labs/dea-web-viewer) |

The repository is therefore authoritative for its own admitted Integration Interface catalogue records and the relationship registry it maintains. The metamodel remains authoritative for the entity's semantics; the architecture framework remains authoritative for framework-level allocation; and consuming tools remain projections of the governed source assets.

OpenDEA catalogues are separate governed assets. They are not subdirectories of this repository, and this catalogue does not claim ownership of the records held by its sibling catalogues.

## Value and practical use

An integration-interface catalogue provides a consistent view of the boundaries across which systems interact. This is useful beyond interface inventory: it provides a traceable basis for architecture analysis, delivery planning and governance.

### Business and operational uses

- **Service dependency understanding:** identify the interaction boundaries through which a service is consumed or made available.
- **Operational impact assessment:** understand which interfaces may be affected by service or component lifecycle changes.
- **Partner and customer integration visibility:** distinguish externally oriented interaction boundaries from internal ones.
- **Process and information-flow analysis:** connect business activity and information exchange to the system boundaries that support them.
- **Change and investment planning:** establish a more complete view of integration scope before modernisation, replacement or consolidation.
- **Assurance and accountability:** inspect the evidence and lifecycle posture behind catalogue entries rather than relying on informal inventories.

### Architecture and engineering uses

- **Integration architecture:** compare interface kinds and interaction patterns across systems.
- **Solution design:** identify existing boundaries that may be reused, extended or retired.
- **API and contract alignment:** trace the distinction and relationship between an interface and the API contract that specifies it.
- **Dependency and change analysis:** follow typed relationships from services and components to interfaces.
- **Platform planning:** understand the boundaries that integration platforms and runtime technologies need to operationalise.
- **Architecture analysis automation:** use structured records and registries as inputs to repeatable queries and tools.

The catalogue is an architectural reference, not a substitute for runtime observability, operational monitoring, security assessment or a detailed API specification.

## Relationships to other catalogues

The Integration Interface catalogue participates in a network of related, independently governed OpenDEA assets.

| Related catalogue | Entity | Relationship to an interface | Current catalogue context |
|---|---|---|---|
| [Information System Services](https://github.com/technehub-labs/dea-catalog-information-system-services) | `dea:InformationSystemService` (ISS) | A service exposes an interface through `dea:exposes` | Populated; 624 service-originating exposure edges are asserted in this catalogue |
| [Application Components](https://github.com/technehub-labs/dea-catalog-application-components) | `dea:InformationSystemComponent` (ISC) | A component exposes an interface through `dea:exposes` | Populated; component-bound records and legacy anchors are represented |
| [API Contracts](https://github.com/technehub-labs/dea-catalog-api-contracts) | `dea:API` | An API contract specifies an interface through `dea:specifies` | Separate populated catalogue; 627 API records are distinct from this catalogue's 627 interface records |
| [System Functions](https://github.com/technehub-labs/dea-catalog-system-functions) | Information System Function | Provides a related system-function context for legacy interface references | Related semantic asset; not the owner of this catalogue's interface records |

The registration decision recorded in CR-IS-CAT-04C establishes this repository as the canonical home for `dea:IntegrationInterface`, while `dea-catalog-api-contracts` retains `dea:API`. The two catalogues' 627-record populations correspond at the boundary level but use different entity identities, identifier namespaces and record structures. They must not be treated as duplicate catalogues or merged populations.

### Relationship semantics

| Relationship | Meaning from the interface perspective | Authority and representation |
|---|---|---|
| `dea:exposes` | A service or component exposes the interface | Asserted in this catalogue's relationship registry |
| `dea:specifies` | An API contract specifies the interface | Relationship owned by the API catalogue |
| `dea:uses` | A consumer uses the interface | Defined relationship vocabulary; assert only where supported by governed relationship data |
| `dea:exchanges` | Information or functionality is exchanged across the boundary | Contextual relationship vocabulary |

Typed relationship connections are maintained in [the relationship registry](./relationships/v1-alpha/relationships.yaml), not duplicated as informal inline relationship statements on individual records. A relationship being part of the vocabulary does not, by itself, mean that every possible edge has been asserted or populated.

## Classification

Each record is classified across three axes. The controlled vocabularies and their derivation rules are maintained in [TAXONOMY.md](./docs/TAXONOMY.md).

| Axis | What it answers | Values |
|---|---|---|
| Interface kind | What kind of interaction boundary is represented? | REST API, message topic, event stream, file transfer, RPC, database access, mixed, other |
| Consumer class | What class of consumer interacts with the boundary? | Internal application, internal analyst, internal machine, external partner, external customer, mixed |
| Interaction pattern | How does the interaction occur? | Request-response, event-push, event-subscribe, streaming, batch, mixed |

A record occupies one value on each axis. The taxonomy defines the permitted values and how classifications are assigned; the labels above are reader-facing descriptions of the controlled terms.

## Catalogue contents

The current catalogue is populated and contains:

- **627 admitted Integration Interface records** under `entities/v1-alpha/interfaces/`.
- **37 system-class groupings** represented in the population.
- A typed relationship registry containing **627 `dea:exposes` edges**.
- A machine-readable JSON Schema for record validation.
- Three first-class classification axes.
- Eight CI validation gates covering parsing, pointer consistency, schema projection, writing rules, record posture, taxonomy, evidence and reference integrity.
- Pinned snapshots of related semantic architecture assets used for deterministic reference validation.

The catalogue population includes deterministically derived service-exposure records and five legacy anchors retained to preserve existing Information System Function and component relationships. See [Foundations](./docs/FOUNDATIONS.md) for the population reconciliation and admission method.

## Record anatomy and admission

A record is a governed catalogue instance, not an informal integration note. It has a canonical OpenDEA identifier, a declared lifecycle state, one binding to an exposing service or component, classification values and citable evidence.

Admission is governed by the following principles:

1. **Boundary and substitutability:** the same interaction boundary must be capable of being operationalised through materially different vendor implementations.
2. **Exactly one binding:** each record binds to one service or one component, never both and never neither.
3. **Evidence:** the record identifies the semantic basis, admitting change request and corroborating evidence.
4. **Canonical identity:** vendor product names and external identifiers are evidence or references, not canonical OpenDEA entity identities.
5. **Declared lifecycle:** the record carries a lifecycle state from the governed vocabulary.
6. **Reproducible population:** population-scale derivation must be deterministic and repeatable.

The evidence threshold includes corroboration from at least three distinct vendor systems. This is evidence that the boundary is implementable, not a claim that any vendor product is the boundary.

Read [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md) for the complete record requirements and [FOUNDATIONS.md](./docs/FOUNDATIONS.md) for the rationale, admission rules and decision register.

## Technical use and engineering

Engineers and tool builders can use the repository's structured assets directly:

- Read individual YAML records under `entities/v1-alpha/interfaces/`.
- Validate record shape against [the JSON Schema](./schemas/integration-interface.schema.json).
- Resolve typed edges from [the relationship registry](./relationships/v1-alpha/relationships.yaml).
- Inspect the controlled terms and classification rules in [TAXONOMY.md](./docs/TAXONOMY.md).
- Review evidence expectations in [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md).
- Review pinned reference snapshots in `docs/is-semantic-architecture/`.
- Run the repository validation scripts and CI workflow before proposing changes.
- Run [scripts/query_catalogue.py](./scripts/query_catalogue.py) for canonical-ID, classification, binding and exposure queries with a versioned JSON response envelope.
- Use the [Consumer Integration Profiles](./docs/CONSUMER-INTEGRATION.md) and [reference consumer](./examples/consumers/architecture-impact.py) to apply the query and analytical contracts in architecture tools, AI agents, data pipelines and catalogue viewers.
- Follow the [Query Interface](./docs/QUERY-INTERFACE.md) contract and [Catalogue Exploration and Practical Usage guide](./docs/EXPLORATION-AND-USAGE.md) for record navigation, structured queries, relationship traversal, cross-catalogue resolution, impact analysis and local validation.
- Review [Applied Reference Scenarios](./docs/REFERENCE-SCENARIOS.md) for worked service-bound and component-bound traces, classification comparisons, bounded impact analysis and governance interpretation.\n- Use the [Cross-Catalogue Traceability resolver](./docs/CROSS-CATALOGUE-TRACEABILITY.md) to resolve exact exposure assertions, API specification assertions and separately labelled System Function context across pinned or explicitly supplied catalogue checkouts.

Consumers should preserve canonical identifiers, source provenance and relationship direction. Do not infer an asserted relationship merely because two records are related conceptually, and do not treat a vendor reference as a canonical entity.

## Machine consumption

The catalogue is designed to support both human inspection and deterministic machine processing. Machine consumers should:

- treat the OpenDEA entity identifier and record identifier as stable semantic references within their declared scope;
- validate records against the published schema and controlled taxonomy;
- resolve cross-catalogue bindings against the pinned snapshots or an explicitly versioned source;
- consume typed relationship edges from the relationship registry, or use the [read-only query CLI](./docs/QUERY-INTERFACE.md) to retrieve records and their matching exposure assertions;
- preserve evidence, lifecycle and provenance fields when transforming or indexing records;
- distinguish asserted relationships from conceptual possibilities, inferred links or incomplete coverage.

AI agents may use these assets for architecture discovery, dependency analysis, impact assessment and evidence-oriented reasoning. They must not elevate an inferred edge, a vendor corroboration or an unverified external reference into a governed fact.

The [Consumer Integration Profiles](./docs/CONSUMER-INTEGRATION.md) define repeatable consumption patterns and authority constraints for architecture tools, AI agents, data pipelines and catalogue viewers. The executable architecture-impact example demonstrates a bounded consumer report over asserted `dea:exposes` relationships.

## Learning path

A useful sequence for someone new to the concept is:

1. Read this page's [definition and concept distinctions](#what-the-catalogue-represents).
2. Review the entity definition in the [Metamodel Explorer](https://technehub-labs.github.io/metamodel/?entity=IFI) and the relevant [metamodel source](https://github.com/technehub-labs/dea-metamodel).
3. Read [Foundations](./docs/FOUNDATIONS.md) to understand why the boundary is admitted and how it is distinguished from a service, component, API contract and implementation.
4. Read [Taxonomy](./docs/TAXONOMY.md) to understand the classification dimensions.
5. Inspect [the Record Standard](./docs/RECORD-STANDARD.md), then sample records and their corresponding relationship entries.
6. Follow the links in [Relationships to other catalogues](#relationships-to-other-catalogues) to understand the wider system context.

## Repository contents

| Path | Purpose |
|---|---|
| `metamodel-pointer.yaml` | Machine-readable pointer to the allocated metamodel entity and catalogue registration |
| `docs/FOUNDATIONS.md` | Scope, admission method, rationale and decision-points register |
| `docs/TAXONOMY.md` | Classification axes, controlled vocabularies and derivation rules |
| `docs/RECORD-STANDARD.md` | Record structure, evidence and writing requirements |
| `docs/EXPLORATION-AND-USAGE.md` | Practical navigation, query examples, relationship traversal, impact analysis and validation |
| `docs/ANALYTICAL-OUTPUTS.md` | Reproducible JSON profile and CSV interface-to-exposer projection |
| `docs/QUERY-INTERFACE.md` | Read-only query CLI, filter semantics and versioned JSON response contract |
| `docs/CONSUMER-INTEGRATION.md` | Consumer contracts, integration profiles, authority rules and reference implementation |\n| `docs/CROSS-CATALOGUE-TRACEABILITY.md` | Cross-catalogue resolution rules, source authority, output contract and usage |
| `scripts/query_catalogue.py` | Local, read-only Integration Interface query CLI |\n| `scripts/resolve_cross_catalogue.py` | Read-only resolver for exposure, API specification and System Function traceability |
| `examples/consumer-profiles/` | Declarative profiles for architecture, AI-agent, data-pipeline and viewer consumers |
| `examples/consumers/architecture-impact.py` | Executable architecture-impact consumer over asserted exposure relationships |
| `docs/REFERENCE-SCENARIOS.md` | Worked architectural analyses grounded in current records and asserted relationships |
| `docs/is-semantic-architecture/` | Pinned source snapshots used for deterministic cross-catalogue validation |
| `schemas/integration-interface.schema.json` | Machine-readable catalogue record schema |
| `entities/v1-alpha/interfaces/` | Admitted Integration Interface records |
| `relationships/v1-alpha/` | Typed relationship registry |
| `scripts/` | Validation, evidence and reference-integrity checks |
| `change-requests/` | Governed decisions and changes to catalogue foundations and population |
| `.github/workflows/` | Automated validation and CI gates |

## Governance and change control

The catalogue is governed through explicit change requests. The authority to change an artefact depends on the artefact's role.

| Artefact or concern | Change authority |
|---|---|
| Entity semantics and canonical metamodel allocation | OpenDEA metamodel and architecture governance processes |
| Catalogue records and relationship registry | This repository, through an approved change request |
| Record schema projection | This repository, through a change request aligned to the metamodel |
| Taxonomy and admission method | This repository, through a change request |
| Published projections and viewer presentation | Consuming tools; they do not supersede this catalogue as source authority |

The repository's registration as the canonical `dea:IntegrationInterface` catalogue home was recorded in [CR-IS-CAT-04C](./change-requests/CR-IS-CAT-04C-registration.md), following the metamodel allocation update in CR-MET-023. The repository name and the semantic identity of the entity are separate concerns; consumers should use the canonical entity and record identifiers rather than infer identity from a repository slug.

### Contributing

Population or changes to admitted records require an approved change request. Start with [Foundations](./docs/FOUNDATIONS.md), confirm the record requirements in [RECORD-STANDARD.md](./docs/RECORD-STANDARD.md), and ensure the proposed changes satisfy the taxonomy, evidence and reference-integrity gates.

Do not edit `metamodel-pointer.yaml` manually. Changes to the metamodel allocation must be made through the authoritative OpenDEA model and its governance process.

## Current status

**Populated.** The catalogue currently contains 627 admitted Integration Interface records and the associated relationship registry and validation controls. Its scope is the governed representation of integration boundaries; it is not a live inventory of deployed endpoints, a runtime monitoring service or a substitute for API specifications.

---

**Catalogue identity:** `dea:IntegrationInterface`  
**Class alias:** `IFI`  
**Canonical repository:** [dea-catalog-integration-interfaces](https://github.com/technehub-labs/dea-catalog-integration-interfaces)
