# CR-024 T9 register batch 64 findings: records 43-48 in register order

Review date: 2027-01-02. Scope: T9 register batch 64.

## Scope and method

This batch reviews 6 pinned interface records and 18 declared vendor/project references. Assessments use the immutable interface, ISS and ISC pins in every row. Owner decisions remain `not_decided`; recommendations do not admit or approve any catalogue entity. No catalogue record, relationship, `lifecycle_status` or `governance.approval_status` is changed.

The independent population preflight covers 279 pinned remaining T7-T10 interfaces, 837 external-reference rows and 666 unique identifiers; exact memberships are also checked globally across all 475 pinned interface records. The batch contains 18 vendor rows but 18 unique declared identifiers. Ratings are 0 partial / 0 capability_only / 0 contradictory / 12 unsupported / 6 unavailable / 0 exact_boundary. Every positive vendor quote comes from a saved full, correctly scoped first-party read and passed exact normalized phrase validation. Unsupported and unavailable rows make no positive capability claim. Search results were used only for discovery. Product, release and customer-case evidence is qualified against the generic declared system; suite-wide, current-release and cross-vendor proof is not inferred.

## Cross-cutting findings

- Product identity uses URL and title. Wrong-product and user-generated candidates are excluded. Only individually approved adjacent-capability quotes receive capability_only; other complete reads are unsupported, and unavailable rows cite excluded candidates. No rating infers capability absence.
- 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required.

## Record assessments

### Ingress Gateway

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-ingress-gateway`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Route north-south traffic via an ingress gateway.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common ingress gateway resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-015**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Ingress Gateway and does not substantiate that scoped capability. Source-scope sentence: "Here's a complete example that denies privileged containers outside kube-system: ```yaml apiVersion: admissionregistration.k8s.io/v1 kind: ValidatingAdmissionPolicy metadata: name: "deny-privileged.static.k8s.io" annotations: kubernetes.io/description: "Deny launching privileged pods, anywhere this policy is applied" spec: failurePolicy: Fail matchConstraints: resourceRules: - apiGroups: [""] apiVersions: ["v1"] operations: ["CREATE", "UPDATE"] resources: ["pods"] variables: - name: allContainers expression: >- object.spec.containers + (has(object.spec.initContainers) ?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Ingress Gateway. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Kubernetes v1.36: Admission Policies That Can't Be Deleted: https://kubernetes.io/blog/2026/05/04/kubernetes-v1-36-manifest-based-admission-control/

  - **Red Hat / RHT-CCP-015**: `unsupported`. The complete first-party Red Hat read was reviewed for Ingress Gateway and does not substantiate that scoped capability. Source-scope sentence: "These default plugins contribute to fundamental control plane functionality, such as ingress policy, cluster resource limit override and quota policy." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Ingress Gateway. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-015**: `unavailable`. No complete readable correctly scoped first-party source was saved for Ingress Gateway; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Ingress Gateway. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Network Policy Enforcement

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-network-policy-enforcement`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Enforce network policies between pods.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common network policy enforcement resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-010**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Network Policy Enforcement and does not substantiate that scoped capability. Source-scope sentence: "## Choose an admission control mechanism Kubernetes includes multiple admission control and policy enforcement options." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Network Policy Enforcement. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Admission Webhook Good Practices: https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/

  - **Red Hat / RHT-CCP-010**: `unsupported`. The complete first-party Red Hat read was reviewed for Network Policy Enforcement and does not substantiate that scoped capability. Source-scope sentence: "Legal Notice ### Theme * About Red Hat * Jobs * Events * Locations * Contact Red Hat * Red Hat Blog * Inclusion at Red Hat * Cool Stuff Store * Red Hat Summit © 2026 Red Hat * Privacy statement * Terms of use * All policies and guidelines * Digital accessibility * Cookie preferences Back to top" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Network Policy Enforcement. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-010**: `unavailable`. No complete readable correctly scoped first-party source was saved for Network Policy Enforcement; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Network Policy Enforcement. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Persistent Volume Binding

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-persistent-volume-binding`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Bind persistent volume claims to volumes.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common persistent volume binding resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. K8-CCP-005 retains 2 global memberships across pinned interfaces; RHT-CCP-005 retains 2 global memberships across pinned interfaces; VMW-CCP-005 retains 2 global memberships across pinned interfaces; no identifier was rewritten and maintainer/owner review remains required.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-005**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Persistent Volume Binding and does not substantiate that scoped capability. Source-scope sentence: "They can't reference API resources, which means no `paramKind` for policies, no Service references for admission webhooks (instead they are URL-only), and bindings may only reference policies in the same manifest set." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Persistent Volume Binding. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Kubernetes v1.36: Admission Policies That Can't Be Deleted: https://kubernetes.io/blog/2026/05/04/kubernetes-v1-36-manifest-based-admission-control/

  - **Red Hat / RHT-CCP-005**: `unsupported`. The complete first-party Red Hat read was reviewed for Persistent Volume Binding and does not substantiate that scoped capability. Source-scope sentence: "8 Default cluster role and cluster role bindings for an aggregated API server." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Persistent Volume Binding. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-005**: `unavailable`. No complete readable correctly scoped first-party source was saved for Persistent Volume Binding; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Persistent Volume Binding. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Rolling Deployment

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-rolling-deployment`.
- Declared boundary: `rest-api` / `internal-application` / `request-response`; Declared consumer class internal-application; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Execute liveness and readiness probe checks; Perform rolling update deployment.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common rolling deployment resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-application rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-007**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Rolling Deployment and does not substantiate that scoped capability. Source-scope sentence: "However, since a service object is required anyway, we can easily map port 443 of the service to port 8443 on the container: ``` apiVersion: v1 kind: Service metadata: name: webhook-server namespace: webhook-demo spec: selector: app: webhook-server # specified by the deployment/pod ports: - port: 443 targetPort: webhook-api # name of port 8443 of the container ``` ## Object Modification Logic In a mutating admission controller webhook, mutations are performed via JSON patches." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Rolling Deployment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: A Guide to Kubernetes Admission Controllers: https://kubernetes.io/blog/2019/03/21/a-guide-to-kubernetes-admission-controllers/

  - **Red Hat / RHT-CCP-007**: `unsupported`. The complete first-party Red Hat read was reviewed for Rolling Deployment and does not substantiate that scoped capability. Source-scope sentence: "Define a custom resource definition for the webhook server, in a file called `webhook-crd.yaml`: ```yaml apiVersion: apiextensions.k8s.io/v1beta1 kind: CustomResourceDefinition metadata: name: namespacereservations.online.openshift.io ``` 1 ```yaml spec: group: online.openshift.io ``` 2 ```yaml version: v1alpha1 ``` 3 ```yaml scope: Cluster ``` 4 ```yaml names: plural: namespacereservations ``` 5 ```yaml singular: namespacereservation ``` 6 ```yaml kind: NamespaceReservation ``` 7 ```yaml ``` 1 Reflects `CustomResourceDefinition` `spec` values and is in the format `<plural>.<group>`." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Rolling Deployment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-007**: `unavailable`. No complete readable correctly scoped first-party source was saved for Rolling Deployment; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Rolling Deployment. It does not establish the declared rest-api internal-application request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Service Discovery & Routing

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-service-discovery-routing`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Resolve service discovery and ClusterIP routing.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common service discovery and routing resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-004**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Service Discovery & Routing and does not substantiate that scoped capability. Source-scope sentence: "Here's a complete example that denies privileged containers outside kube-system: ```yaml apiVersion: admissionregistration.k8s.io/v1 kind: ValidatingAdmissionPolicy metadata: name: "deny-privileged.static.k8s.io" annotations: kubernetes.io/description: "Deny launching privileged pods, anywhere this policy is applied" spec: failurePolicy: Fail matchConstraints: resourceRules: - apiGroups: [""] apiVersions: ["v1"] operations: ["CREATE", "UPDATE"] resources: ["pods"] variables: - name: allContainers expression: >- object.spec.containers + (has(object.spec.initContainers) ?" This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Service Discovery & Routing. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Kubernetes v1.36: Admission Policies That Can't Be Deleted: https://kubernetes.io/blog/2026/05/04/kubernetes-v1-36-manifest-based-admission-control/

  - **Red Hat / RHT-CCP-004**: `unsupported`. The complete first-party Red Hat read was reviewed for Service Discovery & Routing and does not substantiate that scoped capability. Source-scope sentence: "Define a custom resource definition for the webhook server, in a file called `webhook-crd.yaml`: ```yaml apiVersion: apiextensions.k8s.io/v1beta1 kind: CustomResourceDefinition metadata: name: namespacereservations.online.openshift.io ``` 1 ```yaml spec: group: online.openshift.io ``` 2 ```yaml version: v1alpha1 ``` 3 ```yaml scope: Cluster ``` 4 ```yaml names: plural: namespacereservations ``` 5 ```yaml singular: namespacereservation ``` 6 ```yaml kind: NamespaceReservation ``` 7 ```yaml ``` 1 Reflects `CustomResourceDefinition` `spec` values and is in the format `<plural>.<group>`." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Service Discovery & Routing. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-004**: `unavailable`. No complete readable correctly scoped first-party source was saved for Service Discovery & Routing; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Service Discovery & Routing. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Unavailable first-party candidate: https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html

### Workload Scheduling

- Interface: `dea:integration-interface-container-orchestration-platform-cluster-control-plane-workloads-workload-scheduling`.
- Declared boundary: `rest-api` / `internal-machine` / `request-response`; Declared consumer class internal-machine; located evidence does not verify one declared rest-api request-response provider-consumer direction..
- Pinned offering: Aggregated service contract of the Cluster Control Plane & Workloads sub-system of a Container Orchestration Platform: Schedule pods to nodes by resource fit.
- Protocol and contract: Scoped vendor evidence and explicit limitations are recorded below. No common rest-api request-response contract is established. Common workload scheduling resources, payloads, delivery semantics, idempotency and errors remain unverified.
- Boundary identity: The rows do not verify one generic declared internal-machine rest-api request-response boundary identity; unavailable rows contribute no independent capability corroboration.
- Corroboration: The 3 rows comprise 2 unsupported, 1 unavailable; 0 independent publisher contributions remain after evidence limitations.
- Material gaps: Common boundary resources, schemas, delivery responses, idempotency and errors remain unverified. All target identifiers are unique across the pinned interface population; no identifier was rewritten.
- Reviewer recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; owner decision: `not_decided`.
- Vendor evidence:

  - **Kubernetes project / CNCF / K8-CCP-001**: `unsupported`. The complete first-party Kubernetes project / CNCF read was reviewed for Workload Scheduling and does not substantiate that scoped capability. Source-scope sentence: "### Test minor version upgrades to ensure consistent behavior Before upgrading your production clusters to a new minor version, test your webhooks and workloads in a staging environment." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Kubernetes project / CNCF evidence is qualified against the generic declared system reference for Workload Scheduling. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Admission Webhook Good Practices: https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/

  - **Red Hat / RHT-CCP-001**: `unsupported`. The complete first-party Red Hat read was reviewed for Workload Scheduling and does not substantiate that scoped capability. Source-scope sentence: "Define a custom resource definition for the webhook server, in a file called `webhook-crd.yaml`: ```yaml apiVersion: apiextensions.k8s.io/v1beta1 kind: CustomResourceDefinition metadata: name: namespacereservations.online.openshift.io ``` 1 ```yaml spec: group: online.openshift.io ``` 2 ```yaml version: v1alpha1 ``` 3 ```yaml scope: Cluster ``` 4 ```yaml names: plural: namespacereservations ``` 5 ```yaml singular: namespacereservation ``` 6 ```yaml kind: NamespaceReservation ``` 7 ```yaml ``` 1 Reflects `CustomResourceDefinition` `spec` values and is in the format `<plural>.<group>`." This is an evidence limitation, not a finding that the capability is absent.
    - Limit: The named Red Hat evidence is qualified against the generic declared system reference for Workload Scheduling. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
    - Source: Chapter 8. Admission plugins | Architecture | Red Hat OpenShift Container Platform | 4.10 | Red Hat Documentation: https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins

  - **Broadcom / VMware Tanzu / VMW-CCP-001**: `unavailable`. No complete readable correctly scoped first-party source was saved for Workload Scheduling; the selected candidate is unavailable or unusable. No capability claim or absence inference is made.
    - Limit: The named Broadcom / VMware Tanzu evidence is qualified against the generic declared system reference for Workload Scheduling. It does not establish the declared rest-api internal-machine request-response provider-consumer direction, resources, payloads, delivery semantics, idempotency, errors, current-release behavior, or cross-vendor substitutability. No capability absence is inferred.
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

- https://kubernetes.io/blog/2026/05/04/kubernetes-v1-36-manifest-based-admission-control/
- https://docs.redhat.com/en/documentation/openshift_container_platform/4.10/html/architecture/admission-plug-ins
- https://docs.vmware.com/en/VMware-Tanzu-Kubernetes-Grid-Integrated-Edition/1.13/tkgi/GUID-admission-plugins.html
- https://kubernetes.io/docs/concepts/cluster-administration/admission-webhooks-good-practices/
- https://kubernetes.io/blog/2019/03/21/a-guide-to-kubernetes-admission-controllers/

## Coverage and handoff

Coverage becomes 396 reviewed / 231 unreviewed / 1188 vendor-source rows. Tranche status: T7 in progress 8/93; T8 in progress 9/48; T9 in progress 34/71; T10 in progress 3/73. Batch 65 should review those next 6 records after updated main and green CI are confirmed. 3 shared identifiers retain exact global memberships; no identifier was rewritten and maintainer/owner review remains required. This batch remains subject to maintainer review and does not change any owner decision.

No missing operation, schema or capability is inferred from an unavailable, truncated, secondary or unusable read. Issue #12 remains the controlling owner-governed admission decision and issue #16 the review workstream.
