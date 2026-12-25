# CR-024 Customer Impact Notification Interface evidence review

## Scope and pinned binding

This tranche reviews the service-bound interface:

- Interface: `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-customer-impact-notification`
- Bound service: `dea:information-system-service-telecom-operations-support-system-oss-fault-management-service-assurance-customer-impact-notification`
- Exposure relationship: `rel:if-0573-exposes`
- Declared systems: Ericsson OSS & Network Management, Nokia and Huawei.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `message-topic`, `external-customer` and `event-push`; it is `active/proposed`. The bound ISS service is also `active/proposed`, with `service_contract.contract_status: published`. Its offering is: “Notifies affected customers of service events.” Its declared consumers are external customers served by the Telecom Operations Support System.

The pinned ISS service record lists this interface in `exposed_via`. The pinned Integration Interface relationship registry contains active `rel:if-0573-exposes` from the Customer Impact Notification Service to this interface. The binding is consistent across the interface, service and relationship registry. It establishes association and exposure, not a complete customer notification contract or production admission.

## Vendor evidence findings

### Ericsson OSS & Network Management

Ericsson Expert Analytics identifies subscriber-impacting events and supports prioritized action. The Viettel deployment describes enriched notifications and prioritized notification routing. The Digital Nasional Berhad case study describes notification to service providers when 5G service impact occurs and real-time service-provider views.

This supports impact detection and notification routing within provider operations and service-provider ecosystems. It does not establish direct external-customer delivery, a customer-facing message-topic/event-push API, customer eligibility resolution, channel preferences, consent, payload schema, delivery receipts or retry semantics. Provider/NOC notifications must not be conflated with customer notifications.

### Nokia

Nokia NSP documents Kafka notifications for network events and alarms and REST/RESTCONF APIs for OSS clients. Its service-assurance capabilities support fault monitoring and impact analysis.

The documented notification consumers are OSS clients, not external customers. The reviewed sources do not describe customer targeting, message-topic subscriptions for customer applications, customer notification payloads, channels, preferences, consent or delivery guarantees. OSS event notification is not evidence of a customer-facing notification service.

### Huawei

Huawei SmartCare SOC describes a digital customer-care solution in which the DCC micro-engine analyzes customer/device experience, identifies likely causes and communicates corrective actions to the end user through a CSP self-care application. It also supports automatic trouble-ticket creation when a satisfactory resolution is not found.

This supports customer-facing corrective communication through a self-care application. It does not specify service-event outage notifications, a message-topic/event-push protocol, customer-impact event schema, eligibility/consent rules, channel routing, delivery receipts or retry semantics. A self-care corrective-action message is not equivalent to a general customer-impact notification event.

## Cross-vendor and boundary assessment

The three declared vendors support adjacent capabilities, but the target consumer and notification purpose differ materially:

- Ericsson supports subscriber-impact analytics and prioritized provider/service-provider notifications.
- Nokia supports event/alarm notifications to OSS clients, not external customers.
- Huawei supports customer-facing corrective actions through a self-care application.

The published service contract says “Notifies affected customers of service events,” while the interface is classified as a message topic with external-customer consumers and event-push interaction. The reviewed evidence does not establish a common customer-facing topic, customer targeting model, event envelope, channel or delivery contract. The sources also expose a semantic boundary question: provider/NOC notifications, customer self-care recommendations and direct external-customer service-event notifications are not interchangeable.

The service binding and active exposure relationship are correct. They do not establish that materially different vendor implementations expose the same external-customer event-push boundary. The substitutability assertion is therefore not independently substantiated at the technical interface level.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Define the event taxonomy, impact threshold and affected customer/service resolution rules.
2. Specify event scope, geography, time window, severity, restoration estimates and customer-facing content/localization.
3. Define destination/channel resolution, consent/preferences, opt-out and privacy/data-minimization controls.
4. Specify the message envelope, schema/version, topic/subscription model and recipient class.
5. Define delivery guarantees, ordering, acknowledgement/receipt, retry/fallback, expiry, deduplication, idempotency and throttling.
6. Define security, tenant isolation, audit lineage and evidence of notification delivery.
7. Separate provider/NOC notifications, customer self-care guidance and direct external-customer service-event notifications if these are different boundaries. Map each vendor product, recipient class and channel to the contract.

## Governance posture

This assessment is limited to the immutable source revisions listed above. It does not change the Integration Interface record, ISS service record, lifecycle state, approval state or exposure relationship. The reviewer recommendation is not an owner decision. The interface and service remain `active/proposed`; owner admission remains controlled by [Issue #12](https://github.com/technehub-labs/dea-catalog-integration-interfaces/issues/12).

Vendor evidence register: `vendor-source-evidence-customer-impact-notification-pilot.csv`.

Interface assessment register: `interface-boundary-assessment-customer-impact-notification-pilot.csv`.
