# CR-024 T9 register batch 76 findings: records 115-120 in register order

Review date: 2027-01-02. Scope: T9 register batch 76.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 16 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- All 18 batch identifiers are unique across the pinned interface population.

## Record assessments

### Model Registry & Deployment

- Interface: `dea:integration-interface-data-lakehouse-platform-lakehouse-platform-model-registry-deployment`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Lakehouse Platform sub-system of a Data Lakehouse Platform: Register and deploy MLflow models.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common model registry and deployment resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Databricks / DB-LKP-005**: `unsupported`. The complete first-party Databricks read was reviewed for Model Registry & Deployment and does not substantiate that scoped capability. Source-scope sentence: "### Model serving​ For deploying models to production, MLflow significantly simplifies the process, providing single-click deployment as a batch job for large amounts of data or as a REST endpoint on an autoscaling cluster." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Databricks evidence is qualified against the generic declared system reference for Model Registry & Deployment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: How does Databricks support CI/CD for machine learning? | Databricks on AWS: https://docs.databricks.com/aws/en/machine-learning/mlops/ci-cd-for-ml

  - **Microsoft / MSF-LKP-005**: `unsupported`. The complete first-party Microsoft read was reviewed for Model Registry & Deployment and does not substantiate that scoped capability. Source-scope sentence: "## Related content * Lakehouse SQL analytics endpoint use cases * Create a Warehouse in Microsoft Fabric * Create a lakehouse in Microsoft Fabric * Create reports on Fabric Data Warehouse * Development and deployment * OneLake security for SQL analytics endpoints Reading mode disabled * * * ## Additional resources Training Module Get Started with Data Warehouses in Microsoft Fabric - Training Understand the key components and design considerations for implementation of data warehouses in Microsoft Fabric." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Model Registry & Deployment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: What Is Fabric Data Warehouse? - Microsoft Fabric: https://learn.microsoft.com/en-us/fabric/data-warehouse/data-warehousing

  - **Cloudera / CDP-LKP-005**: `unsupported`. The complete first-party Cloudera read was reviewed for Model Registry & Deployment and does not substantiate that scoped capability. Source-scope sentence: "For example, if you have three nodes with the following amounts of available resources: | Node | Available memory in MB | Available CPU in mCPU | | ----- | ---------------------- | --------------------- | | nodeA | 100,000 | 4,000 | | nodeB | 4,000 | 10,000 | | nodeC | 10,000 | 10,000 | YuniKorn makes the following sorting: | nodeB | 4,000 | 10,000 | | nodeA | 4,000 | 100,000 | | nodeC | 10,000 | 10,000 | If bin packing does not provide optimal results for the applications you run, consider selecting one of the other available sorting policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Cloudera evidence is qualified against the generic declared system reference for Model Registry & Deployment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Cloudera Data Engineering auto-scaling: https://docs.cloudera.com/data-engineering/cloud/overview/topics/cde-auto-scaling.html

### Notebook Job Scheduling

- Interface: `dea:integration-interface-data-lakehouse-platform-lakehouse-platform-notebook-job-scheduling`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Declared consumer class internal-machine; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Lakehouse Platform sub-system of a Data Lakehouse Platform: Schedule and execute notebook jobs.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common notebook job scheduling resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Databricks / DB-LKP-001**: `unsupported`. The complete first-party Databricks read was reviewed for Notebook Job Scheduling and does not substantiate that scoped capability. Source-scope sentence: "### Jobs​ A non-interactive mechanism for orchestrating and scheduling notebooks, libraries, and other tasks." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Databricks evidence is qualified against the generic declared system reference for Notebook Job Scheduling. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Databricks components | Databricks on AWS: https://docs.databricks.com/aws/en/getting-started/concepts

  - **Microsoft / MSF-LKP-001**: `unsupported`. The complete first-party Microsoft read was reviewed for Notebook Job Scheduling and does not substantiate that scoped capability. Source-scope sentence: "These include charting query results, coauthoring notebooks, scheduling regular executions, and triggering execution within Data Integration pipelines." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Notebook Job Scheduling. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Author and run T-SQL notebooks in Microsoft Fabric - Microsoft Fabric: https://learn.microsoft.com/en-us/fabric/data-engineering/author-tsql-notebook

  - **Cloudera / CDP-LKP-001**: `unsupported`. The complete first-party Cloudera read was reviewed for Notebook Job Scheduling and does not substantiate that scoped capability. Source-scope sentence: "## Service and virtual cluster auto-scaling🔗 Service and virtual cluster autoscaling uses Apache Yunikorn (Incubating) for resource scheduling to improve efficiency and utilization When you create a Cloudera Data Engineering service, you specify an instance type (size) and auto-scale range of instances." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Cloudera evidence is qualified against the generic declared system reference for Notebook Job Scheduling. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Cloudera Data Engineering auto-scaling: https://docs.cloudera.com/data-engineering/cloud/overview/topics/cde-auto-scaling.html

### Serverless Notebook

- Interface: `dea:integration-interface-data-lakehouse-platform-lakehouse-platform-serverless-notebook`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Lakehouse Platform sub-system of a Data Lakehouse Platform: Provision serverless notebook sessions.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common serverless notebook resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Databricks / DB-LKP-008**: `unsupported`. The complete first-party Databricks read was reviewed for Serverless Notebook and does not substantiate that scoped capability. Source-scope sentence: "### Notebook​ A web-based interface for creating data science and machine learning workflows that can contain runnable commands, visualizations, and narrative text." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Databricks evidence is qualified against the generic declared system reference for Serverless Notebook. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Databricks components | Databricks on AWS: https://docs.databricks.com/aws/en/getting-started/concepts

  - **Microsoft / MSF-LKP-008**: `unsupported`. The complete first-party Microsoft read was reviewed for Serverless Notebook and does not substantiate that scoped capability. Source-scope sentence: "In this article, you learn how to: * Create a T-SQL notebook * Add a warehouse or SQL analytics endpoint to a notebook * Create and run T-SQL code in a notebook * Use the charting features to graphically represent query outcomes * Save the query as a view or a table * Run cross warehouse queries * Skip the execution of non-T-SQL code ## Create a T-SQL notebook To get started with this experience, you can create a T-SQL notebook in the following ways: 1." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Serverless Notebook. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Author and run T-SQL notebooks in Microsoft Fabric - Microsoft Fabric: https://learn.microsoft.com/en-us/fabric/data-engineering/author-tsql-notebook

  - **Cloudera / CDP-LKP-008**: `unsupported`. The complete first-party Cloudera read was reviewed for Serverless Notebook and does not substantiate that scoped capability. Source-scope sentence: "For example, if you have three nodes with the following amounts of available resources: | Node | Available memory in MB | Available CPU in mCPU | | ----- | ---------------------- | --------------------- | | nodeA | 100,000 | 4,000 | | nodeB | 4,000 | 10,000 | | nodeC | 10,000 | 10,000 | YuniKorn makes the following sorting: | nodeB | 4,000 | 10,000 | | nodeA | 4,000 | 100,000 | | nodeC | 10,000 | 10,000 | If bin packing does not provide optimal results for the applications you run, consider selecting one of the other available sorting policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Cloudera evidence is qualified against the generic declared system reference for Serverless Notebook. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Cloudera Data Engineering auto-scaling: https://docs.cloudera.com/data-engineering/cloud/overview/topics/cde-auto-scaling.html

### SQL Warehouse Query

- Interface: `dea:integration-interface-data-lakehouse-platform-lakehouse-platform-sql-warehouse-query`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Lakehouse Platform sub-system of a Data Lakehouse Platform: Serve SQL warehouse queries.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common sql warehouse query resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unsupported; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Databricks / DB-LKP-007**: `capability_only`. The saved first-party Databricks source states: "### SQL warehouse​ A computation resource on which you run SQL queries." This substantiates only the named product capability adjacent to SQL Warehouse Query, not the generic declared system boundary.
    - Limit: The named Databricks evidence is qualified against the generic declared system reference for SQL Warehouse Query. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Databricks components | Databricks on AWS: https://docs.databricks.com/aws/en/getting-started/concepts

  - **Microsoft / MSF-LKP-007**: `capability_only`. The saved first-party Microsoft source states: "In this article, you learn how to: * Create a T-SQL notebook * Add a warehouse or SQL analytics endpoint to a notebook * Create and run T-SQL code in a notebook * Use the charting features to graphically represent query outcomes * Save the query as a view or a table * Run cross warehouse queries * Skip the execution of non-T-SQL code ## Create a T-SQL notebook To get started with this experience, you can create a T-SQL notebook in the following ways: 1." This substantiates only the named product capability adjacent to SQL Warehouse Query, not the generic declared system boundary.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for SQL Warehouse Query. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Author and run T-SQL notebooks in Microsoft Fabric - Microsoft Fabric: https://learn.microsoft.com/en-us/fabric/data-engineering/author-tsql-notebook

  - **Cloudera / CDP-LKP-007**: `unsupported`. The complete first-party Cloudera read was reviewed for SQL Warehouse Query and does not substantiate that scoped capability. Source-scope sentence: "For example, if you have three nodes with the following amounts of available resources: | Node | Available memory in MB | Available CPU in mCPU | | ----- | ---------------------- | --------------------- | | nodeA | 100,000 | 4,000 | | nodeB | 4,000 | 10,000 | | nodeC | 10,000 | 10,000 | YuniKorn makes the following sorting: | nodeB | 4,000 | 10,000 | | nodeA | 4,000 | 100,000 | | nodeC | 10,000 | 10,000 | If bin packing does not provide optimal results for the applications you run, consider selecting one of the other available sorting policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Cloudera evidence is qualified against the generic declared system reference for SQL Warehouse Query. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Cloudera Data Engineering auto-scaling: https://docs.cloudera.com/data-engineering/cloud/overview/topics/cde-auto-scaling.html

### Structured Streaming

- Interface: `dea:integration-interface-data-lakehouse-platform-lakehouse-platform-structured-streaming`.
- Declared boundary: `event-stream` / `internal-machine` / `streaming`; Declared consumer class internal-machine; located evidence does not verify one declared event-stream streaming provider-consumer direction..
- Pinned offering: Aggregated service contract of the Lakehouse Platform sub-system of a Data Lakehouse Platform: Process structured streaming micro-batches.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common event-stream streaming contract is established. Common structured streaming resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine event-stream streaming boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Databricks / DB-LKP-006**: `unsupported`. The complete first-party Databricks read was reviewed for Structured Streaming and does not substantiate that scoped capability. Source-scope sentence: "### Table​ Tables organize and govern access to structured data." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Databricks evidence is qualified against the generic declared system reference for Structured Streaming. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Databricks components | Databricks on AWS: https://docs.databricks.com/aws/en/getting-started/concepts

  - **Microsoft / MSF-LKP-006**: `unsupported`. The complete first-party Microsoft read was reviewed for Structured Streaming and does not substantiate that scoped capability. Source-scope sentence: "Best suited for semi-structured and structured data formats, the data warehouse is suitable for both beginner and experienced data professionals, offering simple and intuitive experiences." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Structured Streaming. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: What Is Fabric Data Warehouse? - Microsoft Fabric: https://learn.microsoft.com/en-us/fabric/data-warehouse/data-warehousing

  - **Cloudera / CDP-LKP-006**: `unsupported`. The complete first-party Cloudera read was reviewed for Structured Streaming and does not substantiate that scoped capability. Source-scope sentence: "For example, if you have three nodes with the following amounts of available resources: | Node | Available memory in MB | Available CPU in mCPU | | ----- | ---------------------- | --------------------- | | nodeA | 100,000 | 4,000 | | nodeB | 4,000 | 10,000 | | nodeC | 10,000 | 10,000 | YuniKorn makes the following sorting: | nodeB | 4,000 | 10,000 | | nodeA | 4,000 | 100,000 | | nodeC | 10,000 | 10,000 | If bin packing does not provide optimal results for the applications you run, consider selecting one of the other available sorting policies." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Cloudera evidence is qualified against the generic declared system reference for Structured Streaming. It does not establish the declared event-stream internal-machine streaming provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Cloudera Data Engineering auto-scaling: https://docs.cloudera.com/data-engineering/cloud/overview/topics/cde-auto-scaling.html

### Table Optimization

- Interface: `dea:integration-interface-data-lakehouse-platform-lakehouse-platform-table-optimization`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Declared consumer class internal-machine; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Aggregated service contract of the Lakehouse Platform sub-system of a Data Lakehouse Platform: Compact lakehouse table files via optimization runs.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common table optimization resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Databricks / DB-LKP-002**: `unsupported`. The complete first-party Databricks read was reviewed for Table Optimization and does not substantiate that scoped capability. Source-scope sentence: "### Catalog Explorer​ Catalog Explorer allows you to explore and manage data and AI assets, including schemas (databases), tables, models, volumes (non-tabular data), functions, and registered ML models." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Databricks evidence is qualified against the generic declared system reference for Table Optimization. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Databricks components | Databricks on AWS: https://docs.databricks.com/aws/en/getting-started/concepts

  - **Microsoft / MSF-LKP-002**: `unsupported`. The complete first-party Microsoft read was reviewed for Table Optimization and does not substantiate that scoped capability. Source-scope sentence: "In this article, you learn how to: * Create a T-SQL notebook * Add a warehouse or SQL analytics endpoint to a notebook * Create and run T-SQL code in a notebook * Use the charting features to graphically represent query outcomes * Save the query as a view or a table * Run cross warehouse queries * Skip the execution of non-T-SQL code ## Create a T-SQL notebook To get started with this experience, you can create a T-SQL notebook in the following ways: 1." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Microsoft evidence is qualified against the generic declared system reference for Table Optimization. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Author and run T-SQL notebooks in Microsoft Fabric - Microsoft Fabric: https://learn.microsoft.com/en-us/fabric/data-engineering/author-tsql-notebook

  - **Cloudera / CDP-LKP-002**: `unsupported`. The complete first-party Cloudera read was reviewed for Table Optimization and does not substantiate that scoped capability. Source-scope sentence: "The scaling metric responds to the increase or decrease in the nodes, but there may be cases where increasing or decreasing the number of nodes does not have an effect because of the kind of workload that is running or if there are limited regions for a table." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Cloudera evidence is qualified against the generic declared system reference for Table Optimization. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Autoscaling in public cloud environments: https://docs.cloudera.com/operational-database/cloud/concepts/topics/cod-auto-scaling.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://learn.microsoft.com/en-us/azure/service-fabric/how-to-managed-cluster-autoscale | wrong_product | No required product-identity phrase matched the URL or title. Product identity is evaluated from URL and title; no claim or absence inference is supported. |

## Source appendix

- https://docs.databricks.com/aws/en/machine-learning/mlops/ci-cd-for-ml
- https://learn.microsoft.com/en-us/fabric/data-warehouse/data-warehousing
- https://docs.cloudera.com/data-engineering/cloud/overview/topics/cde-auto-scaling.html
- https://docs.databricks.com/aws/en/getting-started/concepts
- https://learn.microsoft.com/en-us/fabric/data-engineering/author-tsql-notebook
- https://docs.cloudera.com/operational-database/cloud/concepts/topics/cod-auto-scaling.html

## Coverage and handoff

Coverage becomes 468 reviewed / 159 unreviewed / 1404 vendor-source rows. Tranche status: T7 in progress 61/93; T8 in progress 9/48; T9 in progress 53/71; T10 in progress 3/73. Batch 77 should review those next 6 records after updated main and green CI are confirmed. All 18 batch identifiers are unique across the pinned interface population. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
