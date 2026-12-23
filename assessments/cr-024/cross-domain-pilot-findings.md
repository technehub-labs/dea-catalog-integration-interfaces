# CR-024 cross-domain evidence review pilot

## Scope

This tranche extends the initial card-payment BIN/account-range pilot with two component-bound interfaces from different system classes:

- `dea:integration-interface-identity-broker-public` - identity and access management.
- `dea:integration-interface-employee-portal-internal` - employee experience.

It is a representative pilot, not a population-wide review. Both records are legacy anchors and remain `active/proposed`.

## Immutable baseline

- Integration Interface catalogue: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- Information System Services: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- Application Components: `1530a667a9eace490fa3344d9afa32fabfb93e64`

The component bindings were checked against the pinned ISC records:
- Identity Broker: `entities/v1-alpha/components/security/components/information-system-component-identity-broker/component.yaml`; the component contains OIDC discovery, token issuer and session-store components.
- Employee Portal Platform: `entities/v1-alpha/components/employee-experience/components/information-system-component-employee-portal-platform/component.yaml`; the component contains frontend and BFF components.

The component records establish architecture/composition and active status. They do not define a technical interface contract or provide an approval field. Active component status is not interface admission.

## Findings

### Identity Broker Public Interface

The three cited publishers are distinct: Ping Identity, Microsoft and Keycloak. First-party documentation supports related federation/brokering capabilities. However, the sources describe different protocol roles and product behaviors:
- PingFederate documents OpenID Connect relying-party behavior.
- Microsoft Entra External ID documents federation with a custom OIDC identity provider.
- Keycloak documents an identity-broker role supporting OIDC and SAML, including redirect-based flows.

The record's `rest-api` and `request-response` labels are too coarse to characterize a public federation boundary that may include OIDC and SAML flows. It lacks protocol profiles, issuer/audience/subject rules, claim/assertion mappings, trust establishment, signing/encryption, logout and error semantics. The sources do not establish one interchangeable vendor-neutral contract.

Recommendation: `remediate_boundary_definition`.

### Employee Portal Internal Interface

The three cited publishers are distinct: SAP, Workday and ServiceNow. Their public sources evidence different architectural layers:
- SAP SuccessFactors publishes REST and OData APIs for HCM resources.
- Workday publishes REST APIs for business objects, workers and processes.
- ServiceNow Employee Center documentation describes a portal experience and integration capabilities, not an equivalent employee-portal API contract.

The record appears to conflate the portal's user-facing interaction boundary with backend HCM/service integrations. The pinned ISC component contains frontend and BFF components, but the component record does not supply operation-level interface evidence. The record lacks workflow-to-operation mapping, resource paths, schemas, authorization scopes, event/callback behavior, error handling and versioning.

Recommendation: `remediate_boundary_definition`; the ServiceNow reference should be reassessed for claim coverage because it evidences a portal capability rather than an equivalent API.

## Outcome and limitations

Both records remain proposed and non-admitted. The recommendations are not owner decisions. No interface or upstream record was changed.

This tranche demonstrates that:
1. three distinct vendors may still fail to substantiate one shared boundary;
2. source evidence must be evaluated at the correct architectural layer;
3. component composition supports context and binding, not a technical contract;
4. protocol-specific federation flows should not be flattened into a generic REST/request-response label without explicit profile evidence.

The remaining population is not reviewed by this pilot. Coverage must be reported explicitly and all unreviewed records remain non-admitted.
