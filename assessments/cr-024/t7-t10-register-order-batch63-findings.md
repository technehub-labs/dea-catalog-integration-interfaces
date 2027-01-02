# CR-024 T9 register batch 63 findings: records 37-42 in register order

Review date: 2027-01-02. Scope: T9 register batch 63.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 2 capability_only / 0 contradictory / 10 unsupported / 6 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Admission Control

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-admission-control`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Validate admission via webhooks.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common admission control resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 capability_only, 1 unavailable; 2 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-011**: `capability_only`. The saved first-party Kubernetes project / CNCF source states: "Before reading this page, ensure that you're familiar with the following concepts: * Admission controllers * Admission webhooks ## Importance of good webhook design Admission control occurs when any create, update, or delete request is sent to the Kubernetes API." This substantiates only the named product capability adjacent to Admission Control, not the generic declared system boundary.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Admission Control. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Admission Webhook Good Practices: https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/

  - **Red Hat / RHT-CCP-011**: `capability_only`. The saved first-party Red Hat source states: "Important In OpenShift Container Platform 4.10, objects created by users or control loops through a mutating admission plugin might return unexpected results, especially if values set in an initial request are overwritten, which is not recommended." This substantiates only the named product capability adjacent to Admission Control, not the generic declared system boundary.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Admission Control. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-011**: `unavailable`. No complete readable correctly scoped first-party source was saved for Admission Control; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Admission Control. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Cluster Autoscaling

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-cluster-autoscaling`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Execute horizontal pod autoscaling; Provision nodes via cluster autoscaler.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common cluster autoscaling resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-003**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Cluster Autoscaling and does not substantiate that scoped capability. Source-scope sentence: "For RBAC, ensure that the following access is only available to trusted entities: * Verbs: **create**, **update**, **patch**, **delete**, **deletecollection** * API group: `admissionregistration.k8s.io/v1` * API kind: MutatingWebhookConfigurations If your mutating webhook server runs in the cluster, limit access to create or modify any resources in that namespace." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Cluster Autoscaling. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Admission Webhook Good Practices: https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/

  - **Red Hat / RHT-CCP-003**: `unsupported`. The complete first-party Red Hat read was reviewed for Cluster Autoscaling and does not substantiate that scoped capability. Source-scope sentence: "Define a custom resource definition for the webhook server, in a file called `webhook-crd.yaml`: ```yaml apiVersion: apiextensions.k8s.io/v1beta1 kind: CustomResourceDefinition metadata: name: namespacereservations.online.openshift.io ``` 1 ```yaml spec: group: online.openshift.io ``` 2 ```yaml version: v1alpha1 ``` 3 ```yaml scope: Cluster ``` 4 ```yaml names: plural: namespacereservations ``` 5 ```yaml singular: namespacereservation ``` 6 ```yaml kind: NamespaceReservation ``` 7 ```yaml ``` 1 Reflects `CustomResourceDefinition` `spec` values and is in the format `<plural>.<group>`." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Cluster Autoscaling. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-003**: `unavailable`. No complete readable correctly scoped first-party source was saved for Cluster Autoscaling; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Cluster Autoscaling. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Cluster State Persistence

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-cluster-state-persistence`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Persist cluster state in a distributed key-value store.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common cluster state persistence resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-013**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Cluster State Persistence and does not substantiate that scoped capability. Source-scope sentence: "These restrictions exist because the configurations need to work without any cluster state, including at startup before etcd is available." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Cluster State Persistence. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Kubernetes v1.36: Admission Policies That Can't Be Deleted: https://kubernetes.io/blog/2026/05/04/kubernetes-v1-36-manifest-based-admission-control/

  - **Red Hat / RHT-CCP-013**: `unsupported`. The complete first-party Red Hat read was reviewed for Cluster State Persistence and does not substantiate that scoped capability. Source-scope sentence: "Define a custom resource definition for the webhook server, in a file called `webhook-crd.yaml`: ```yaml apiVersion: apiextensions.k8s.io/v1beta1 kind: CustomResourceDefinition metadata: name: namespacereservations.online.openshift.io ``` 1 ```yaml spec: group: online.openshift.io ``` 2 ```yaml version: v1alpha1 ``` 3 ```yaml scope: Cluster ``` 4 ```yaml names: plural: namespacereservations ``` 5 ```yaml singular: namespacereservation ``` 6 ```yaml kind: NamespaceReservation ``` 7 ```yaml ``` 1 Reflects `CustomResourceDefinition` `spec` values and is in the format `<plural>.<group>`." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Cluster State Persistence. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-013**: `unavailable`. No complete readable correctly scoped first-party source was saved for Cluster State Persistence; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Cluster State Persistence. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Configuration & Secret Injection

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-configuration-secret-injection`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Inject configuration and secret data into workloads.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common configuration and secret injection resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-006**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Configuration & Secret Injection and does not substantiate that scoped capability. Source-scope sentence: "```yaml apiVersion: apiserver.config.k8s.io/v1 kind: AdmissionConfiguration plugins: - name: ValidatingAdmissionPolicy configuration: apiVersion: apiserver.config.k8s.io/v1 kind: ValidatingAdmissionPolicyConfiguration staticManifestsDir: "/etc/kubernetes/admission/validating-policies/" ``` The manifest files are standard Kubernetes resource definitions." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Configuration & Secret Injection. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Kubernetes v1.36: Admission Policies That Can't Be Deleted: https://kubernetes.io/blog/2026/05/04/kubernetes-v1-36-manifest-based-admission-control/

  - **Red Hat / RHT-CCP-006**: `unsupported`. The complete first-party Red Hat read was reviewed for Configuration & Secret Injection and does not substantiate that scoped capability. Source-scope sentence: "Define a service account and service, within a YAML file called `webhook-service.yaml`: ```yaml apiVersion: v1 kind: List items: - apiVersion: v1 kind: ServiceAccount metadata: namespace: my-webhook-namespace name: server - apiVersion: v1 kind: Service metadata: namespace: my-webhook-namespace name: server annotations: service.beta.openshift.io/serving-cert-secret-name: server-serving-cert spec: selector: server: "true" ports: - port: 443 ``` 1 ```yaml targetPort: 8443 ``` 2 ```yaml ``` 1 Defines the port that the service listens on." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Configuration & Secret Injection. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-006**: `unavailable`. No complete readable correctly scoped first-party source was saved for Configuration & Secret Injection; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Configuration & Secret Injection. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Container Image Registry

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-container-image-registry`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Stores and serves container images to the cluster.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common container image registry resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. K8-CCP-005 retains 2 global memberships across pinned interfaces; RHT-CCP-005 retains 2 global memberships across pinned interfaces; VMW-CCP-005 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-005**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Container Image Registry and does not substantiate that scoped capability. Source-scope sentence: "Further use cases that can be realized by custom, webhook-based admission controllers include: * Allow pulling images only from specific registries known to the enterprise, while denying unknown image registries." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Container Image Registry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: A Guide to Kubernetes Admission Controllers: https://kubernetes.io/blog/2019/03/21/a-guide-to-kubernetes-admission-controllers/

  - **Red Hat / RHT-CCP-005**: `unsupported`. The complete first-party Red Hat read was reviewed for Container Image Registry and does not substantiate that scoped capability. Source-scope sentence: "Build a webhook server container image and make it available to the cluster using an image registry." Semantic review: The quote describes building a webhook image for use with a registry, not the declared container image registry capability. This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Container Image Registry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-005**: `unavailable`. No complete readable correctly scoped first-party source was saved for Container Image Registry; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Container Image Registry. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Controller High Availability

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-controller-high-availability`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Elect leader for controller HA; Garbage-collect finished pods and images; Report node heartbeats via node agents.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common controller high availability resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-012**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Controller High Availability and does not substantiate that scoped capability. Source-scope sentence: "### Use a load balancer to ensure webhook availability Admission webhooks should leverage some form of load-balancing to provide high availability and performance benefits." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Controller High Availability. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Admission Webhook Good Practices: https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/

  - **Red Hat / RHT-CCP-012**: `unsupported`. The complete first-party Red Hat read was reviewed for Controller High Availability and does not substantiate that scoped capability. Source-scope sentence: "This procedure outlines high-level steps to configure dynamic admission." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Controller High Availability. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-012**: `unavailable`. No complete readable correctly scoped first-party source was saved for Controller High Availability; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Controller High Availability. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

## Excluded, unavailable or unusable reads

The following reads do not support any vendor-row claim. Exclusion does not imply that a capability or operation is absent.

| URL | Category | Reason |
|---|---|---|
| https://techdocs.broadcom.com/content/dam/broadcom/techdocs/us/en/pdf/vmware-tanzu/standalone-components/tanzu-mission-control/1-4/tanzu-mission-control-documentation/tanzu-mission-control-documentation.pdf | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://techdocs.broadcom.com/content/dam/broadcom/techdocs/us/en/pdf/vmware-tanzu/standalone-components/tanzu-mission-control/saas/tanzu-mission-control-documentation/tanzu-mission-control-documentation.pdf | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.18/tkgi/GUID-admission-plugins.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.20/tkgi/GUID-admission-plugins.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://techdocs.broadcom.com/content/dam/broadcom/techdocs/us/en/pdf/vmware-tanzu/standalone-components/tanzu-mission-control-self-managed/tanzu-mission-control-self-managed-1-4.pdf | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://techdocs.broadcom.com/us/en/vmware-tanzu/standalone-components/tanzu-kubernetes-grid-integrated-edition/1-19/tkgi/nsxt-ingress-srvc-lb.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere-supervisor/8-0/using-tkg-service-with-vsphere-supervisor/autoscaling-tkg-service-clusters/install-cluster-autoscaler-using-tanzu-cli.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid/2.4/using-tkg/workload-clusters-scale.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid/2.3/tkg-deploy-mc/workload-security-psa.html | unavailable_or_unusable | The saved first-party candidate is unavailable or unusable and supports no claim or absence inference. |
| https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html | duplicate | Duplicate capture supplemental-004 supports no separate claim; kept capture target-021 is also not complete claim evidence. No absence is inferred. |

## Source appendix

- https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/
- https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins
- https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html
- https://kubernetes.io/blog/2026/05/04/kubernetes-v1-36-manifest-based-admission-control/
- https://kubernetes.io/blog/2019/03/21/a-guide-to-kubernetes-admission-controllers/

## Coverage and handoff

Coverage becomes 390 reviewed / 237 unreviewed / 1170 vendor-source rows. Tranche status: T7 in progress 8/93; T8 in progress 9/48; T9 in progress 28/71; T10 in progress 3/73. Batch 64 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
