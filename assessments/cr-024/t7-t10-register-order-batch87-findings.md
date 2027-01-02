# CR-024 T7+T9 register batch 87 findings: records 181-186 in register order

Review date: 2027-01-02. Scope: T7+T9 register batch 87.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 15 unique declared identifiers. Ratings are 0 partial / 3 capability_only / 0 contradictory / 15 unsupported / 0 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 6 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Transactional Email

- Interface: `dea:integration-interface-email-delivery-platform-email-delivery-transactional-email`.
- Declared boundary: `message-topic` / `mixed` / `event-push`; Declared consumer class mixed; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Aggregated service contract of the Email Delivery sub-system of a Email Delivery Platform: Send transactional email via API.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common transactional email resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared mixed message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SendGrid / Twilio / SG-EML-001**: `unsupported`. The complete first-party SendGrid / Twilio read was reviewed for Transactional Email and does not substantiate that scoped capability. Source-scope sentence: "## Dynamic email templates pricing ### Access dynamic templates with our SendGrid Email API Get dynamic templates with all SendGrid Email API plans, plus powerful sending features, advanced analytics, and dedicated support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SendGrid / Twilio evidence is qualified against the generic declared system reference for Transactional Email. It does not establish the declared message-topic mixed event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Dynamic email templates: https://sendgrid.com/en-us/solutions/email-api/dynamic-email-templates

  - **Mailgun / MLG-EML-001**: `capability_only`. The saved first-party Mailgun source states: "It may be safer to use a completely separate domain (not a subdomain of your primary corporate domain) for sending marketing or even transactional email if you are worried about issues with domain reputation." This substantiates only the named product capability adjacent to Transactional Email, not the generic declared system boundary.
    - Limit: The named Mailgun evidence is qualified against the generic declared system reference for Transactional Email. It does not establish the declared message-topic mixed event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Deliverability and Reputation FAQ: https://documentation.mailgun.com/docs/mailgun/faq/deliver-rep

  - **AWS / AWS-EML-001**: `unsupported`. The complete first-party AWS read was reviewed for Transactional Email and does not substantiate that scoped capability. Source-scope sentence: "If you're sure that the email address that you're trying to send to is valid, you can override the global suppression list by making sure the address isn't listed in your account-level suppression list and SES will still attempt delivery, but if it bounces, the bounce will affect your own reputation, but no one else will get bounces because they can’t send to that email address if they aren’t using their own account-level suppression list." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named AWS evidence is qualified against the generic declared system reference for Transactional Email. It does not establish the declared message-topic mixed event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Managing deliverability and sender reputation in Amazon SES - Amazon Simple Email Service: https://docs.aws.amazon.com/ses/latest/dg/send-email-concepts-deliverability.html

### Webhook Event

- Interface: `dea:integration-interface-email-delivery-platform-email-delivery-webhook-event`.
- Declared boundary: `message-topic` / `internal-machine` / `event-push`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-push provider-consumer direction..
- Pinned offering: Service contract of the Email Delivery sub-system of a Email Delivery Platform: Posts engagement events to webhooks.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-push contract is established. Common webhook event resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-push boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. SG-EML-002 retains 5 global memberships across pinned interfaces; MLG-EML-002 retains 5 global memberships across pinned interfaces; AWS-EML-002 retains 5 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **SendGrid / Twilio / SG-EML-002**: `unsupported`. The complete first-party SendGrid / Twilio read was reviewed for Webhook Event and does not substantiate that scoped capability. Source-scope sentence: "## Dynamic email templates pricing ### Access dynamic templates with our SendGrid Email API Get dynamic templates with all SendGrid Email API plans, plus powerful sending features, advanced analytics, and dedicated support." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named SendGrid / Twilio evidence is qualified against the generic declared system reference for Webhook Event. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Dynamic email templates: https://sendgrid.com/en-us/solutions/email-api/dynamic-email-templates

  - **Mailgun / MLG-EML-002**: `unsupported`. The complete first-party Mailgun read was reviewed for Webhook Event and does not substantiate that scoped capability. Source-scope sentence: "Many organizations also have unique subdomains for sending emails from sales, customer service, event registration, and more." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Mailgun evidence is qualified against the generic declared system reference for Webhook Event. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: How Email Sender Reputation Impacts Inbox Placement - Transactional Email API Service For Developers | Mailgun: https://www.mailgun.com/state-of-email-deliverability/chapter/email-sender-reputation/

  - **AWS / AWS-EML-002**: `unsupported`. The complete first-party AWS read was reviewed for Webhook Event and does not substantiate that scoped capability. Source-scope sentence: "For more information, see Setting up event notifications for Amazon SES." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named AWS evidence is qualified against the generic declared system reference for Webhook Event. It does not establish the declared message-topic internal-machine event-push provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Managing deliverability and sender reputation in Amazon SES - Amazon Simple Email Service: https://docs.aws.amazon.com/ses/latest/dg/send-email-concepts-deliverability.html

### Broker High Availability

- Interface: `dea:integration-interface-event-streaming-platform-event-streaming-platform-broker-high-availability`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Event Streaming Platform sub-system of a Event Streaming Platform: Elect partition leaders on broker failure; Maintain in-sync replica sets (ISR).
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common broker high availability resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Apache Software Foundation / KF-ESP-003**: `unsupported`. The complete first-party Apache Software Foundation read was reviewed for Broker High Availability and does not substantiate that scoped capability. Source-scope sentence: "#### High Availability Stretch clusters efficiently over availability zones or connect separate clusters across geographic regions." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Apache Software Foundation evidence is qualified against the generic declared system reference for Broker High Availability. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Apache Kafka: https://kafka.apache.org/

  - **Confluent / CNF-ESP-003**: `unsupported`. The complete first-party Confluent read was reviewed for Broker High Availability and does not substantiate that scoped capability. Source-scope sentence: "Deploy and Operate Confluent Platform with Confluent for Kubernetes # Scale Confluent Platform Clusters and Balance Data Using Confluent for Kubernetes For meeting changing workload demands and ensuring high availability and performance, you can use Confluent for Kubernetes (CFK) to easily scale your Apache Kafka® clusters and other Confluent Platform components up or down." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Confluent evidence is qualified against the generic declared system reference for Broker High Availability. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Scale Confluent Platform Clusters and Balance Data Using Confluent for Kubernetes | Confluent Documentation: https://docs.confluent.io/operator/current/co-scale-cluster.html

  - **AWS / AWS-ESP-003**: `unsupported`. The complete first-party AWS read was reviewed for Broker High Availability and does not substantiate that scoped capability. Source-scope sentence: "If the number of partitions per broker exceeds the maximum allowed value and your cluster becomes overloaded, you will be prevented from performing the following operations: * Update the cluster configuration * Update the cluster to a smaller broker size * Associate an AWS Secrets Manager secret with a cluster that has SASL/SCRAM authentication A high number of partitions can also result in missing Kafka metrics on CloudWatch and on Prometheus scraping." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named AWS evidence is qualified against the generic declared system reference for Broker High Availability. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Best practices for Standard brokers - Amazon Managed Streaming for Apache Kafka: https://docs.aws.amazon.com/msk/latest/developerguide/bestpractices.html

### Cluster Balancing

- Interface: `dea:integration-interface-event-streaming-platform-event-streaming-platform-cluster-balancing`.
- Declared boundary: `file-transfer` / `internal-machine` / `batch`; Declared consumer class internal-machine; located evidence does not verify one declared file-transfer batch provider-consumer direction..
- Pinned offering: Service contract of the Event Streaming Platform sub-system of a Event Streaming Platform: Rebalances partition load across broker cluster members.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common file-transfer batch contract is established. Common cluster balancing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine file-transfer batch boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. KF-ESP-002 retains 2 global memberships across pinned interfaces; CNF-ESP-002 retains 2 global memberships across pinned interfaces; AWS-ESP-002 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Apache Software Foundation / KF-ESP-002**: `unsupported`. The complete first-party Apache Software Foundation read was reviewed for Cluster Balancing and does not substantiate that scoped capability. Source-scope sentence: "#### Scalable Scale production clusters up to a thousand brokers, trillions of messages per day, petabytes of data, hundreds of thousands of partitions." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Apache Software Foundation evidence is qualified against the generic declared system reference for Cluster Balancing. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Apache Kafka: https://kafka.apache.org/

  - **Confluent / CNF-ESP-002**: `capability_only`. The saved first-party Confluent source states: "kind: Kafka spec: configOverrides: server: - confluent.balancer.heal.uneven.load.trigger=ANY_UNEVEN_LOAD Copy kind: KRaftController spec: configOverrides: server: - confluent.balancer.heal.uneven.load.trigger=ANY_UNEVEN_LOAD Copy For a complete list of available settings you can use to control Self-Balancing, see Configuration Options and Commands for Self-Balancing Clusters." This substantiates only the named product capability adjacent to Cluster Balancing, not the generic declared system boundary.
    - Limit: The named Confluent evidence is qualified against the generic declared system reference for Cluster Balancing. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Scale Confluent Platform Clusters and Balance Data Using Confluent for Kubernetes | Confluent Documentation: https://docs.confluent.io/operator/current/co-scale-cluster.html

  - **AWS / AWS-ESP-002**: `unsupported`. The complete first-party AWS read was reviewed for Cluster Balancing and does not substantiate that scoped capability. Source-scope sentence: "If the number of partitions per broker exceeds the maximum allowed value and your cluster becomes overloaded, you will be prevented from performing the following operations: * Update the cluster configuration * Update the cluster to a smaller broker size * Associate an AWS Secrets Manager secret with a cluster that has SASL/SCRAM authentication A high number of partitions can also result in missing Kafka metrics on CloudWatch and on Prometheus scraping." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named AWS evidence is qualified against the generic declared system reference for Cluster Balancing. It does not establish the declared file-transfer internal-machine batch provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Best practices for Standard brokers - Amazon Managed Streaming for Apache Kafka: https://docs.aws.amazon.com/msk/latest/developerguide/bestpractices.html

### Connector Framework

- Interface: `dea:integration-interface-event-streaming-platform-event-streaming-platform-connector-framework`.
- Declared boundary: `message-topic` / `internal-machine` / `event-subscribe`; Declared consumer class internal-machine; located evidence does not verify one declared message-topic event-subscribe provider-consumer direction..
- Pinned offering: Aggregated service contract of the Event Streaming Platform sub-system of a Event Streaming Platform: Ingest sources and sink targets via a connector framework.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common message-topic event-subscribe contract is established. Common connector framework resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine message-topic event-subscribe boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 3 unsupported; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Apache Software Foundation / KF-ESP-007**: `unsupported`. The complete first-party Apache Software Foundation read was reviewed for Connector Framework and does not substantiate that scoped capability. Source-scope sentence: "Learn MoreDownload *More than 80% of all Fortune 100 companies trust, and use Apache Kafka.* # Apache Kafka Apache Kafka is an open-source distributed event streaming platform used by thousands of companies for high-performance data pipelines, streaming analytics, data integration, and mission-critical applications." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Apache Software Foundation evidence is qualified against the generic declared system reference for Connector Framework. It does not establish the declared message-topic internal-machine event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Apache Kafka: https://kafka.apache.org/

  - **Confluent / CNF-ESP-007**: `unsupported`. The complete first-party Confluent read was reviewed for Connector Framework and does not substantiate that scoped capability. Source-scope sentence: "If you want to use RAID disks, the recommendation is: * RAID 1 and RAID 10: Preferred * RAID 0: 2nd preferred * RAID 5: Not recommended Note If deploying Confluent Platform on AWS VMs and running Replicator as a connector, be aware that VMs with burstable CPU types (T2, T3, T3a, and T4g) will not support high throughput streaming workloads." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Confluent evidence is qualified against the generic declared system reference for Connector Framework. It does not establish the declared message-topic internal-machine event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Confluent Platform System Requirements | Confluent Documentation: https://docs.confluent.io/platform/current/installation/system-requirements.html

  - **AWS / AWS-ESP-007**: `unsupported`. The complete first-party AWS read was reviewed for Connector Framework and does not substantiate that scoped capability. Source-scope sentence: "If the number of partitions per broker exceeds the maximum allowed value and your cluster becomes overloaded, you will be prevented from performing the following operations: * Update the cluster configuration * Update the cluster to a smaller broker size * Associate an AWS Secrets Manager secret with a cluster that has SASL/SCRAM authentication A high number of partitions can also result in missing Kafka metrics on CloudWatch and on Prometheus scraping." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named AWS evidence is qualified against the generic declared system reference for Connector Framework. It does not establish the declared message-topic internal-machine event-subscribe provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Best practices for Standard brokers - Amazon Managed Streaming for Apache Kafka: https://docs.aws.amazon.com/msk/latest/developerguide/bestpractices.html

### Consumer Group Offset

- Interface: `dea:integration-interface-event-streaming-platform-event-streaming-platform-consumer-group-offset`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Event Streaming Platform sub-system of a Event Streaming Platform: Commit consumer group offsets; Monitor consumer lag metrics.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common consumer group offset resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 1 capability_only, 2 unsupported; 1 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. KF-ESP-002 retains 2 global memberships across pinned interfaces; CNF-ESP-002 retains 2 global memberships across pinned interfaces; AWS-ESP-002 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Apache Software Foundation / KF-ESP-002**: `unsupported`. The complete first-party Apache Software Foundation read was reviewed for Consumer Group Offset and does not substantiate that scoped capability. Source-scope sentence: "Learn MoreDownload *More than 80% of all Fortune 100 companies trust, and use Apache Kafka.* # Apache Kafka Apache Kafka is an open-source distributed event streaming platform used by thousands of companies for high-performance data pipelines, streaming analytics, data integration, and mission-critical applications." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Apache Software Foundation evidence is qualified against the generic declared system reference for Consumer Group Offset. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Apache Kafka: https://kafka.apache.org/

  - **Confluent / CNF-ESP-002**: `unsupported`. The complete first-party Confluent read was reviewed for Consumer Group Offset and does not substantiate that scoped capability. Source-scope sentence: "`9223372036854775807` | It has the same semantics and behavior as `confluent.balancer.producer.in.max.bytes.per.second`, but it is associated with `confluent.broker.limit.consumer.bytes.per.second`." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Confluent evidence is qualified against the generic declared system reference for Consumer Group Offset. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Scale Confluent Platform Clusters and Balance Data Using Confluent for Kubernetes | Confluent Documentation: https://docs.confluent.io/operator/current/co-scale-cluster.html

  - **AWS / AWS-ESP-002**: `capability_only`. The saved first-party AWS source states: "This effect is compounded by a high number of consumer groups because each combination of consumer group, topic, and partition results in a tracked offset entry." This substantiates only the named product capability adjacent to Consumer Group Offset, not the generic declared system boundary.
    - Limit: The named AWS evidence is qualified against the generic declared system reference for Consumer Group Offset. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Best practices for Standard brokers - Amazon Managed Streaming for Apache Kafka: https://docs.aws.amazon.com/msk/latest/developerguide/bestpractices.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|

## Source appendix

- https://sendgrid.com/en-us/solutions/email-api/dynamic-email-templates
- https://documentation.mailgun.com/docs/mailgun/faq/deliver-rep
- https://docs.aws.amazon.com/ses/latest/dg/send-email-concepts-deliverability.html
- https://www.mailgun.com/state-of-email-deliverability/chapter/email-sender-reputation/
- https://kafka.apache.org/
- https://docs.confluent.io/operator/current/co-scale-cluster.html
- https://docs.aws.amazon.com/msk/latest/developerguide/bestpractices.html
- https://docs.confluent.io/platform/current/installation/system-requirements.html

## Coverage and handoff

Coverage becomes 534 reviewed / 93 unreviewed / 1602 vendor-source rows. Tranche status: T7 complete 93/93; T8 in progress 38/48; T9 in progress 58/71; T10 in progress 3/73. Batch 88 should review those next 6 records after updated main and green CI are confirmed. 6 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
