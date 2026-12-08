# Integration Interface Conceptual Models

This document provides the conceptual diagrams for the Integration Interface catalogue. It is intended to support business understanding, architecture analysis, implementation, governance and machine consumption.

The diagrams describe the current governed model. Where a relationship is defined conceptually but is not asserted in this catalogue's relationship registry, it is explicitly shown as a proposed or unpopulated relationship rather than as an established fact.

## 1. Position in OpenDEA and authority boundaries

OpenDEA separates semantic definition, architectural allocation, governed catalogue instances and consuming tools. Each layer has a distinct authority.

```mermaid
flowchart TB
    subgraph SEM["Semantic authority"]
        MM["dea-metamodel<br/>Defines dea:IntegrationInterface,<br/>identity and relationship semantics"]
    end

    subgraph ARCH["Architecture context and allocation"]
        AF["dea-architecture-framework<br/>Allocates concepts to the<br/>OpenDEA architecture"]
    end

    subgraph INST["Governed catalogue instances"]
        IF["dea-catalog-integration-interfaces<br/>Canonical IFI records<br/>and typed relationship registry"]
        ISS["dea-catalog-information-system-services<br/>Service records"]
        ISC["dea-catalog-application-components<br/>Component records"]
        API["dea-catalog-api-contracts<br/>API contract records"]
    end

    subgraph CONSUME["Presentation and consumption"]
        VIEW["dea-web-viewer<br/>Browse and explore published assets"]
        OTHER["Other tools and machine consumers<br/>Query, analyse and transform governed assets"]
    end

    MM -->|"defines entity semantics"| IF
    AF -->|"provides architecture allocation"| IF
    ISS -->|"service bindings and exposure context"| IF
    ISC -->|"component bindings and exposure context"| IF
    API -.->|"separate API entity; specifies interface"| IF
    IF -->|"published catalogue data"| VIEW
    IF -->|"structured records and relationships"| OTHER

    classDef authority fill:#e8f1fb,stroke:#315b85,color:#142b43
    classDef catalogue fill:#eaf5ed,stroke:#3e7550,color:#173522
    classDef consumer fill:#f4f0fa,stroke:#735b91,color:#2e2140
    class MM,AF authority
    class IF,ISS,ISC,API catalogue
    class VIEW,OTHER consumer
```

**Interpretation**

- The metamodel defines what an Integration Interface means. This catalogue does not redefine that meaning.
- The architecture framework provides the architectural allocation context.
- This repository is authoritative for its admitted IFI records and its relationship registry, not for sibling catalogue records.
- The viewer and other tools consume or project governed assets. They do not replace the source repositories.
- The API catalogue is a separate entity catalogue. Its relationship to IFI is described in the next models.

## 2. Service, component, interface and API contract

The central distinction is between the system element that exposes an interaction boundary and the contract artefact that specifies that boundary.

```mermaid
flowchart LR
    ISS["Information System Service<br/>dea:InformationSystemService"]
    ISC["Information System Component<br/>dea:InformationSystemComponent"]
    IFI["Integration Interface<br/>dea:IntegrationInterface"]
    API["API contract<br/>dea:API"]
    CON["Internal or external<br/>consumer"]
    RT["Integration runtime<br/>gateway, broker, bus,<br/>adapter or platform"]

    ISS -->|"dea:exposes"| IFI
    ISC -->|"dea:exposes"| IFI
    API -.->|"dea:specifies"| IFI
    CON -.->|"uses the boundary<br/>(contextual relationship)"| IFI
    RT -.->|"implements or operationalises<br/>the boundary"| IFI

    classDef entity fill:#eaf5ed,stroke:#3e7550,color:#173522
    classDef artefact fill:#e8f1fb,stroke:#315b85,color:#142b43
    classDef external fill:#f4f0fa,stroke:#735b91,color:#2e2140
    class ISS,ISC,IFI entity
    class API artefact
    class CON,RT external
```

**Relationship status**

| Diagram edge | Meaning | Status in this catalogue |
|---|---|---|
| Service `dea:exposes` Interface | A service exposes an interaction boundary | Asserted in the IF relationship registry |
| Component `dea:exposes` Interface | A component exposes an interaction boundary | Asserted in the IF relationship registry |
| API `dea:specifies` Interface | An API contract specifies the interaction boundary | Defined by the metamodel; API-catalogue relationship responsibility. Do not infer that every corresponding edge is currently populated |
| Consumer uses Interface | A consumer interacts through the boundary | Conceptual relationship vocabulary; assert only when governed evidence exists |
| Runtime implements Interface | Technology operationalises the boundary | Implementation context, not an IFI entity-to-entity relationship asserted by this catalogue |

The solid arrows in this model represent the asserted `dea:exposes` relationship type. Dashed arrows deliberately identify contextual or separately governed relationships. They are not evidence that those edges exist in this catalogue's registry.

## 3. Cross-catalogue relationship model

The current relationship registry contains **627 active `dea:exposes` assertions**: 624 service-originating edges and 3 component-originating edges. The registry is the source for these typed assertions; record bindings provide the corresponding cross-catalogue references and validation context.

```mermaid
flowchart TB
    subgraph SERVICE["Information System Services catalogue (ISS)"]
        S["Service records"]
    end

    subgraph COMPONENT["Application Components catalogue (ISC)"]
        C["Component records"]
    end

    subgraph IF_CATALOGUE["Integration Interface catalogue (this repository)"]
        R["relationships/v1-alpha/relationships.yaml<br/>Typed relationship registry"]
        I["627 Integration Interface records<br/>entities/v1-alpha/interfaces/"]
    end

    subgraph API_CATALOGUE["API Contracts catalogue"]
        A["API contract records"]
    end

    S -->|"dea:exposes<br/>624 asserted edges"| R
    C -->|"dea:exposes<br/>3 asserted edges"| R
    R -->|"targets"| I
    A -.->|"dea:specifies<br/>separate catalogue responsibility;<br/>not asserted in this IF registry"| I

    classDef source fill:#e8f1fb,stroke:#315b85,color:#142b43
    classDef authority fill:#eaf5ed,stroke:#3e7550,color:#173522
    classDef pending fill:#fff5e6,stroke:#9b6a25,color:#51370d
    class S,C source
    class R,I authority
    class A pending
```

### Reading and validating the relationships

1. Resolve the service or component identifier against its corresponding pinned catalogue snapshot.
2. Read the typed relationship entry from the IF relationship registry.
3. Confirm the target identifier resolves to an admitted IFI record.
4. Preserve the relationship type, provenance, evidence, validity status and effective version when consuming or transforming the edge.
5. Treat a conceptual relationship, a vocabulary term or an inferred association as distinct from an asserted registry entry.

The API-to-interface relationship is intentionally shown separately. The API catalogue contains API contract records, while this catalogue contains Integration Interface records. The populations are semantically distinct even where records correspond at the boundary level.

## 4. Classification and admission model

Classification describes the type of interface. It does not establish identity: distinct interface records may occupy the same classification cell.

```mermaid
flowchart TB
    CAND["Candidate interaction boundary"]
    TEST{"Can the same boundary be<br/>operationalised by materially<br/>different vendor implementations?"}
    BIND{"Exactly one binding?"}
    SERVICE["Service-bound record"]
    COMPONENT["Component-bound record"]
    SCLASS["Inherit consumer class<br/>and interaction pattern from ISS"]
    CKLASS["Assert consumer class and<br/>interaction pattern; corroborate"]
    KIND1["Derive interface kind from<br/>the service interaction pattern"]
    KIND2["Assert boundary kind using<br/>direct corroborating evidence"]
    EVID["Evidence and provenance<br/>including at least 3 distinct<br/>vendor systems"]
    VALID["Schema, taxonomy, evidence<br/>and reference-integrity gates"]
    ADMIT["Admitted Integration Interface record"]
    EDGE["Typed dea:exposes edge<br/>in relationship registry"]

    CAND --> TEST
    TEST -->|"No"| REJECT["Do not admit as an IFI boundary"]
    TEST -->|"Yes"| BIND
    BIND -->|"Neither or both"| REJECT
    BIND -->|"Service"| SERVICE
    BIND -->|"Component"| COMPONENT
    SERVICE --> SCLASS --> KIND1
    COMPONENT --> CKLASS --> KIND2
    KIND1 --> EVID
    KIND2 --> EVID
    EVID --> VALID --> ADMIT --> EDGE

    classDef decision fill:#fff5e6,stroke:#9b6a25,color:#51370d
    classDef accepted fill:#eaf5ed,stroke:#3e7550,color:#173522
    classDef rejected fill:#fbecec,stroke:#9c4545,color:#4b2020
    class TEST,BIND decision
    class ADMIT,EDGE accepted
    class REJECT rejected
```

### The three classification axes

| Axis | Question answered | Controlled values |
|---|---|---|
| `interface_kind` | What kind of boundary is this? | `rest-api`, `message-topic`, `event-stream`, `file-transfer`, `rpc`, `database-access`, `mixed`, `other` |
| `consumer_class` | What class of consumer does it serve? | `internal-application`, `internal-analyst`, `internal-machine`, `external-partner`, `external-customer`, `mixed` |
| `interaction_pattern` | How is the exchange shaped? | `request-response`, `event-push`, `event-subscribe`, `streaming`, `batch`, `mixed` |

For service-bound records, consumer class and interaction pattern are inherited from the bound ISS record. The interface kind is derived from the service interaction pattern according to the deterministic mapping in [TAXONOMY.md](./TAXONOMY.md). For component-bound records, consumer class and interaction pattern are asserted directly and corroborated; boundary kind is supported by direct evidence.

### Admission and assurance controls

Admission is not a classification exercise alone. A candidate must pass the boundary test, have exactly one service or component binding, carry canonical identity and lifecycle state, and include citable evidence. The vendor evidence threshold corroborates substitutability; vendor systems are not canonical interface identities.

The repository's eight CI gates check:

1. YAML and JSON parsing.
2. Metamodel pointer consistency.
3. Schema projection and record conformance.
4. Writing rules.
5. Record posture and population state.
6. Taxonomy fields, mirrors and bindings.
7. Evidence requirements.
8. Cross-catalogue reference integrity.

See [FOUNDATIONS.md](./FOUNDATIONS.md), [TAXONOMY.md](./TAXONOMY.md) and [RECORD-STANDARD.md](./RECORD-STANDARD.md) for the normative detail behind these diagrams.

## Diagram conventions

- **Solid arrows** represent relationships or flows asserted by the current catalogue model.
- **Dashed arrows** represent conceptual, contextual or separately governed relationships that must not be mistaken for populated assertions in this repository.
- The diagrams are explanatory views. The metamodel, catalogue records, relationship registry, schema and controlled documents remain the authoritative machine-readable and governed sources.
