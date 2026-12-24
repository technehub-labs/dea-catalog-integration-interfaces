# CR-024 independent evidence review method

## Status and authority

This method governs the assessment work product only. It does not amend an Integration Interface record, grant admission, or substitute reviewer recommendations for the accountable owner's decision.

## Immutable baseline

- Integration Interface population: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Application Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

Every evidence row must retain these pins or explicitly identify a later, separately qualified baseline. Evidence is assessed against the exact declared vendor/product identifier; it must not be silently substituted with a similarly named product.

## Evidence dimensions

### Publisher authority
- `first_party_vendor`: publisher is the vendor responsible for the referenced product/service.
- `project_maintainer`: publisher is the authoritative maintainer or governing foundation for an open-source project, rather than a commercial vendor.
- `standards_body`: normative or technical material from the standards owner.
- `secondary`: third-party commentary, marketplace, integration vendor or reseller.
- `unknown`: publisher identity or authority cannot be established.

Authority is about the source publisher, not whether the content proves the catalogue claim.

### Currency
Record the page's explicit publication/update date where available. If none is disclosed, use `date_not_disclosed`; a recent crawl or retrieval date is not a publication date. Where the source describes frequently changing data or APIs, record the vendor's refresh/version guidance. A dated static document must not be represented as current merely because it remains online.

### Claim coverage
- `exact_boundary`: source substantiates the declared interaction boundary and relevant contract semantics.
- `capability_only`: source substantiates a product capability in the same problem domain, but not the exact boundary/contract.
- `partial`: some declared aspects are substantiated; material aspects remain unsupported.
- `contradictory`: source conflicts with the declared boundary or its claims.
- `unsupported`: source does not substantiate the claim.
- `unavailable`: source cannot be retrieved or reliably attributed.

### Vendor independence
Count distinct legal/vendor publishers, not reference rows, product identifiers, network brands, or duplicate references. A composite reference naming multiple vendors is one ambiguous reference and must not be counted as a third independent vendor. Multiple products from one vendor remain one vendor.

## Interface-boundary review

Assess the interface as an interaction boundary, not as a product name or generic capability. Record whether the evidence establishes:
- provider/producer and consumer/recipient roles and direction;
- interaction style and protocol;
- operations, messages, data semantics or contract surface;
- whether the declared boundary is distinct and substitutable across materially different implementations;
- the binding to the pinned ISS service or ISC component;
- whether vendor sources corroborate the same boundary or merely adjacent capabilities.

A generic service offering, product page, API family or marketing statement is not a substitute for an API specification or service contract. Missing contract detail is recorded as a gap, not inferred.

## Reviewer recommendation vocabulary

- `retain_proposed_evidence_incomplete`
- `remediate_vendor_evidence`
- `remediate_boundary_definition`
- `review_lifecycle_with_owner`
- `recommend_approval_owner_decision`
- `recommend_exclusion_owner_decision`
- `not_reviewed`

These are recommendations only. The owner decision register is separate. No recommendation changes `lifecycle_status` or `governance.approval_status`.

## Pilot finding: BIN & Account Range Resolution

Interface: `dea:integration-interface-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution`

The record declares three external-reference rows:
1. `Card Networks (VisaNet / Mastercard)` / `CN-ACS-006`
2. `Visa` / `VSA-ACS-006`
3. `Mastercard` / `MCD-ACS-006`

The composite first reference names the same two network vendors as the other two references. It is not a third independent vendor. The three rows therefore establish only two distinct vendor publishers, not three. This is a material defect in the asserted three-distinct-vendor corroboration rule for this record; it must not be silently counted as three.

First-party Visa documentation describes BIN attribute sharing APIs, including full BIN list and single BIN lookup, and describes account-range-level data. First-party Mastercard material describes its BIN Lookup API for active issuing account ranges and authorization routing. These sources support the general BIN/account-range data capability. They do not, on the evidence reviewed in this pilot, establish a common vendor-neutral REST contract, exact request/response semantics, or the claimed substitutability of one identical interface boundary across the two vendors. The interface record delegates its contract to the ISS service and states that any API contract is a separate entity; the pinned ISS service contract is a short offering statement, not an API specification.

Pilot recommendation: `remediate_vendor_evidence` and `remediate_boundary_definition`; retain the interface as non-admitted/proposed pending owner decision and further contract-level evidence. This is not an approval or lifecycle decision.

## Pilot source register

See `vendor-source-evidence-pilot.csv` and `interface-boundary-assessment-pilot.csv`. Source URLs are first-party public documentation pages. Their publication dates are marked not disclosed where the pages do not state one; retrieval date is 2026-12-23.
