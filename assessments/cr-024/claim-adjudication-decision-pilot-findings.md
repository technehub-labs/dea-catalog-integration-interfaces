# CR-024 Claim Adjudication Decision Interface evidence review

## Scope and pinned binding

This tranche reviews the service-bound interface:

- Interface: `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-adjudication-decision`
- Bound service: `dea:information-system-service-claims-management-system-claims-intake-adjudication-claim-adjudication-decision`
- Exposure relationship: `rel:if-0011-exposes`
- Declared systems: Guidewire PolicyCenter/ClaimCenter, Duck Creek Technologies and Sapiens International.

Immutable baseline:

- Integration Interface: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Information System Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The interface is classified `rest-api`, `internal-application` and `request-response`; it is `active/proposed`. The bound ISS record has a published service contract described as: “Applies adjudication rules to reach claim decisions.” The service is also `active/proposed`.

The pinned relationship registry contains active `rel:if-0011-exposes` from the Claim Adjudication Decision Service to this interface. This verifies the declared service-to-interface exposure. It does not define the REST contract or grant production admission.

## Vendor evidence findings

### Guidewire — PolicyCenter and ClaimCenter

Guidewire's ClaimCenter Cloud API documentation describes RESTful system APIs for caller applications to retrieve claim information and initiate actions within ClaimCenter. The FNOL and adjudication documentation covers claim records, loss details, exposures, service requests and related business flows.

This is the strongest public operation-level evidence in this pilot. It demonstrates a Guidewire-specific API surface for adjudication-related workflows. It does not establish a vendor-neutral decision resource or common schema with Duck Creek and Sapiens. Guidewire also notes that line-of-business-specific API endpoints may be generated for customer-specific product configurations.

### Duck Creek Technologies

Duck Creek's Claims Management product documentation describes rules-based claim assignment and routing, coverage verification, investigation management and adjuster workflows. Its Anywhere Integration material describes an integration hub and standardized API-first connectivity for claims and partner services.

The public material supports claims management and integration capability. It does not expose the precise Claim Adjudication Decision REST operations, payload schema, decision outcome model or versioned API contract. The public product pages are not evidence of equivalence with Guidewire's ClaimCenter API.

### Sapiens International — ClaimsPro

Sapiens describes ClaimsPro as an end-to-end claims management solution with rules-driven workflow, automated assignment, configurable claims rules, initial severity assessment, fraud detection and case management.

The public product overview supports claims adjudication and workflow capability. It does not publish the Claim Adjudication Decision REST endpoint, operation inventory, request/response schema or decision lifecycle contract. Detailed integration documentation is not available from the public product page reviewed.

## Cross-vendor and boundary assessment

The three vendors substantiate a broad capability: claims intake and management, rule-driven processing and adjudication-related workflows. The public evidence is not equivalent in depth:

- Guidewire provides current, public, product-specific REST API documentation for adjudication-related business flows.
- Duck Creek provides product and integration evidence for claims workflow and API-first connectivity, but not the precise decision contract.
- Sapiens provides product-level evidence for claims automation and rule-driven workflow, but not a public decision API contract.

The service record's claim that the substitutability test passes may be credible at the broad service-capability level. It is not independently established at the exact interface-contract level by the cited public evidence. No common REST resource, operation set, request/response schema, decision outcome vocabulary or state-transition model is demonstrated.

The term “claim adjudication decision” also needs a sharper boundary. The records do not specify whether the interface returns a recommendation, an automated decision, an adjuster-authorized decision, or a decision produced through a human-plus-rules workflow. Nor do they distinguish the decision from adjacent operations such as assignment, coverage verification, reserve setting, payment authorization and settlement.

## Recommendation

Reviewer recommendation: `remediate_boundary_definition`.

Before an owner admission decision:

1. Define the business meaning and authority of the adjudication decision. Distinguish a system recommendation from a binding decision and identify human review/override.
2. Define the required input context, including claim, policy, coverage, exposure, loss details and jurisdiction.
3. Define outcome states, rationale, rule-set/version provenance, decision timestamp, effective time and audit evidence.
4. Separate adjudication from claim assignment/routing, coverage verification, reserve setting, payment authorization and settlement.
5. Specify REST resources and operations, request/response schemas, validation, errors, idempotency, concurrency, authentication/authorization, versioning and asynchronous/event behavior.
6. Map each vendor reference to the exact product and operation that implements the declared contract. Obtain current operation-level evidence for Duck Creek and Sapiens; validate Guidewire's product and line-of-business configuration dependencies.
7. If the products do not implement one common contract, narrow the vendor-neutral interface identity or split provider-specific adapters from the service contract.

The evidence does not prove the interface invalid. It shows that broad claims capability is better substantiated than the exact substitutable REST decision contract.

## Governance outcome

- Interface and bound ISS remain `active/proposed`.
- `rel:if-0011-exposes` remains an active exposure assertion at the pinned baseline.
- Reviewer recommendation is `remediate_boundary_definition`.
- Three distinct vendors are represented, but the exact common decision API contract is not established.
- No catalogue record, lifecycle value, approval value or relationship was changed.
- Owner decision remains outstanding under issue #12.
- This is a one-record service-bound pilot, not a population-wide assessment.

## Source register

- Guidewire, *ClaimCenter FNOL and adjudication*: https://docs.guidewire.com/cloud/is/202611/cloudapibf/cloudAPI/ClaimCenter/fnol.html (2026-11 documentation version, retrieved 2026-12-24).
- Guidewire, *Cloud APIs*: https://www.guidewire.com/Developers/APIs/Cloud-APIs (retrieved 2026-12-24).
- Duck Creek, *Claims Management Software*: https://www.duckcreek.com/product/claims-management-software/ (retrieved 2026-12-24).
- Duck Creek, *Anywhere Integration*: https://www.duckcreek.com/product/anywhere-integration/ (retrieved 2026-12-24).
- Sapiens, *ClaimsPro*: https://sapiens.com/us/property-and-casualty/claimspro/ (retrieved 2026-12-24).

Where publishers do not disclose publication/update dates, retrieval date is not represented as publication date.
