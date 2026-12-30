# CR-024 independent evidence-review coverage

## Baseline and scope

- Integration Interface population baseline: `814d17c1825abc6c7adbc7f729aef85db91013a3`
- ISS baseline: `99ee85017e3b1ae9e77d2f471781791ff942b8c2`
- ISC baseline: `1530a667a9eace490fa3344d9afa32fabfb93e64`
- Total population: 627 records.

## Consolidated pilot coverage

| Pilot | Interface records reviewed | Vendor evidence rows |
|---|---:|---:|
| BIN and account-range resolution | 1 | 3 |
| Identity broker and employee portal | 2 | 6 |
| Audit event stream and stream processing | 2 | 6 |
| Financial message acknowledgement | 1 | 3 |
| Card payment transaction authorization | 1 | 3 |
| 3DS challenge routing | 1 | 3 |
| Agent Orchestrator internal interface | 1 | 3 |
| Claim Adjudication Decision | 1 | 3 |
| Usage Record Collection | 1 | 3 |
| Alarm Collection | 1 | 3 |
| Alarm Correlation | 1 | 3 |
| Trouble Ticketing | 1 | 3 |
| Customer Impact Notification | 1 | 3 |
| Field Dispatch | 1 | 3 |
| SLA Assurance | 1 | 3 |
| Capacity Reporting | 1 | 3 |
| Impact Analysis | 1 | 3 |
| Inventory Synchronization | 1 | 3 |
| Resource Inventory | 1 | 3 |
| Resource Lifecycle | 1 | 3 |
| Topology Discovery & Modeling | 1 | 3 |
| Chargeback & Representment | 1 | 3 |
| Network Quality Analytics | 1 | 3 |
| Performance Aggregation & Reporting | 1 | 3 |
| Clearing File Exchange | 1 | 3 |
| Performance Counter Collection | 1 | 3 |
| Service KPI Dashboard | 1 | 3 |
| Card payment network Tranche 1 batch: dispute case management, interchange & scheme fee calculation, network settlement obligation, settlement reconciliation | 4 | 12 |
| Payment processing platform Tranche 1 batch 2: payment intent, refund, payment webhook, payment retry, transaction tax, payment fraud scoring | 6 | 18 |
| Payment processing platform Tranche 1 batch 3: bank debit, card tokenization charge, payment reconciliation, payment reporting, checkout order, payment capture | 6 | 18 |
| Payment processing platform Tranche 1 batch 4: express checkout, wallet, buyer risk assessment, dispute resolution, mass payout, platform ledger | 6 | 18 |
| Payment processing platform Tranche 1 batch 5: platform OAuth token, subscription billing agreement, connected account payout, dunning & retry, payment method vault, payout reconciliation | 6 | 18 |
| Payment processing platform Tranche 1 batch 6: reporting & reconciliation extract, subscription analytics, subscription billing cycle, subscription lifecycle | 4 | 12 |
| Financial messaging network Tranche 1 batch 7: BIC directory, duplicate message detection, ISO 20022 message processing, message traffic reporting, messaging relationship authorization, MT customer credit transfer | 6 | 18 |
| Financial messaging network Tranche 1 batch 8: network governance reporting, sanctions screening, standards-level message validation, store-and-forward message, transaction monitoring exception | 5 | 15 |
| Core banking Tranche 2 batch 9: account opening, account statement generation, balance & interest enquiry, cheque clearing, dormancy & escheatment, end-of-day batch processing | 6 | 18 |
| Core banking Tranche 2 batch 10: general ledger interface, interest accrual & capitalization, regulatory reporting extraction, standing order & scheduled transfer, teller cash management, transaction posting | 6 | 18 |
| Core banking Tranche 2 batch 11: account charges & fees, account mandate & signatory, bulk payment file, certificate of deposit, deposit account origination, deposit interest rate administration | 6 | 18 |
| Core banking Tranche 2 batch 12: deposit regulatory reporting, payment order & fund transfer, arrears & collection, collateral registration & valuation, credit limit & exposure checking, early settlement & restructuring | 6 | 18 |
| Core banking Tranche 2 batch 13: loan disbursement, loan origination decision, loan repayment schedule, loan accrual & recalculation, external credit scoring integration, interbank credit transfer | 6 | 18 |
| Core banking Tranche 2 batch 14: intraday liquidity monitoring, ISO 20022 payment origination, payment sanctions screening, KYC screening, nostro/vostro reconciliation, secure financial message routing | 6 | 18 |
| Core banking Tranche 2 batch 15: SEPA & ACH payment file, FX deal capture, guarantee & avalisation, treasury position & risk reporting, bill collection, counterparty limit enforcement | 6 | 18 |
| Core banking Tranche 2 batch 16: FX netting & settlement, letter of credit issuance, money market placement, treasury end-of-period batch | 4 | 12 |
| Telecom BSS Tranche 3 batch 17: format transformation, mediation assurance, mediation routing, partner settlement, usage correlation & deduplication, fulfillment orchestration | 6 | 18 |
| Telecom BSS Tranche 3 batch 18: order capture, order decomposition, order fallout management, order milestone tracking, order SLA, order status notification | 6 | 18 |
| Telecom BSS Tranche 3 batch 19: quote-to-order, catalog publication, catalog search, offer composition, pricing setup, product catalog | 6 | 18 |
| Telecom BSS Tranche 3 batch 20: product lifecycle, balance & payment processing, billing adjustment, billing inquiry, collection & dunning, discount & promotion | 6 | 18 |
| Telecom BSS/OSS Tranche 3 batch 21: invoice generation, revenue assurance, usage rating, threshold breach detection, activation audit, bulk provisioning | 6 | 18 |
| Telecom OSS Tranche 3 batch 22: network element configuration, provisioning rollback, provisioning validation, service activation | 4 | 12 |
| Mobile core and RAN Tranche 4 batch 23: balance management, charging data record generation, charging mediation, online charging authorization, quota reservation, rating engine interface | 6 | 18 |
| Mobile core and RAN Tranche 4 batch 24: bearer & pdu continuity, detach management, handover execution, mobility registration update, paging, registration & authentication | 6 | 18 |
| Mobile core and RAN Tranche 4 batch 25: session establishment, charging policy control, policy decision delivery, policy reporting, qos policy enforcement, sponsorship policy | 6 | 18 |
| Mobile core and RAN Tranche 4 batch 26: usage quota enforcement, authentication vector provisioning, consent management, family & group subscription, subscriber data replication, subscriber profile management | 6 | 18 |
| Mobile core and RAN Tranche 4 batch 27: subscription change, admission control policy, carrier aggregation, cell capacity reporting, cell configuration, load balancing | 6 | 18 |
| Mobile core and RAN Tranche 4 batch 28: radio bearer admission, radio resource scheduling, coverage kpi, handover execution, handover parameter optimization, mobility robustness | 6 | 18 |
| Mobile core and RAN Tranche 4 batch 29: neighbor relation, anomaly detection, cell self-configuration, coverage & capacity optimization, energy saving, interference mitigation | 6 | 18 |
| ERP Tranche 5 batch 30: accounting document audit, accounts receivable collections, archive document, bank statement and reconciliation, budget control, and cash position and forecasting | 6 | 18 |
| ERP Tranche 5 batch 31: consolidation, cost accounting, credit master data, customer payment posting, expense management, and financial dimension validation | 6 | 18 |
| **Total** | **206** | **618** |

The 206 reviewed records are:
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-bin-account-range-resolution`
- `dea:integration-interface-identity-broker-public`
- `dea:integration-interface-employee-portal-internal`
- `dea:integration-interface-event-streaming-platform-event-streaming-platform-audit-event-stream`
- `dea:integration-interface-event-streaming-platform-event-streaming-platform-stream-processing`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-message-acknowledgement`
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-transaction-authorization`
- `dea:integration-interface-payment-processing-platform-payments-3ds-challenge-routing`
- `dea:integration-interface-agent-orchestrator-internal`
- `dea:integration-interface-claims-management-system-claims-intake-adjudication-claim-adjudication-decision`
- `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-usage-record-collection`
- `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-alarm-collection`
- `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-alarm-correlation`
- `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-trouble-ticketing`
- `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-customer-impact-notification`
- `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-field-dispatch`
- `dea:integration-interface-telecom-operations-support-system-oss-fault-management-service-assurance-sla-assurance`
- `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-capacity-reporting`
- `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-impact-analysis`
- `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-inventory-synchronization`
- `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-resource-inventory`
- `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-resource-lifecycle`
- `dea:integration-interface-telecom-operations-support-system-oss-network-inventory-topology-topology-discovery-modeling`
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-chargeback-representment`
- `dea:integration-interface-telecom-operations-support-system-oss-performance-management-network-quality-analytics`
- `dea:integration-interface-telecom-operations-support-system-oss-performance-management-performance-aggregation-reporting`
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-clearing-file-exchange`
- `dea:integration-interface-telecom-operations-support-system-oss-performance-management-performance-counter-collection`
- `dea:integration-interface-telecom-operations-support-system-oss-performance-management-service-kpi-dashboard`
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-dispute-case-management`
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-interchange-scheme-fee-calculation`
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-network-settlement-obligation`
- `dea:integration-interface-card-payment-network-authorization-clearing-settlement-settlement-reconciliation`
- `dea:integration-interface-payment-processing-platform-payments-payment-intent`
- `dea:integration-interface-payment-processing-platform-payments-refund`
- `dea:integration-interface-payment-processing-platform-payments-payment-webhook`
- `dea:integration-interface-payment-processing-platform-payments-payment-retry`
- `dea:integration-interface-payment-processing-platform-payments-transaction-tax`
- `dea:integration-interface-payment-processing-platform-payments-payment-fraud-scoring`
- `dea:integration-interface-payment-processing-platform-payments-bank-debit`
- `dea:integration-interface-payment-processing-platform-payments-card-tokenization-charge`
- `dea:integration-interface-payment-processing-platform-payments-payment-reconciliation`
- `dea:integration-interface-payment-processing-platform-payments-payment-reporting`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-checkout-order`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-payment-capture`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-express-checkout`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-wallet`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-buyer-risk-assessment`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-dispute-resolution`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-mass-payout`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-platform-ledger`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-platform-oauth-token`
- `dea:integration-interface-payment-processing-platform-checkout-wallet-subscription-billing-agreement`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-connected-account-payout`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-dunning-retry`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-payment-method-vault`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-payout-reconciliation`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-reporting-reconciliation-extract`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-subscription-analytics`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-subscription-billing-cycle`
- `dea:integration-interface-payment-processing-platform-subscription-billing-payouts-subscription-lifecycle`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-bic-directory`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-duplicate-message-detection`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-iso-20022-message-processing`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-message-traffic-reporting`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-messaging-relationship-authorization`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-mt-customer-credit-transfer`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-network-governance-reporting`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-sanctions-screening`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-standards-level-message-validation`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-store-and-forward-message`
- `dea:integration-interface-financial-messaging-network-messaging-connectivity-transaction-monitoring-exception`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-account-opening`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-account-statement-generation`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-balance-interest-enquiry`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-cheque-clearing`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-dormancy-escheatment`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-end-of-day-batch-processing`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-general-ledger-interface`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-interest-accrual-capitalization`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-regulatory-reporting-extraction`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-standing-order-scheduled-transfer`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-teller-cash-management`
- `dea:integration-interface-core-banking-system-customer-deposit-accounts-transaction-posting`
- `dea:integration-interface-core-banking-system-deposits-payments-account-charges-fees`
- `dea:integration-interface-core-banking-system-deposits-payments-account-mandate-signatory`
- `dea:integration-interface-core-banking-system-deposits-payments-bulk-payment-file`
- `dea:integration-interface-core-banking-system-deposits-payments-certificate-of-deposit`
- `dea:integration-interface-core-banking-system-deposits-payments-deposit-account-origination`
- `dea:integration-interface-core-banking-system-deposits-payments-deposit-interest-rate-administration`
- `dea:integration-interface-core-banking-system-deposits-payments-deposit-regulatory-reporting`
- `dea:integration-interface-core-banking-system-deposits-payments-payment-order-fund-transfer`
- `dea:integration-interface-core-banking-system-lending-arrears-collection`
- `dea:integration-interface-core-banking-system-lending-collateral-registration-valuation`
- `dea:integration-interface-core-banking-system-lending-credit-limit-exposure-checking`
- `dea:integration-interface-core-banking-system-lending-early-settlement-restructuring`
- `dea:integration-interface-core-banking-system-lending-loan-disbursement`
- `dea:integration-interface-core-banking-system-lending-loan-origination-decision`
- `dea:integration-interface-core-banking-system-lending-loan-repayment-schedule`
- `dea:integration-interface-core-banking-system-lending-loan-accrual-recalculation`
- `dea:integration-interface-core-banking-system-lending-external-credit-scoring-integration`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-interbank-credit-transfer`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-intraday-liquidity-monitoring`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-iso-20022-payment-origination`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-payment-sanctions-screening`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-kyc-screening`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-nostro-vostro-reconciliation`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-secure-financial-message-routing`
- `dea:integration-interface-core-banking-system-payments-financial-messaging-sepa-ach-payment-file`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-fx-deal-capture`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-guarantee-avalisation`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-treasury-position-risk-reporting`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-bill-collection`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-counterparty-limit-enforcement`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-fx-netting-settlement`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-letter-of-credit-issuance`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-money-market-placement`
- `dea:integration-interface-core-banking-system-trade-finance-treasury-treasury-end-of-period-batch`
- `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-format-transformation`
- `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-mediation-assurance`
- `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-mediation-routing`
- `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-partner-settlement`
- `dea:integration-interface-telecom-business-support-system-bss-mediation-charging-usage-correlation-deduplication`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-fulfillment-orchestration`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-capture`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-decomposition`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-fallout-management`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-milestone-tracking`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-sla`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-order-status-notification`
- `dea:integration-interface-telecom-business-support-system-bss-order-management-orchestration-quote-to-order`
- `dea:integration-interface-telecom-business-support-system-bss-product-offer-catalog-management-catalog-publication`
- `dea:integration-interface-telecom-business-support-system-bss-product-offer-catalog-management-catalog-search`
- `dea:integration-interface-telecom-business-support-system-bss-product-offer-catalog-management-offer-composition`
- `dea:integration-interface-telecom-business-support-system-bss-product-offer-catalog-management-pricing-setup`
- `dea:integration-interface-telecom-business-support-system-bss-product-offer-catalog-management-product-catalog`
- `dea:integration-interface-telecom-business-support-system-bss-product-offer-catalog-management-product-lifecycle`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-balance-payment-processing`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-billing-adjustment`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-billing-inquiry`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-collection-dunning`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-discount-promotion`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-invoice-generation`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-revenue-assurance`
- `dea:integration-interface-telecom-business-support-system-bss-rating-billing-usage-rating`
- `dea:integration-interface-telecom-operations-support-system-oss-performance-management-threshold-breach-detection`
- `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-activation-audit`
- `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-bulk-provisioning`
- `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-network-element-configuration`
- `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-provisioning-rollback`
- `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-provisioning-validation`
- `dea:integration-interface-telecom-operations-support-system-oss-service-provisioning-activation-service-activation`
- `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-balance-management`
- `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-charging-data-record-generation`
- `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-charging-mediation`
- `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-online-charging-authorization`
- `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-quota-reservation`
- `dea:integration-interface-mobile-core-network-epc-5gc-charging-function-rating-engine-interface`
- `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-bearer-pdu-continuity`
- `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-detach-management`
- `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-handover-execution`
- `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-mobility-registration-update`
- `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-paging`
- `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-registration-authentication`
- `dea:integration-interface-mobile-core-network-epc-5gc-mobility-session-management-session-establishment`
- `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-charging-policy-control`
- `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-policy-decision-delivery`
- `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-policy-reporting`
- `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-qos-policy-enforcement`
- `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-sponsorship-policy`
- `dea:integration-interface-mobile-core-network-epc-5gc-policy-control-usage-quota-enforcement`
- `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-authentication-vector-provisioning`
- `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-consent-management`
- `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-family-group-subscription`
- `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-subscriber-data-replication`
- `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-subscriber-profile-management`
- `dea:integration-interface-mobile-core-network-epc-5gc-subscriber-data-management-subscription-change`
- `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-admission-control-policy`
- `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-carrier-aggregation`
- `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-cell-capacity-reporting`
- `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-cell-configuration`
- `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-load-balancing`
- `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-radio-bearer-admission`
- `dea:integration-interface-radio-access-network-ran-cell-radio-resource-management-radio-resource-scheduling`
- `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-coverage-kpi`
- `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-handover-execution`
- `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-handover-parameter-optimization`
- `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-mobility-robustness`
- `dea:integration-interface-radio-access-network-ran-handover-mobility-optimization-neighbor-relation`
- `dea:integration-interface-radio-access-network-ran-self-organizing-network-anomaly-detection`
- `dea:integration-interface-radio-access-network-ran-self-organizing-network-cell-self-configuration`
- `dea:integration-interface-radio-access-network-ran-self-organizing-network-coverage-capacity-optimization`
- `dea:integration-interface-radio-access-network-ran-self-organizing-network-energy-saving`
- `dea:integration-interface-radio-access-network-ran-self-organizing-network-interference-mitigation`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-accounting-document-audit`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-accounts-receivable-collections`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-archive-document`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-bank-statement-reconciliation`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-budget-control`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-cash-position-forecasting`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-consolidation`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-cost-accounting`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-credit-master-data`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-customer-payment-posting`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-expense-management`
- `dea:integration-interface-enterprise-resource-planning-erp-system-financial-accounting-financial-dimension-validation`

## Coverage status

| Measure | Count | Interpretation |
|---|---:|---|
| Population records | 627 | Immutable baseline |
| Boundary-reviewed records | 206 | 29 pilot records + 43 Tranche 1 batch records + 46 Tranche 2 batch records + 34 Tranche 3 batch records + 42 Tranche 4 batch records + 12 Tranche 5 batch records |
| Not yet reviewed | 421 | No substantive vendor/boundary review recorded in these pilots |
| Vendor source rows reviewed | 618 | One row per declared vendor/project reference in the 206 reviewed records |
| Source pages unavailable in this pilot | 0 | All source pages reviewed were retrievable; ACI technical ACK/NACK evidence was not publicly located |
| Source pages unavailable / not publicly located (Tranche 1 batch) | 11 | Visa Developer VROL capability page blocked automated retrieval; Visa VSS first-party public documentation not located (member-confidential); dated secondary copies used and explicitly flagged. Six additional SWIFT technical pages/PDF editions blocked automated retrieval in batch 7 and three additional SWIFT pages blocked retrieval in batch 8 (GSS Sanction Screening API, Standards MT General Information 2025 and Payment Anomaly Detection API); all are listed in the batch findings and none is treated as verified contract evidence |
| Source pages unavailable (Tranche 2 batch 11) | 1 | ACI Payments Hub blocked direct automated retrieval; targeted first-party search excerpts used only for capability-only context, not exact contract evidence. The Temenos pricing page succeeded on retry and is not counted as unavailable |
| Reference-currency completion notices not located (Tranche 2 batches 9-10, 12-15) | 1 | Finastra announced the Universal Banking acquisition on 2026-06-19; no first-party completion notice was located, so current ownership is not inferred; the same limitation applies to batch 9, batch 10 and batches 12-15 Finastra rows. The current Universal Banking page, Sumsub listing and Global PAYplus payment evidence do not resolve acquisition completion or reference currency |
| Source pages not product-specific (Tranche 2 batch 13) | 1 | The ACI Universal Payments URL resolved to generic About ACI content, so no Universal Payments product contract was retrieved; related SWIFT GPI material is not treated as product-contract proof |
| Source pages unavailable (Tranche 2 batch 14) | 2 | The ACI multi-standard payment messaging guide failed retrieval and the Finastra Cash Management viewpoint URL returned 404; successful ACI product pages and the Finastra Cash Management PDF were used instead, and no claim was inferred from the unavailable pages |
| Source pages not product-specific (Tranche 2 batch 14) | 1 | The ACI Universal Payments URL again resolved to generic About ACI content; product-specific ACI pages are used only with explicit mapping limitations |
| Source pages with truncated automated reads (Tranche 2 batch 14) | 6 | Temenos Transact APIs, Finastra Universal Banking, Global PAYplus, Sumsub and Financial Messaging pages, and ACI cross-border educational material were truncated; only located claims and successful page/PDF reads are used |
| Unsupported vendor-reference claims (Tranche 2 batch 14) | 2 | ACI KYC Screening and ACI Nostro/Vostro Reconciliation claims are unsupported by the located generic educational material; this does not prove the capabilities are absent |
| Source pages not product-specific (Tranche 2 batch 15) | 1 | The ACI Universal Payments mapping remains unconfirmed; consolidated corporate-payment and high-value-payment pages are used only with explicit consumer and product-mapping limitations |
| Source pages with truncated automated reads (Tranche 2 batch 15) | 7 | Temenos Transact APIs and BCES; Oracle FX, Direct Banking trade finance, Reports, Limits and Collateral Management, and Outward Retail Bill Contract reads were truncated. Only located text and explicitly identified first-party search excerpts are used; no missing operation or schema is inferred |
| Unsupported vendor-reference claims (Tranche 2 batch 15) | 2 | FIS Guarantee & Avalisation and FIS Bill Collection claims are unsupported by the located open-account supply-chain/receivables material; this does not prove the capabilities are absent |
| Source pages not product-specific (Tranche 2 batch 16) | 4 | All four FIS rows require explicit product mapping: Treasury intercompany netting, ACBS/MBP letter-of-credit material, STCM/Treasury money-market material and the MBP v3.11 benchmark are not silently treated as generic FIS Core Banking contract evidence. Temenos BCES and Data Hub mapping limits are recorded in the batch findings |
| Source pages with truncated automated reads (Tranche 2 batch 16) | 6 | Oracle FX, Import LC and AEOD; Temenos Transact APIs and BCES; and the FIS MBP benchmark were truncated. Only located text and explicitly identified first-party search excerpts are used; no missing operation or schema is inferred |
| Unsupported declared-product claim identified | 1 | Amazon MSK is cited as the Stream Processing implementation, but the reviewed AWS documentation positions MSK as a Kafka source for a separate Managed Service for Apache Flink processing application |
| Source pages unavailable or unusable (Tranche 3 batch 17) | 7 | Three DigitalRoute pages (SOX Monitoring, UDR and Duplicate UDR Inspector) returned no usable automated page content; only explicitly labeled first-party SOX and Duplicate UDR search excerpts are used, and the UDR page is not relied on. Three legacy Matrixx documentation/technical URLs were blocked or unavailable. The separate Netcracker Commerce Management URL returned 404 and is not used. No claim is inferred from unavailable content |
| Publisher-independence correction candidate (Tranche 3 batch 17) | 5 | Amdocs announced on 2026-02-03 that it completed the Matrixx acquisition on 2025-12-23. The five mediation records therefore have two independent legal publishers, not three; Matrixx rows contribute zero. The earlier Usage Record Collection pilot counted Amdocs and Matrixx separately, so its three-publisher treatment is flagged for owner review without rewriting that historical pilot |
| Shared external identifiers (Tranche 3 batch 17) | 3 | AMB/DRZ/MXX-MC-001 are shared by Mediation Assurance, Partner Settlement and the already-reviewed Usage Record Collection pilot. The other 12 batch-17 identifiers are unique to their intended records in the independent all-51 T3 preflight |
| Source pages unavailable or unusable (Tranche 3 batch 18) | 4 | Three Salesforce direct reads returned only 299, 48 or 299 characters and are not relied on: Order Management Roles, Dynamic Revenue Orchestrator and Industries CPQ. The Netcracker Sales and Customer Service Cloud URL returned 404 and is not used. No claim is inferred from unavailable content |
| Source pages not product-specific (Tranche 3 batch 18) | 1 | The separately retrieved Salesforce Order Management platform-events page documents a different Salesforce product and is not silently mapped to Salesforce Communications Cloud or Industries Order Management |
| Product-mapping qualifications (Tranche 3 batch 18) | 6 | All six Amdocs rows use SVO, OSO or DigitalONE material against the generic declared Amdocs BSS Suite reference. The product relationship is stated, but suite-wide or common-contract proof is not inferred |
| Shared external identifiers (Tranche 3 batch 18) | 3 | AMB/SCC/NCK-OM-001 are each shared by Order Capture, Order SLA, Order Status Notification and the still-unreviewed Quote-to-Order record. The other nine distinct batch-18 identifiers are unique to their intended records; the batch has 18 rows but 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 3 batch 19) | 8 | Two Amdocs reads (connectX Catalog loading shell and CatalogONE ebook), four Netcracker reads (two Product Management 404s, microservices-blog 404 and brochure form shell), one Salesforce CPQ Key Features loading/error shell and one Oracle bundles page with no readable content are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 3 batch 19) | 5 | Three Oracle reads were truncated (Product Offering GET, Creating Product Offerings PDF and External Product Catalog Integration PDF). The Appledore Catalog profile is secondary analysis, and the old Amdocs connectX page is only a general TMF overview. None supports a vendor row claim |
| Product-mapping qualifications (Tranche 3 batch 19) | 18 | Every row uses named product/release material against its declared system reference. Amdocs BSS Suite, Netcracker and Oracle Communications are generic references; the Salesforce row uses Industries CPQ/Order Management within Communications Cloud. Suite-wide or cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 3 batch 19) | 6 | AMB/SCC/NCK-OM-001 are each shared by Order Capture, Order SLA, Order Status Notification and Quote-to-Order, now reviewed across batches 18-19. AMB/NCK/OCO-PC-002 are each shared by Catalog Search, Offer Composition and Pricing Setup. PC-001 and PC-004 identifiers are unique to their intended records; the batch has 18 rows but 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 3 batch 20) | 3 | The old Amdocs Bill Experience URL was unreadable, the Netcracker Product Management URL returned 404, and the Netcracker Product Lifecycle Management brochure returned only a 374-character form shell. None is relied on; no capability absence is inferred |
| Source reads excluded from claim support (Tranche 3 batch 20) | 5 | The Amdocs AWS PDF and Ericsson Appledore page were truncated, with the Appledore page also secondary analysis. Three Oracle reads were truncated: REST Endpoints, account package POST and batch-refund validation POST. None supports a vendor row claim |
| Product-mapping qualifications (Tranche 3 batch 20) | 18 | Every row uses named product, release or customer-case material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 3 batch 20) | 6 | AMB/ERI/OCO-RB-002 are each shared by Billing Adjustment, Billing Inquiry, Collection & Dunning, Discount & Promotion and the still-unreviewed Revenue Assurance record. PC-003 and RB-004 identifiers are unique to their intended records; the batch has 18 rows but 9 unique identifiers |
| Source pages unavailable or unusable (Tranche 3 batch 21) | 14 | Four Oracle failure shells, one Nokia failure shell, eight unavailable or unusable Huawei reads including 404s and garbled OceanStor content, and one Netcracker 404 are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 3 batch 21) | 6 | Four Oracle reads, one Nokia NSP PDF and one Netcracker inventory PDF were truncated. None supports a vendor-row claim or implies a missing operation |
| Product-mapping qualifications (Tranche 3 batch 21) | 18 | Every row uses named product, release, conceptual or customer-case material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 3 batch 21) | 6 | AMB/ERI/OCO-RB-002 complete a five-record collision review across batches 20-21. ERO/NOK/NCK-PA-002 are shared by Activation Audit, Bulk Provisioning and the still-unreviewed Service Activation record. The batch has 18 rows but 15 unique identifiers |
| Source pages unavailable or unusable (Tranche 3 batch 22) | 2 | Two Netcracker reads failed or returned 404 and are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 3 batch 22) | 5 | Five Nokia PDF or HTML reads were truncated. None supports a vendor-row claim or implies a missing operation |
| Product-mapping qualifications (Tranche 3 batch 22) | 12 | Every row uses named product, API release, conceptual or customer-case material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 3 batch 22) | 3 | ERO/NOK/NCK-PA-002 complete a three-record collision review across Activation Audit, Bulk Provisioning and Service Activation in batches 21-22. The batch has 12 rows and 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 4 batch 23) | 1 | One Amdocs product-page read returned no usable content and is not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 4 batch 23) | 3 | One Nokia HTML read and two Amdocs investor reads were truncated. None supports a vendor-row claim or implies a missing operation |
| Secondary sources excluded from claim support (Tranche 4 batch 23) | 1 | One Nokia-hosted Analysys Mason series article is secondary conceptual material and is not used as first-party product proof |
| Product-mapping qualifications (Tranche 4 batch 23) | 18 | Every row uses named product and release material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 4 batch 23) | 3 | NKC/ERI/MXX-OC-001 complete a four-record collision review across Balance Management, Charging Mediation, Online Charging Authorization and Rating Engine Interface. The batch has 18 rows and 9 unique identifiers |
| Matrixx ownership qualification (Tranche 4 batch 23) | 6 | All six Matrixx rows use Amdocs-owned product evidence and count as one publisher independent from Nokia and Ericsson. No separate Amdocs reference exists in these records, so there is no double count |
| Source reads excluded from claim support (Tranche 4 batch 24) | 4 | Truncated reads do not support vendor-row claims or imply a missing operation |
| Product-mapping qualifications (Tranche 4 batch 24) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 4 batch 24) | 3 | ERI-MS-001 across Mobility Registration Update, Paging, Registration & Authentication; NKC-MS-001 across Mobility Registration Update, Paging, Registration & Authentication; ZTE-MS-001 across Mobility Registration Update, Paging, Registration & Authentication. The batch has 18 rows and 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 4 batch 25) | 3 | Unavailable or unusable reads are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 4 batch 25) | 3 | Truncated reads do not support vendor-row claims or imply a missing operation |
| Product-mapping qualifications (Tranche 4 batch 25) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 4 batch 25) | 3 | ERI-PC-002 across Charging Policy Control, Policy Reporting, Sponsorship Policy, policy control usage quota enforcement; HWE-PC-002 across Charging Policy Control, Policy Reporting, Sponsorship Policy, policy control usage quota enforcement; NKC-PC-002 across Charging Policy Control, Policy Reporting, Sponsorship Policy, policy control usage quota enforcement. The batch has 18 rows and 12 unique identifiers |
| Product-mapping qualifications (Tranche 4 batch 26) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 4 batch 26) | 6 | ERI-PC-002 across policy control charging policy control, policy control policy reporting, policy control sponsorship policy, Usage Quota Enforcement; ERI-SD-002 across Authentication Vector Provisioning, Consent Management, Family & Group Subscription; HWE-PC-002 across policy control charging policy control, policy control policy reporting, policy control sponsorship policy, Usage Quota Enforcement; HWE-SD-002 across Authentication Vector Provisioning, Consent Management, Family & Group Subscription; NKC-PC-002 across policy control charging policy control, policy control policy reporting, policy control sponsorship policy, Usage Quota Enforcement; NKC-SD-002 across Authentication Vector Provisioning, Consent Management, Family & Group Subscription. The batch has 18 rows and 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 4 batch 27) | 6 | Unavailable or unusable reads are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 4 batch 27) | 2 | Truncated reads do not support vendor-row claims or imply a missing operation |
| Product-mapping qualifications (Tranche 4 batch 27) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 4 batch 27) | 3 | ERI-RR-002 across Admission Control Policy, Carrier Aggregation, Cell Capacity Reporting, cell radio resource management radio bearer admission; HWR-RR-002 across Admission Control Policy, Carrier Aggregation, Cell Capacity Reporting, cell radio resource management radio bearer admission; NOK-RR-002 across Admission Control Policy, Carrier Aggregation, Cell Capacity Reporting, cell radio resource management radio bearer admission. The batch has 18 rows and 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 4 batch 28) | 2 | Unavailable or unusable reads are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 4 batch 28) | 1 | Truncated reads do not support vendor-row claims or imply a missing operation |
| Product-mapping qualifications (Tranche 4 batch 28) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 4 batch 28) | 6 | ERI-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness; ERI-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; HWR-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness; HWR-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; NOK-RR-002 across cell radio resource management admission control policy, cell radio resource management carrier aggregation, cell radio resource management cell capacity reporting, Radio Bearer Admission; ZTE-HM-001 across Coverage KPI, Handover Execution, Mobility Robustness. The batch has 18 rows and 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 4 batch 29) | 6 | Unavailable or unusable reads are not relied on. No capability absence is inferred |
| Secondary sources excluded from claim support (Tranche 4 batch 29) | 1 | Secondary material is not used as first-party product proof |
| Product-mapping qualifications (Tranche 4 batch 29) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 4 batch 29) | 3 | ERI-SO-003 across Anomaly Detection, Energy Saving, Interference Mitigation; HWR-SO-003 across Anomaly Detection, Energy Saving, Interference Mitigation; NOK-SO-003 across Anomaly Detection, Energy Saving, Interference Mitigation. The batch has 18 rows and 12 unique identifiers |
| Source pages unavailable or unusable (Tranche 5 batch 30) | 27 | Unavailable or unusable reads are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 5 batch 30) | 9 | Truncated reads do not support vendor-row claims or imply a missing operation |
| Preview-only reads excluded from claim support (Tranche 5 batch 30) | 2 | Preview-only material does not support vendor-row claims or imply a missing operation |
| Navigation-only reads excluded from claim support (Tranche 5 batch 30) | 6 | Generic navigation is not document-body evidence and does not imply absence |
| Legacy or mismatched product reads excluded (Tranche 5 batch 30) | 2 | Legacy or different-product material is not evidence for the generic declared system and does not imply absence |
| Out-of-scope reads excluded from claim support (Tranche 5 batch 30) | 5 | Adjacent or different-scope material was not selected for claims and does not imply absence |
| Product-mapping qualifications (Tranche 5 batch 30) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |
| Shared external identifiers (Tranche 5 batch 30) | 3 | D3-FI-022 across Accounting Document Audit, Cash Position & Forecasting, financial accounting payment approval release; OFU-FI-022 across Accounting Document Audit, Cash Position & Forecasting, financial accounting payment approval release; S4-FI-022 across Accounting Document Audit, Cash Position & Forecasting, financial accounting payment approval release. The batch has 18 rows and 15 unique identifiers. Payment Approval Release is outside batch 30 and remains unreviewed, so all three FI-022 collision reviews remain open |
| Contradictory vendor evidence (Tranche 5 batch 30) | 1 | Microsoft D3-FI-022 on Accounting Document Audit explicitly conflicts with automated batch-job auditing; owner and maintainer clarification is required |
| Source pages unavailable or unusable (Tranche 5 batch 31) | 19 | Unavailable or unusable reads are not relied on. No capability absence is inferred |
| Source reads excluded from claim support (Tranche 5 batch 31) | 3 | Truncated reads do not support vendor-row claims or imply a missing operation |
| Preview-only reads excluded from claim support (Tranche 5 batch 31) | 5 | Preview-only material does not support vendor-row claims or imply a missing operation |
| Navigation-only reads excluded from claim support (Tranche 5 batch 31) | 2 | Generic navigation is not document-body evidence and does not imply absence |
| Legacy or mismatched product reads excluded (Tranche 5 batch 31) | 3 | Legacy or different-product material is not evidence for the generic declared system and does not imply absence |
| Out-of-scope reads excluded from claim support (Tranche 5 batch 31) | 7 | Adjacent or different-scope material was not selected for claims and does not imply absence |
| Other excluded reads (Tranche 5 batch 31) | 4 | Excluded material does not support claims and does not imply absence |
| Product-mapping qualifications (Tranche 5 batch 31) | 18 | Every row uses named product, release or conceptual material against generic declared system references. Suite-wide, current-release and cross-vendor proof is not inferred |

The 206 reviewed records have complete boundary assessment rows. This does not mean their vendor evidence is complete or their interfaces are suitable for approval. The findings identify material boundary/evidence gaps across the 206 reviewed records.

## Current recommendations

| Interface | Reviewer recommendation | Owner decision |
|---|---|---|
| BIN and account-range resolution | `remediate_vendor_evidence` and `remediate_boundary_definition` | Not decided |
| Identity broker public | `remediate_boundary_definition` | Not decided |
| Employee portal internal | `remediate_boundary_definition` | Not decided |
| Audit event stream | `remediate_boundary_definition` | Not decided |
| Stream processing | `remediate_boundary_definition` | Not decided |
| Message acknowledgement | `remediate_boundary_definition`; ACI technical evidence also requires remediation | Not decided |
| Transaction authorization | `remediate_boundary_definition`; composite reference represents only two independent publishers | Not decided |
| 3DS challenge routing | `remediate_boundary_definition`; three PSPs support the capability but do not establish one common REST boundary | Not decided |
| Agent Orchestrator internal interface | `remediate_boundary_definition`; vendor agent runtimes do not establish the component's internal RPC contract | Not decided |
| Claim Adjudication Decision | `remediate_boundary_definition`; Guidewire API flows are documented, while Duck Creek and Sapiens public evidence does not establish the same decision contract | Not decided |
| Usage Record Collection | `remediate_boundary_definition`; vendor evidence supports usage mediation/charging capability but not a shared event-stream contract. MC-001 is shared with Mediation Assurance and Partner Settlement; Amdocs/Matrixx common ownership makes the pilot three-publisher treatment a correction candidate | Not decided |
| Alarm Collection | `remediate_boundary_definition`; Nokia, Ericsson and Huawei support alarm management but do not establish one event-stream contract or a clear boundary direction | Not decided |
| Alarm Correlation | `remediate_boundary_definition`; vendor sources support correlation capability but do not establish common REST operations, request/response schemas or incident semantics | Not decided |
| Trouble Ticketing | `remediate_boundary_definition`; vendor sources support ticketing workflows but do not establish common REST ticket resources, lifecycle transitions or system-of-record rules | Not decided |
| Customer Impact Notification | `remediate_boundary_definition`; sources do not establish a common external-customer message-topic/event-push contract, recipient model or delivery semantics | Not decided |
| Field Dispatch | `remediate_boundary_definition`; vendors substantiate field-dispatch capability but not a common REST API, work-item schema or assignment lifecycle | Not decided |
| SLA Assurance | `remediate_boundary_definition`; vendors substantiate SLA assurance capability and partial API integration, but not a common SLA assurance REST resource model, operations, SLO/SLI schema or breach-query contract | Not decided |
| Capacity Reporting | `remediate_boundary_definition`; vendors substantiate capacity analytics and reporting capabilities but not a common regional batch file-transfer contract or report schema | Not decided |
| Impact Analysis | `remediate_boundary_definition`; vendors substantiate service impact-analysis capability but not a common standalone REST request-response contract or result model | Not decided |
| Inventory Synchronization | `remediate_boundary_definition`; vendors substantiate discovery/reconciliation and inventory synchronization capability, but not the declared common batch file-transfer boundary | Not decided |
| Resource Inventory | `remediate_boundary_definition`; vendors substantiate resource inventory capability and API-based access, but the canonical REST contract, resource model and operation semantics are not established | Not decided |
| Resource Lifecycle | `remediate_boundary_definition`; vendors substantiate lifecycle capabilities across inventory resources, services and VNFs/CNFs, but not a common resource lifecycle REST contract, state model or transition authority | Not decided |
| Topology Discovery & Modeling | `remediate_boundary_definition`; vendors corroborate topology discovery and modelling, but not the declared common batch file-transfer exchange, schema or delivery semantics | Not decided |
| Chargeback & Representment | `remediate_boundary_definition`; the composite Card Networks reference duplicates Visa and Mastercard, and public evidence does not establish one common REST case-management boundary | Not decided |
| Network Quality Analytics | `remediate_boundary_definition`; vendors corroborate performance analytics and KPI trends, but do not establish a common analyst-facing REST query/report contract | Not decided |
| Performance Aggregation & Reporting | `remediate_boundary_definition`; vendors corroborate reporting and aggregation capability, but not a common batch file-transfer contract, report schema or delivery/reconciliation semantics | Not decided |
| Clearing File Exchange | `remediate_boundary_definition`; Visa TC 33.A and Mastercard IPM are distinct network-specific formats and the multi-directional file flows are not specified as one common contract | Not decided |
| Performance Counter Collection | `remediate_boundary_definition`; vendors corroborate counter collection, but the evidence does not establish one common event-stream contract or disambiguate collection from internal publication | Not decided |
| Service KPI Dashboard | `remediate_boundary_definition`; vendors corroborate KPI dashboards/reporting, but the evidence does not establish a common REST contract or whether the API serves KPI data, dashboard definitions or a hosted UI | Not decided |
| Dispute Case Management | `remediate_vendor_evidence` and `remediate_boundary_definition`; VROL and Mastercom are distinct dispute platforms/APIs and no common case-management contract is established; composite reference represents only two independent publishers | Not decided |
| Interchange & Scheme Fee Calculation | `remediate_vendor_evidence` and `remediate_boundary_definition`; published region-specific rate tables do not establish a common batch file-transfer calculation contract | Not decided |
| Network Settlement Obligation | `remediate_vendor_evidence` and `remediate_boundary_definition`; Visa VSS documentation is member-confidential (dated secondary copy only) and Mastercard GCMS material describes network-internal settlement, not a common external-partner file boundary | Not decided |
| Settlement Reconciliation | `remediate_boundary_definition`; supplementary pilot located Visa first-party developer evidence (VisaNet Connect Acceptance, Get Settlement API) not found in T1 review; Visa reports/APIs and Mastercard SAM advisements/EOS files remain network- and product-specific with no common internal-analyst batch contract | Not decided |
| Payment Intent | `remediate_boundary_definition`; Stripe PaymentIntents, PayPal Orders v2 and Adyen Checkout API are distinct payment-creation resource models with no common vendor-neutral contract | Not decided |
| Refund | `remediate_boundary_definition`; all three vendors corroborate refunds but with different refunded-object identity, reason vocabularies and notification semantics | Not decided |
| Payment Webhook | `remediate_boundary_definition`; strongest pattern-level corroboration (HTTPS event push with signature verification at all three vendors) but declared message-topic kind does not match the documented mechanism and schemas differ | Not decided |
| Payment Retry | `remediate_boundary_definition`; declared file-transfer/batch boundary contradicted by evidence of automated in-platform retry features (Smart Retries, subscription thresholds, Auto Rescue) | Not decided |
| Transaction Tax | `remediate_vendor_evidence` and `remediate_boundary_definition`; Stripe and Adyen document calculation APIs but no first-party PayPal tax-calculation API was located, so three-vendor corroboration is not supported | Not decided |
| Payment Fraud Scoring | `remediate_boundary_definition`; Radar, Fraud Protection Advanced and RevenueProtect corroborate risk capability but no common analyst-facing scoring contract or score scale | Not decided |
| Bank Debit | `remediate_vendor_evidence` and `remediate_boundary_definition`; Stripe and Adyen document scheme-specific direct debit but no first-party PayPal merchant bank-debit API was located | Not decided |
| Card Tokenization Charge | `remediate_boundary_definition`; all three vendors corroborate vault-and-charge capability with materially different token models (PaymentMethod, payment tokens v3, shopperReference tokens) | Not decided |
| Payment Reconciliation | `remediate_boundary_definition`; reconciliation artefacts exist at all three vendors but mechanisms differ (scheduled reports, transaction search API, settlement reports plus webhook references) | Not decided |
| Payment Reporting | `remediate_boundary_definition`; reporting corroborated at all three vendors and PayPal SFTP reports match the declared kind, but catalogs, schemas and delivery channels are vendor-specific | Not decided |
| Checkout Order | `remediate_boundary_definition`; PayPal Orders, Stripe Checkout Sessions and Adyen payment sessions are different boundary shapes with different UI responsibility splits | Not decided |
| Payment Capture | `remediate_boundary_definition`; capture corroborated at all three vendors but timing models, captured-object identity and notification behavior differ | Not decided |
| Express Checkout | `remediate_boundary_definition`; evidenced as vendor UI components/SDKs (PayPal Checkout buttons, Stripe Express Checkout Element, Adyen express buttons), not the declared REST boundary | Not decided |
| Wallet | `remediate_boundary_definition`; wallets exist as payment methods inside each vendors checkout, not as a standalone wallet resource API matching the declaration | Not decided |
| Buyer Risk Assessment | `remediate_boundary_definition`; risk capability is embedded in payment flows/products with no standalone analyst assessment API; evidence overlaps payment fraud scoring | Not decided |
| Dispute Resolution | `remediate_boundary_definition`; real dispute-management APIs at all three vendors, but declared external-partner direction conflicts with the customer-initiated dispute model | Not decided |
| Mass Payout | `remediate_boundary_definition`; batch payout capability corroborated through REST APIs (PayPal Payouts v1, Stripe Payouts, Adyen Payouts), not the declared file-transfer kind | Not decided |
| Platform Ledger | `remediate_boundary_definition`; three different ledger models (PayPal balance reports, Stripe Balance Transactions, Adyen balance accounts) with no common ledger boundary | Not decided |
| Platform OAuth Token | `remediate_vendor_evidence` and `remediate_boundary_definition`; PayPal and Stripe Connect document different OAuth flows, while Adyen general APIs use API key/basic authentication and located Adyen OAuth is open-banking-specific | Not decided |
| Subscription Billing Agreement | `remediate_boundary_definition`; customer approval, mandates and recurring tokens corroborate the capability but not one common billing-agreement resource | Not decided |
| Connected Account Payout | `remediate_vendor_evidence` and `remediate_boundary_definition`; Stripe Connect corroborates connected-account payouts, PayPal only general batch payouts, and no Zuora Billing connected-account payout API was located | Not decided |
