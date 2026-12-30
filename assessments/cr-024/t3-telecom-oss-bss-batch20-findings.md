# CR-024 Tranche 3 batch 20 findings: product lifecycle and rating/billing

## Scope and decision posture

- Review date: 2026-12-30.
- Immutable pins: interfaces `814d17c1825abc6c7adbc7f729aef85db91013a3`; ISS `99ee85017e3b1ae9e77d2f471781791ff942b8c2`; ISC `1530a667a9eace490fa3344d9afa32fabfb93e64`.
- Six service-bound telecom BSS records; 18 declared vendor/project references; six boundary assessments.
- Ratings: **17 partial / 1 capability_only / 0 unsupported / 0 exact_boundary**.
- All six boundary rows recommend `remediate_vendor_evidence;remediate_boundary_definition`. Every owner decision remains `not_decided`.
- Reviewer recommendations only. No catalogue entity, relationship, `lifecycle_status` or `governance.approval_status` was changed.

## Material cross-cutting findings

### 1. RB-002 identifiers do not distinguish five declared boundaries

The independent preflight read all **51 pinned T3 interfaces**, comprising **153 external-reference rows and 96 unique identifiers**. `AMB-RB-002`, `ERI-RB-002` and `OCO-RB-002` are each shared by Billing Adjustment, Billing Inquiry, Collection & Dunning, Discount & Promotion and Revenue Assurance. The first four are reviewed here; Revenue Assurance remains for batch 21. `AMB/NCK/OCO-PC-003` are unique to Product Lifecycle and `AMB/ERI/OCO-RB-004` are unique to Balance & Payment Processing. Batch 20 therefore has 18 vendor rows but only 9 unique identifiers.

### 2. Product-specific REST evidence does not prove the declared common boundaries

Oracle Billing Care supplies explicit versioned REST evidence for payments, payment allocation, adjustments, invoice PDF retrieval, bill items and collections. Oracle Launch supplies explicit lifecycle states, approvals and configuration versions through UI/admin guidance. These are stronger than generic marketing statements but remain product/release-specific. They do not prove generic Oracle Communications suite behavior or a cross-vendor contract. For Collection & Dunning, the located Oracle mechanism is REST, not the declared external-customer file-transfer batch protocol.

### 3. Capability, customer cases and product mappings remain qualified

Amdocs CatalogONE, Kenan, Customer Engagement, Freestyle Billing, Real-Time Billing and Bill Experience are different named products and are not silently combined into one generic Amdocs BSS Suite contract. Ericsson StarHub and Digitel cases establish customer-specific dunning, collection, payment-channel and real-time invoice outcomes only. Netcracker Commerce Management, its catalog blog and the T-Mobile release support lifecycle capability but not explicit version/state REST semantics. Ericsson Billing Adjustment is capability-only because the saved full reads do not locate a specific adjustment operation; absence is not inferred.

### 4. Retrieval and source-authority limits are explicit

Every cited vendor claim comes from a saved full first-party read. Search excerpts were used only for discovery and product-fit checks. Three unavailable/unusable reads and five truncated or secondary reads are excluded below. No missing operation, schema or capability is inferred from them. Pages without an explicit publication/update date are marked `date_not_disclosed`; retrieval metadata is not treated as publication date. Prior batch caveats remain unchanged and no historical CSV is rewritten.

## Per-record conclusions

### Product Lifecycle

- Interface: `dea:integration-interface-telecom-business-support-system-bss-product-offer-catalog-management-product-lifecycle`
- Declared boundary: `rest-api` / `internal-application` / `request-response`; relationship `rel:if-0562-exposes`.
- Pinned offering: Aggregated service contract of the Product & Offer Catalog Management sub-system of a Telecom Business Support System (BSS): Manage product lifecycle states and versions.
- Direction and protocol: Catalog application provides lifecycle state and version transitions to an internal application. Amdocs describes standardized APIs; Netcracker describes standardized Open APIs; Oracle documents UI/admin lifecycle configuration. No common REST operation is verified.
- Contract and identity: Located evidence supports lifecycle states, approvals and versions, but not a shared internal-application REST schema, transition payload or concurrency contract. Product lifecycle capability is corroborated, but explicit version/state REST semantics are not consistent across the three publishers. AMB/NCK/OCO-PC-003 are unique to Product Lifecycle in the all-51 T3 preflight.
- Corroboration: Amdocs partial; Netcracker partial; Oracle partial with explicit product-specific lifecycle states and configuration versions.
- Independent publishers: 3 (Amdocs; Netcracker; Oracle).
- Material gaps: No common lifecycle-state model, REST transition operation, version payload, concurrency control or error contract.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Balance & Payment Processing

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-balance-payment-processing`
- Declared boundary: `rest-api` / `external-customer` / `request-response`; relationship `rel:if-0563-exposes`.
- Pinned offering: Aggregated service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Process payments and account balances.
- Direction and protocol: Billing application exposes payment and balance operations to an external-customer channel. Amdocs describes customer views and open APIs; Ericsson describes real-time account/balance information and Open APIs; Oracle documents product-specific REST payment and allocation operations.
- Contract and identity: Oracle provides explicit REST evidence, but the three publishers do not establish one external-customer payment/balance schema or common operation set. Payment and balance capability is corroborated, with Oracle operation-level evidence. Product and channel mappings remain qualified. AMB/ERI/OCO-RB-004 are unique to Balance & Payment Processing.
- Corroboration: All three publishers partial; Oracle includes explicit payment creation and allocation REST paths.
- Independent publishers: 3 (Amdocs; Ericsson; Oracle).
- Material gaps: No common external-customer REST resource, payment/balance payload, allocation semantics, idempotency or error contract.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Billing Adjustment

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-billing-adjustment`
- Declared boundary: `rest-api` / `internal-application` / `request-response`; relationship `rel:if-0564-exposes`.
- Pinned offering: Service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Adjusts invoices for disputes and credits.
- Direction and protocol: An internal application requests invoice adjustments for disputes and credits from the billing application. Amdocs describes dispute/credit/refund views and billing corrections; Ericsson located evidence is general billing/credit capability; Oracle documents adjustment REST APIs.
- Contract and identity: Oracle supplies operation-level adjustment evidence, but no common internal-application adjustment resource, reason-code model or dispute/credit workflow is established. Adjustment capability is only partly corroborated. Ericsson is capability-only because the saved full reads do not locate a specific adjustment operation. AMB/ERI/OCO-RB-002 are shared by five T3 records including Revenue Assurance.
- Corroboration: Amdocs partial; Ericsson capability_only; Oracle partial with explicit adjustment REST resources.
- Independent publishers: 3 (Amdocs; Ericsson; Oracle).
- Material gaps: No common adjustment REST operation, dispute/credit reason codes, approval workflow, tax treatment or error contract; Ericsson operation evidence is missing from located full reads.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Billing Inquiry

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-billing-inquiry`
- Declared boundary: `rest-api` / `external-customer` / `request-response`; relationship `rel:if-0565-exposes`.
- Pinned offering: Service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Serves billing inquiries to customer care.
- Direction and protocol: Billing application serves invoice, charge and payment inquiry data to an external-customer or customer-care channel. Amdocs and Ericsson describe customer bill views and Open APIs; Oracle documents invoice PDF and bill-item REST retrieval.
- Contract and identity: Product-specific bill presentation and retrieval evidence does not establish a common external-customer billing-inquiry REST schema or operation set. Billing inquiry is corroborated across all three publishers, with Oracle providing explicit retrieval evidence. The shared RB-002 identifiers do not distinguish this boundary from Adjustment, Collection & Dunning, Discount & Promotion or Revenue Assurance.
- Corroboration: All three publishers partial; Oracle includes invoice PDF and bill-item retrieval operations.
- Independent publishers: 3 (Amdocs; Ericsson; Oracle).
- Material gaps: No common inquiry resource, bill/charge/payment payload, filtering, pagination, presentation semantics or error contract.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Collection & Dunning

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-collection-dunning`
- Declared boundary: `file-transfer` / `external-customer` / `batch`; relationship `rel:if-0566-exposes`.
- Pinned offering: Service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Runs late-payment reminders and collections.
- Direction and protocol: Billing/collections application runs late-payment reminders and collections for an external-customer boundary. Amdocs describes receivables/collections; Ericsson cases describe customer-specific dunning/collections; Oracle documents collections REST operations. None verifies the declared file-transfer batch protocol.
- Contract and identity: Located collections evidence is product- or customer-specific and operation/UI oriented, not a common external-customer file-transfer batch contract for reminders and collections. Collections capability is corroborated but the declared file-transfer/external-customer/batch boundary is not. AMB/ERI/OCO-RB-002 are shared across five T3 records and cannot identify this boundary.
- Corroboration: All three publishers partial; Oracle has explicit collections REST operations, while Ericsson evidence is customer-specific.
- Independent publishers: 3 (Amdocs; Ericsson; Oracle).
- Material gaps: No verified file-transfer batch protocol, reminder file format, external-customer delivery contract, common collections scenario model or cross-vendor schema.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

### Discount & Promotion

- Interface: `dea:integration-interface-telecom-business-support-system-bss-rating-billing-discount-promotion`
- Declared boundary: `rest-api` / `external-customer` / `request-response`; relationship `rel:if-0567-exposes`.
- Pinned offering: Aggregated service contract of the Rating & Billing sub-system of a Telecom Business Support System (BSS): Apply discounts and promotions to charges.
- Direction and protocol: An external-customer channel requests discount and promotion application to charges from the billing/catalog application. Amdocs and Ericsson describe discount/promotion configuration and Open APIs; Oracle documents discount fields and purchased-discount operations. No common external-customer REST contract is verified.
- Contract and identity: Located evidence supports discount/promotion configuration and product-specific discount data, but not a shared external-customer charge-application operation or eligibility schema. Discount/promotion capability is corroborated, but application to charges through the declared external-customer REST boundary is not consistently evidenced. Shared RB-002 identifiers span five T3 records.
- Corroboration: All three publishers partial; evidence is strongest for configuration and product-specific bill/discount data rather than a common customer-facing operation.
- Independent publishers: 3 (Amdocs; Ericsson; Oracle).
- Material gaps: No common external-customer discount/promotion REST operation, eligibility/evaluation payload, charge-application semantics or error contract.
- Recommendation: `remediate_vendor_evidence;remediate_boundary_definition`; owner decision `not_decided`.

## Source appendix

### Product Lifecycle vendor evidence

- **Amdocs BSS Suite** (`AMB-PC-003`), `partial`, independent contribution 1. CatalogONE describes end-to-end product lifecycle management from ideation and design through launch, optimization and retirement, with governed workflows, approvals, validations and versioning. Its data sheet describes iterative lifecycle cycles, workflow and approval management, and API-first standard APIs based on the TMF data model.
  - Source: Amdocs CatalogONE; Amdocs CatalogONE data sheet. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.amdocs.com/products-services/bss-oss/catalog-one; https://www.amdocs.com/sites/default/files/2021-07/amdocs-catalogONE-datasheet.pdf
  - Limit: This does not establish an operation-level contract for the generic Amdocs BSS Suite. No explicit lifecycle-transition REST operation, state payload or version-concurrency semantics is located. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Netcracker** (`NCK-PC-003`), `partial`, independent contribution 1. Commerce Management describes product rollout and lifecycle management with reusable templates. The Digital Catalog blog describes unified lifecycle management and standardized Open APIs, and the T-Mobile release describes product management from development through production to retirement.
  - Source: Netcracker Commerce Management; Netcracker Digital Catalog blog; Netcracker T-Mobile Netherlands product-management release. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://www.netcracker.com/portfolio/products/digital-commerce-monetization/commerce-management; https://www.netcracker.com/blog/why-product-catalog-has-become-the-most-strategic-application-in-telecom; https://www.netcracker.com/news/press-releases/t-mobile-netherlands-optimizes-end-to-end-product-management-with-netcracker-bss/
  - Limit: This does not establish an operation-level contract for generic Netcracker. These sources do not provide explicit version/state REST operations, transition schemas or concurrency semantics. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Oracle Communications** (`OCO-PC-003`), `partial`, independent contribution 1. Oracle Launch 25D documents initiative-driven lifecycle statuses including In design, Ready to publish, In test, Active, Launched, Retired, Rejected and Obsolete. It documents approval controls, transition rules and Save as New Version for lifecycle-status configuration, with only one active configuration version.
  - Source: Oracle Launch Cloud Service 25D Entity Lifecycle Management. Publication/update: date_not_disclosed.
  - URLs: https://docs.oracle.com/en/industries/communications/launch-cloud-service/25d/user-guide/entity-lifecycle-management.html
  - Limit: This does not establish an operation-level contract for generic Oracle Communications. The located full read is UI/admin guidance, not a product-lifecycle REST contract or cross-vendor common state model. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.

### Balance & Payment Processing vendor evidence

- **Amdocs BSS Suite** (`AMB-RB-004`), `partial`, independent contribution 1. Customer Engagement describes views of billing, charges, payments, prepaid top-up and balance, credits, disputes and refunds, plus an API facade. Bill Experience describes charges, usage and payments with estimated-bill and real-time-spend views; Real-Time Billing describes real-time charge calculation and spend visibility.
  - Source: Amdocs Customer Engagement data sheet; Amdocs Bill Experience; Amdocs Real-Time Billing. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://www.amdocs.com/sites/default/files/2022-02/Amdocs-Customer-Engagement-data-sheet-long-7Feb22.pdf; https://amdocs.com/products-services/amdocs-bill-presentment; https://www.amdocs.com/products-services/bss-oss/monetization/real-time-billing
  - Limit: This does not establish an operation-level contract for the generic Amdocs BSS Suite. These are named customer/billing products and do not establish a generic external-customer payment-processing REST operation or common balance schema. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Ericsson** (`ERI-RB-004`), `partial`, independent contribution 1. Ericsson Charging lets subscribers request and update account information and stay informed about costs, balances and bonuses in real time, and supports multiple payment methods. Ericsson Monetization describes balance management, customer account management and industry-standard Open APIs.
  - Source: Ericsson Charging; Ericsson Monetization. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging; https://www.ericsson.com/en/oss-bss/monetization
  - Limit: This does not establish an operation-level contract for the generic declared Ericsson system. No explicit external-customer payment creation REST operation, common balance payload or allocation contract is located. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Oracle Communications** (`OCO-RB-004`), `partial`, independent contribution 1. Oracle Billing Care documents Create Payment, payment retrieval and reversal operations. The Allocations page gives POST paths for allocating a payment to bill items and bills, and the Create Payment operation provides product-specific REST request/response evidence.
  - Source: Oracle Billing Care 15.1 REST API Reference; Oracle Billing Care 15.1 Allocations REST API; Oracle Billing Care 12.0 Create Payment REST operation. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/index.html; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/api-allocations.html; https://docs.oracle.com/en/industries/communications/billing-revenue/12.0/billing-care-rest-api/op-payments-post.html
  - Limit: This does not establish an operation-level contract for generic Oracle Communications. These product-specific operations do not establish a generic Oracle Communications or cross-vendor external-customer payment/balance contract. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.

### Billing Adjustment vendor evidence

- **Amdocs BSS Suite** (`AMB-RB-002`), `partial`, independent contribution 1. Customer Engagement describes credits, disputes and refunds in billing views. Freestyle Billing describes transparent charges, billing-dispute reduction and fewer goodwill credits through fewer billing corrections and adjustments.
  - Source: Amdocs Customer Engagement data sheet; Amdocs Freestyle Billing. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.amdocs.com/sites/default/files/2022-02/Amdocs-Customer-Engagement-data-sheet-long-7Feb22.pdf; https://www.amdocs.com/products-services/bss-oss/monetization/freestyle-billing
  - Limit: This does not establish an operation-level contract for the generic Amdocs BSS Suite. These sources substantiate related capability but not a specific internal-application invoice-adjustment REST operation or common adjustment schema. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Ericsson** (`ERI-RB-002`), `capability_only`, independent contribution 1. Ericsson Billing describes convergent billing, promotion management and open/TMF-compliant interfaces; Ericsson Monetization describes rating, balance management, invoicing, finance and credit-related capabilities.
  - Source: Ericsson Billing; Ericsson Monetization. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/billing; https://www.ericsson.com/en/oss-bss/monetization
  - Limit: This does not establish an operation-level contract for the generic declared Ericsson system. The saved full reads do not locate a specific billing-adjustment operation for disputes and credits. General billing capability is not treated as operation-level proof. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Oracle Communications** (`OCO-RB-002`), `partial`, independent contribution 1. Oracle Billing Care documents account-level and event adjustments, bill and noncurrency balance adjustments, A/R item adjustments, and retrieval of adjustments for accounts and bill units. The Adjustments API and account-adjustment operation provide product-specific REST methods, paths and payloads. Allocations also documents POST operations for adjustment allocation.
  - Source: Oracle Billing Care 12.0 Adjustments REST API; Oracle Billing Care 12.0 Account Adjustments REST operation; Oracle Billing Care 15.1 Allocations REST API. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://docs.oracle.com/en/industries/communications/billing-revenue/12.0/restapi/api-adjustments.html; https://docs.oracle.com/en/industries/communications/billing-revenue/12.0/restapi/op-adjustments-account-id-get.html; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/api-allocations.html
  - Limit: This does not establish an operation-level contract for generic Oracle Communications. These versioned Billing Care operations do not establish a generic Oracle Communications or cross-vendor internal-application adjustment contract. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.

### Billing Inquiry vendor evidence

- **Amdocs BSS Suite** (`AMB-RB-002`), `partial`, independent contribution 1. Kenan describes interactive invoice documents, invoice-driven self-service, invoice and payment histories, and detailed invoice-data access. Bill Experience describes simplified bills, dynamic charge explanations, estimated bills and real-time spend; Freestyle Billing describes transparent line items and billing-question support.
  - Source: Amdocs Kenan 7; Amdocs Bill Experience; Amdocs Freestyle Billing. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://www.amdocs.com/products-services/kenan; https://amdocs.com/products-services/amdocs-bill-presentment; https://www.amdocs.com/products-services/bss-oss/monetization/freestyle-billing
  - Limit: This does not establish an operation-level contract for the generic Amdocs BSS Suite. These named products substantiate bill inquiry/presentation but not a generic external-customer billing-inquiry REST contract. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Ericsson** (`ERI-RB-002`), `partial`, independent contribution 1. Ericsson Monetization describes invoicing, real-time customer cost/balance information and Invoice Explainability comparing current and previous invoices. The Digitel case describes real-time invoices and consumption for that customer deployment. Ericsson Billing describes batch and on-demand customer documents and open/TMF-compliant interfaces.
  - Source: Ericsson Monetization; Ericsson Digitel billing case; Ericsson Billing. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://www.ericsson.com/en/oss-bss/monetization; https://www.ericsson.com/en/cases/2021/accelerating-digital-transformation-with-billing; https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/billing
  - Limit: This does not establish an operation-level contract for the generic declared Ericsson system. Customer-specific case evidence and general product capability do not establish a common external-customer inquiry REST operation or schema. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Oracle Communications** (`OCO-RB-002`), `partial`, independent contribution 1. Oracle Billing Care documents Get an Invoice PDF by Bill ID, Get Bill Details by Bill ID, and bill-item retrieval for bills and accounts. The saved operation reads provide product-specific request/response evidence, and bill-item responses include charge and discount fields.
  - Source: Oracle Billing Care 15.1 REST API Reference; Oracle Billing Care 15.1 Invoice PDF REST operation; Oracle Billing Care 15.1 Bill Items REST operation. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/index.html; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-bills-invoice-id-get.html; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-items-billunit-id-get.html
  - Limit: This does not establish an operation-level contract for generic Oracle Communications. These Billing Care retrieval operations do not establish a generic Oracle Communications or cross-vendor external-customer inquiry contract. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.

### Collection & Dunning vendor evidence

- **Amdocs BSS Suite** (`AMB-RB-002`), `partial`, independent contribution 1. Kenan describes an integrated solution with invoicing, accounts receivable and collections, plus invoice-driven customer self-service and billing-issue resolution. Customer Engagement describes payments, balances, credits, disputes and refunds with workflow-based case handling.
  - Source: Amdocs Kenan 7; Amdocs Customer Engagement data sheet. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.amdocs.com/products-services/kenan; https://www.amdocs.com/sites/default/files/2022-02/Amdocs-Customer-Engagement-data-sheet-long-7Feb22.pdf
  - Limit: This does not establish an operation-level contract for the generic Amdocs BSS Suite. The located full reads do not establish late-payment reminder file transfer, an external-customer batch interface or a generic Amdocs BSS Suite collections contract. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Ericsson** (`ERI-RB-002`), `partial`, independent contribution 1. The StarHub case says dunning functions were brought into the new Ericsson Billing system and describes expanded online payment channels. The Digitel case describes billing and collection modernization with real-time invoices.
  - Source: Ericsson StarHub billing case; Ericsson Digitel billing case. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.ericsson.com/en/cases/2020/billing-for-the-future; https://www.ericsson.com/en/cases/2021/accelerating-digital-transformation-with-billing
  - Limit: This does not establish an operation-level contract for the generic declared Ericsson system. These are customer-specific deployment outcomes, not product-independent proof of the declared external-customer file-transfer batch boundary. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Oracle Communications** (`OCO-RB-002`), `partial`, independent contribution 1. Oracle Billing Care documents collections actions, scenarios, aging buckets, groups, promise-to-pay agreements, agent assignment and collections-action history. Saved operation reads include Get History of a Collections Action and Assign a Collections Agent to a Bill Unit with product-specific REST payloads.
  - Source: Oracle Billing Care 15.1 REST API Reference; Oracle Billing Care 15.1 Collections Action History REST operation; Oracle Billing Care 15.1 Assign Collections Agent REST operation. Publication/update: date_not_disclosed; date_not_disclosed; date_not_disclosed.
  - URLs: https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/index.html; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-collections-history-action-id-get.html; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-collections-assignagent-post.html
  - Limit: This does not establish an operation-level contract for generic Oracle Communications. These REST operations do not verify the declared file-transfer batch protocol or an external-customer late-payment reminder contract, and do not establish a cross-vendor common schema. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.

### Discount & Promotion vendor evidence

- **Amdocs BSS Suite** (`AMB-RB-002`), `partial`, independent contribution 1. CatalogONE describes discounts, allowances, bundles and eligibility rules defined once and applied consistently across channels, customer segments and systems, with configuration-driven promotion updates. Kenan describes performance-based discounts and promotions within converged billing.
  - Source: Amdocs CatalogONE; Amdocs Kenan 7. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.amdocs.com/products-services/bss-oss/catalog-one; https://www.amdocs.com/products-services/kenan
  - Limit: This does not establish an operation-level contract for the generic Amdocs BSS Suite. These sources do not establish an external-customer REST operation for applying discounts/promotions to charges or a generic suite-wide contract. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Ericsson** (`ERI-RB-002`), `partial`, independent contribution 1. Ericsson Billing describes Promotion Management and open/TMF-compliant interfaces. Ericsson Charging describes flexible packaging, bonuses and discounts, credit control, pricing and product-offer configuration.
  - Source: Ericsson Billing; Ericsson Charging. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/billing; https://www.ericsson.com/en/portfolio/cloud-software-and-services/business-and-operations-support-systems/monetization/charging
  - Limit: This does not establish an operation-level contract for the generic declared Ericsson system. The located evidence supports configuration and charging capability, not a common external-customer REST operation for discount/promotion application to charges. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.
- **Oracle Communications** (`OCO-RB-002`), `partial`, independent contribution 1. Oracle Billing Care documents available discount shares, charges added to sharing groups, and Update Offer Details for a Purchased Product or Discount. Saved bill-item operation responses include discount fields and related charge/adjustment data.
  - Source: Oracle Billing Care 15.1 REST API Reference; Oracle Billing Care 15.1 Bill Items REST operation. Publication/update: date_not_disclosed; date_not_disclosed.
  - URLs: https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/index.html; https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-items-billunit-id-get.html
  - Limit: This does not establish an operation-level contract for generic Oracle Communications. These product-specific subscription, sharing and bill-data operations do not establish the declared external-customer discount/promotion application REST contract or a cross-vendor schema. Product/release-specific evidence is qualified against the generic declared system; suite-wide or cross-vendor proof is not inferred.

## Excluded, unavailable, truncated or non-first-party reads

- https://www.amdocs.com/products-services/bill-experience
- https://www.netcracker.com/portfolio/products/digital-bss/product-management/
- https://pages.netcracker.com/Content-Brochures_NC-Product-Lifecycle-Management-Brochure.html
- https://www.amdocs.com/sites/default/files/2022-06/Amdocs-Digital-Brand-Experience-Platform-in-AWS-Cloud-6jun22.pdf
- https://www.ericsson.com/en/oss-bss/monetization/charging-and-billing-evolved
- https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/rest-endpoints.html
- https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-accounts-id-package-post.html
- https://docs.oracle.com/en/industries/communications/billing-revenue/15.1/bc-rest-api/op-batchrefund-validate-post.html

No capability absence is inferred from any unavailable, unusable, truncated, secondary or product-mismatched page.

## Coverage and next step

The living register changes only these six rows from `not_reviewed` to `reviewed_tranche_3`. Coverage becomes **142 reviewed / 485 unreviewed / 426 vendor-source rows**. Register status counts become 29 pilot / 43 T1 / 46 T2 / 24 T3 / 485 unreviewed. T3 becomes **41/51 reviewed with 10 remaining**; telecom BSS is 25/28 and telecom OSS is 16/23. Batch 21 is next in the authorized batches 20-29 sequence, subject to updated main and green CI.

Issue #12 remains the controlling owner-governed admission decision and issue #16 tracks this review workstream. Reviewed status does not mean evidence complete, boundary suitable or approved.
