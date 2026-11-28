# Edenred Canonical Model — V0 Baseline

*Entities, generic Systems of Record, reference lists, bundles and rules, Primary assets and the Complex assets of four 360s. Version V0 Baseline, 2026-10-29. Owner: Head of Assets Engineering & Acceleration.*

New to these terms? Start with section 13, the glossary in plain words. R0, R1, W1 and W2 are risk tiers, set per action; the glossary explains them.

**V0 Baseline.** Every generic System of Record, entity, reference list, Primary asset and Complex asset in this file carries the tag V0 Baseline. A number is certified once the business units and the business lines confirm it in use.

No vendor name outside bindings, products and declared systems of record.

**Definition.** The canonical model is our entities, the bundles that keep some of them together and the contracts they must meet to be certified — one model, applied one country and one business line at a time.

**In numbers:** 81 entities — 71 canonical, realised per country and business line, and 10 group references, global (28 master · 29 document · 18 event · 6 reference) · 33 generic System-of-Record types · 9 bundles, with 56 entities travelling alone · 97 domain rules (58 entity, 11 bundle, 28 reference) and 13 common rules.

## 1 · The ten commandments

| # | Commandment |
|---|---|
| 1 | Name things in Edenred language. Vendors appear only in bindings. |
| 2 | One System of Record per entity, per country and business line. Authority is set by entity, never by attribute. |
| 3 | Link, never merge silently, never write back. A merge is W2, approved and reversible. |
| 4 | The key is the Edenred ID; the tax identifier is the anchor, and the grade travels with every number. |
| 5 | Every record keeps its source identity: system, instance, record ID. |
| 6 | Never overwrite history. Every link is dated; closed, inactive, not received and unmatched are four different states. |
| 7 | One country, one business line. Instances are never merged; another line learns at most "known to Edenred". |
| 8 | Certify each source's runs on their own; a bundle arrives whole. A failing source blocks only the answers that need it. |
| 9 | One word, one rule card, one owner, one arbitrator. "Revenue" says which revenue. |
| 10 | Every answer shows its as-of date, its coverage, its grade and the owner of its gaps. |

**Admitting an outside practice.** (1) It breaks no commandment. (2) It can be said in our vocabulary. (3) It has a named, dated source. (4) It is recorded as a proposal and approved before use.

## 2 · The thirteen domains

**Internal & Knowledge.** What the organisation knows and how it works: content, shared data, collaboration and work management.

**Governance & Platform.** The spine made queryable: rules, risk tiers and approvals, with identity and observability built in.

**Operations & Commerce.** The regulated core: money moves, cards live, fleets run, bills recur. Most W2 actions sit here.

**Customer Lifecycle.** The revenue engine: from first touch to signed commerce, with a different privacy regime at each stage.

| Domain | What it covers | Family | Meaning owner |
|---|---|---|---|
| D01 Knowledge & Content | What the group has written and published — policies, playbooks, articles, documents — and the search across them. | Internal & Knowledge | Group |
| D02 Governance & Controls | The platform's rules made queryable: risk tiers, policies, lanes, approvals and audit; plus identity, digital log-ins and the observability of agents. | Governance & Platform | Group |
| D03 Enterprise Data & Referential | The group's shared data: who companies and places are, the reference lists, the product catalogue, certified metrics and the data catalogue. | Internal & Knowledge | Group |
| D04 Collaboration & Productivity | Mail, calendars, chats, meetings and shared documents. | Internal & Knowledge | Group functions — to confirm |
| D05 Work & Service Management | Internal work: tickets, incidents, problems and changes, and the observability of Edenred's own services. | Internal & Knowledge | Group functions — to confirm |
| D06 Payments & Settlement | Money that moves: authorisations, transactions, acceptance at merchants, clearing, settlement and disputes. | Operations & Commerce | the business line |
| D07 Cards, Programs & Users | What a client sets up and who uses it: programs, cards, tags and tokens; beneficiaries in Benefits & Engagement and drivers in Mobility — two canonical models, never merged. | Operations & Commerce | the business line |
| D08 B2B Commerce & Contracts | How we sell and agree: price lists, quotes, contracts, sales orders and final orders. | Customer Lifecycle | the business line |
| D09 Billing & Subscription | Recurring charges: billing accounts, subscriptions, rating and invoice runs. | Operations & Commerce | the business line |
| D10 Finance & Invoicing | Fiscal invoices, payments received, receivables, the general ledger and the company structure. | Operations & Commerce | the business line |
| D11 Customer & Service | The client relationship: clients, their groups, units and contacts, opportunities, cases, calls, conversations and feedback. | Customer Lifecycle | the business line |
| D12 Marketing, Prospects & Leads | Before the relationship: prospects, campaigns, consent and outreach. | Customer Lifecycle | the business line |
| D13 Fleet & Telematics | The Mobility artery: vehicles, telematics, tolls, EV charging and maintenance — the vehicle, its sensors and its services. | Operations & Commerce | the business line |

## 3 · Generic Systems of Record

1. Each entity has exactly one generic SoR type per country-and-BL instance.
2. One product can play several types; a type can be realised by different products per instance (see products).
3. The generic type is the value of the envelope's source_system.

| Code | Generic SoR | Group | Masters | Domains |
|---|---|---|---|---|
| `marketing` | Marketing and activation | Customer lifecycle | Campaign · Audience · Activation Event · Offer | D12 Marketing, Prospects & Leads |
| `consent` | Consent & preferences | Customer lifecycle | Consent | D12 Marketing, Prospects & Leads |
| `sales` | Sales | Customer lifecycle | Prospect · Client · Client Group · Client Contact · Distribution Partner · Opportunity · Quote · Engagement Activity | D11 Customer & Service · D12 Marketing, Prospects & Leads · D08 B2B Commerce & Contracts |
| `customer_service` | Customer service | Customer lifecycle | Case | D11 Customer & Service |
| `contact_centre` | Contact centre (calls) | Customer lifecycle | Call | D11 Customer & Service |
| `conversations` | Conversations (messaging and agent conversations) | Customer lifecycle | Conversation | D11 Customer & Service |
| `customer_feedback` | Customer feedback (surveys) | Customer lifecycle | Feedback | D11 Customer & Service |
| `business_verification` | Business verification (KYB) | Customer lifecycle | Verification | D03 Enterprise Data & Referential |
| `contract_management` | Contract management | Customer lifecycle | Contract · Roaming Agreement | D08 B2B Commerce & Contracts |
| `product_catalogue` | Product catalogue | Offer, pricing and orders | Solution | D03 Enterprise Data & Referential |
| `pricing_rating` | Pricing & rating | Offer, pricing and orders | Price List | D08 B2B Commerce & Contracts |
| `order_capture` | Order capture | Offer, pricing and orders | Sales Order | D08 B2B Commerce & Contracts |
| `order_management` | Order management | Offer, pricing and orders | Final Order | D08 B2B Commerce & Contracts |
| `program_card_management` | Program & card management (issuing) | Instruments, programs and operations | Client Program · Card · Client Unit · Balance Snapshot | D07 Cards, Programs & Users · D11 Customer & Service |
| `beneficiary_management` | Beneficiary management | Instruments, programs and operations | Beneficiary | D07 Cards, Programs & Users |
| `transaction_processing` | Transaction processing | Instruments, programs and operations | Transaction | D06 Payments & Settlement |
| `merchant_acquiring_settlement` | Merchant acquiring & settlement | Instruments, programs and operations | Partner Merchant · Acceptance Point · Merchant Settlement · Basket Line | D06 Payments & Settlement |
| `fleet_management` | Fleet management | Instruments, programs and operations | Vehicle · Driver · Maintenance Order · Tyre Set · Lease Contract · Insurance Policy · Vehicle Tax Record · Inspection · Fine · Home-Charging Reimbursement | D13 Fleet & Telematics · D07 Cards, Programs & Users |
| `telematics` | Telematics | Instruments, programs and operations | Telematics Device | D13 Fleet & Telematics |
| `toll_services` | Toll services | Instruments, programs and operations | Toll Tag | D07 Cards, Programs & Users |
| `ev_charging` | EV charging | Instruments, programs and operations | Charging Site · Charge Point · EVSE · Connector · Charging Session · Charge Token · Site Owner Payout · Roaming Settlement · EVSE Status Change | D13 Fleet & Telematics · D07 Cards, Programs & Users · D10 Finance & Invoicing · D06 Payments & Settlement |
| `billing_subscription` | Billing & subscription | Money | Billing Account · Subscription | D09 Billing & Subscription |
| `invoicing_receivables` | Invoicing & receivables | Money | Invoice · Client Payment | D10 Finance & Invoicing |
| `general_ledger` | General ledger | Money | GL Account · Edenred Company · Business Unit · Cost Allocation · Accounting Entry · Energy Supply Invoice | D10 Finance & Invoicing · D03 Enterprise Data & Referential |
| `customer_identity_access` | Customer identity & access | Digital channels | Digital Account · Sign-in | D02 Governance & Controls |
| `product_analytics` | Product analytics | Digital channels | Product Event | D11 Customer & Service |
| `knowledge_documents` | Knowledge & documents | Internal and data | Knowledge Article · Document | D01 Knowledge & Content · D04 Collaboration & Productivity |
| `work_it_service_management` | Work & IT service management | Internal and data | Work Item · Incident · Problem · Change | D05 Work & Service Management |
| `identity_registry` | Identity registry | Internal and data | Legal Entity · Place | D03 Enterprise Data & Referential |
| `reference_data_register` | Reference-data register | Internal and data | Residual Value Reference · Price Index · Value sets of the register, the Edenred Reference Framework among them (not entities) | D03 Enterprise Data & Referential |
| `metric_semantic_catalogue` | Metric & semantic catalogue | Internal and data | Metric Definition | D03 Enterprise Data & Referential |
| `signal_register` | Signal register | Internal and data | Signal | D03 Enterprise Data & Referential |
| `recommendation_log` | Recommendation log | Internal and data | Recommendation | D03 Enterprise Data & Referential |

**Not a System of Record:** `official_register` — gives dated observations on a Client; never a System of Record.

| Product (example) | Generic SoR types it plays |
|---|---|
| Salesforce | sales · customer_service · contract_management · order_capture · pricing_rating (self-serve price books) · billing_subscription (simpler cases) · conversations (human-handled messaging, where no conversation runtime runs) |
| KYB and company-data providers — Creditsafe, Pappers (to confirm per country) | business_verification (the CRM shows the decision; it does not master it) |
| Marketing Cloud Next (Home Org) | marketing (campaigns and journeys) |
| Selligent | marketing (campaigns and activation, per country) |
| Braze | marketing (customer engagement and activation, per country) |
| Genesys — the standard | contact_centre (calls and call routing) |
| Zendesk | contact_centre (in a few places) |
| OneTrust — the standard | consent |
| Didomi | consent (in a few places) |
| Cloud-Native conversation runtime | conversations (agent conversations, e.g. Moonshot) |
| Product master | product_catalogue |
| Pricing engine | pricing_rating |
| Back-office OMS | order_management |
| Paytech — the Core Issuing & Payments Platform, every country and both business lines | program_card_management · transaction_processing · merchant_acquiring_settlement |
| Vouchers and rewards platforms | program_card_management · transaction_processing (per instance — the rewards platform of one Engagement business unit, to confirm with the BL) |
| Benefits & Engagement platform | beneficiary_management (the employer's HR files feed it) |
| Mobility platform | fleet_management |
| Fleetlink — Edenred's telematics programme | telematics |
| Toll platform | toll_services |
| Spirii | ev_charging |
| Zuora — the standard | billing_subscription · pricing_rating (rating) |
| Oracle Finance | invoicing_receivables · general_ledger |
| Core products authentication service | customer_identity_access (the digital log-ins of clients, merchants and users) |
| Medallia | customer_feedback (merchants, users and clients) |
| Mixpanel — the reference (Smarter, Summit…) | product_analytics |
| Piano | product_analytics (a portal or app that does not run Mixpanel; one analytics source per portal) |
| Confluence & SharePoint · Microsoft 365 | knowledge_documents |
| Jira | work_it_service_management |
| Core360 registry | identity_registry — Legal Entity and Place (played by EDP 360 itself, never by a source system) |
| Core360 | signal_register · recommendation_log (played by EDP 360 itself: the signals it records and the recommendations its models and agents make) |
| Unity Catalog + Atlan | metric_semantic_catalogue · reference_data_register (the authored catalogue) |
| Entity | Standard |
| Transaction | ISO 8583 card messages, moving to ISO 20022 card and acquiring messages |
| Merchant Settlement | ISO 20022 acquiring and settlement messages |
| Acceptance Point | ISO 8583 / ISO 20022 acceptor and terminal identifiers; ISO 18245 merchant category |
| Partner Merchant | ISO 18245 merchant category codes |
| Client Payment | ISO 20022 payments and statements (pain, camt) |
| Invoice | EN 16931 European e-invoice (Peppol BIS) |
| Legal Entity | ISO 17442 Legal Entity Identifier (LEI), beside the national tax identifier |
| Vehicle | ISO 3779 Vehicle Identification Number (VIN) |
| Telematics Device | rFMS for trucks; ISO 15143-3 for mixed fleets; ISO 20078 extended vehicle |
| Charging Site | OCPI Locations |
| Charge Point | OCPP 2.1 (IEC 63584-210) charging station |
| EVSE | OCPI EVSE, EVSE ID in the eMI3 format |
| Connector | OCPI Connector; IEC 62196 plug types |
| EVSE Status Change | OCPP 2.1 status notifications |
| Charging Session | OCPI Sessions and charge detail records (CDR); ISO 15118 vehicle-to-charger |
| Charge Token | OCPI Tokens |
| Roaming Agreement | OCPI roles and credentials |
| Roaming Settlement | OCPI charge detail records (CDR) |
| Toll Tag | EETS (Directive (EU) 2019/520); ISO 12855 toll data exchange |
| Basket Line | GS1 GTIN and GPC product codes |
| Offer | GS1 GTIN for the products on offer |
| Price Index | EN 16942 fuel labels, per product |
| Reference list | Standard |
| Country | ISO 3166-1 |
| Currency | ISO 4217 |
| Language | ISO 639-1 |
| Merchant category | ISO 18245 |
| Industry | ISIC Rev. 4; NACE Rev. 2 |
| Transaction type | ISO 8583 / ISO 20022 message and transaction types |
| Energy and fuel product | EN 16942 fuel labels |
| Unit of measure | UN/CEFACT Recommendation 20 |
| Connector standard | IEC 62196; OCPI connector types |
| Charge token type | OCPI token types |
| Charging role | OCPI roles (CPO, eMSP) |
| Energy tariffs, time-of-use prices, grid fees | OCPI Tariffs |
| CO₂ factors | ISO 14083; GHG Protocol |
| Toll network | EETS (Directive (EU) 2019/520) |
| Payment method | ISO 20022 payment method codes |
| Tax-identifier type | ISO 17442 LEI beside national types |
| Distance source | rFMS; ISO 15143-3 |
| Vehicle class, powertrain, emission class | UNECE vehicle categories; Euro emission classes |
| Invoice line type | EN 16931 |
| Product category | GS1 GPC |
| Telematics data type | rFMS; ISO 15143-3 |

## 4 · The 81 entities

*360 assets:* ● built on the entity · ○ reads it. *Business line:* Both (realised per business line, never merged) · B&E · Mobility · Group.

| Group | Entity | Class | Domain | Generic SoR type | Declared SoR | 360 assets | Business line | Industry standard |
|---|---|---|---|---|---|---|---|---|
| A | Legal Entity | master | D03 Enterprise Data & Referential | identity_registry | The Core360 registry, at Primary, from the role records and the register; no source system masters it | Client360 ● · Vehicle360 ○ · Merchant360 ● · Infrastructure360 ○ | Both | ISO 17442 Legal Entity Identifier (LEI), beside the national tax identifier |
| A | Place | master | D03 Enterprise Data & Referential | identity_registry | The Core360 registry, at Primary, from the sites, outlets and charging sites the sources deliver; no source system masters it | Client360 ○ · User360 ○ · Vehicle360 ○ · Merchant360 ● · Infrastructure360 ● | Both | — |
| A | Client | master | D11 Customer & Service | sales | Salesforce (the Account); identity decided in Core360 | Client360 ● · User360 ○ · Vehicle360 ○ · Infrastructure360 ○ | Both | — |
| A | Client Group | master | D11 Customer & Service | sales | Salesforce (Account hierarchy) | Client360 ● | Both | — |
| A | Client Unit | master | D11 Customer & Service | program_card_management | Paytech, the Core Issuing & Payments Platform; the CRM mirrors | Client360 ● · User360 ○ · Vehicle360 ○ · Infrastructure360 ○ | Both | — |
| A | Client Contact | master | D11 Customer & Service | sales | Salesforce | Client360 ● | Both | — |
| A | Beneficiary | master | D07 Cards, Programs & Users | beneficiary_management | The Benefits & Engagement platform; entitlement in Paytech | Client360 ○ · User360 ● | B&E | — |
| A | Driver | master | D07 Cards, Programs & Users | fleet_management | Mobility Platform | User360 ● · Vehicle360 ○ · Infrastructure360 ○ | Mobility | — |
| A | Prospect | master | D12 Marketing, Prospects & Leads | sales | Salesforce | Client360 ○ | Both | — |
| A | Partner Merchant | master | D06 Payments & Settlement | merchant_acquiring_settlement | Paytech | User360 ○ · Vehicle360 ○ · Merchant360 ● | Both | ISO 18245 merchant category codes |
| A | Acceptance Point | master | D06 Payments & Settlement | merchant_acquiring_settlement | Paytech | User360 ○ · Vehicle360 ○ · Merchant360 ● · Infrastructure360 ○ | Both | ISO 8583 / ISO 20022 acceptor and terminal identifiers; ISO 18245 merchant category |
| A | Distribution Partner | master | D11 Customer & Service | sales | Salesforce | Client360 ○ | Both | — |
| B | Solution | master | D03 Enterprise Data & Referential | product_catalogue | Product master | Client360 ○ · User360 ○ · Merchant360 ○ | Both | — |
| B | Opportunity | document | D11 Customer & Service | sales | Salesforce | Client360 ● | Both | — |
| B | Quote | document | D08 B2B Commerce & Contracts | sales | Salesforce | Client360 ○ | Both | — |
| B | Price List | reference | D08 B2B Commerce & Contracts | pricing_rating | Per instance: Zuora rating or the pricing engine; Salesforce price books in self-serve orgs — to confirm per BL | Client360 ○ · Merchant360 ○ | Both | — |
| B | Contract | document | D08 B2B Commerce & Contracts | contract_management | Salesforce | Client360 ● · Vehicle360 ○ · Merchant360 ○ | Both | — |
| B | Client Program | master | D07 Cards, Programs & Users | program_card_management | Paytech, the Core Issuing & Payments Platform; the rewards platform of one Engagement business unit (to confirm) | Client360 ● · User360 ● · Vehicle360 ○ | Both | — |
| B | Sales Order | document | D08 B2B Commerce & Contracts | order_capture | Salesforce | Client360 ● | Both | — |
| B | Final Order | document | D08 B2B Commerce & Contracts | order_management | Back-office OMS | Client360 ● | Both | — |
| B | Verification | document | D03 Enterprise Data & Referential | business_verification | The KYB provider — Creditsafe and/or Pappers, to confirm; the CRM shows the decision | Client360 ● · Merchant360 ○ | Both | — |
| B | Offer | document | D12 Marketing, Prospects & Leads | marketing | Marketing Cloud Next in the Home Org; Selligent or Braze per country | Client360 ○ · User360 ● · Merchant360 ○ | Both | GS1 GTIN for the products on offer |
| B | Roaming Agreement | document | D08 B2B Commerce & Contracts | contract_management | Salesforce (contract management) | Infrastructure360 ○ | Mobility | OCPI roles and credentials |
| C | Card | master | D07 Cards, Programs & Users | program_card_management | Paytech | Client360 ○ · User360 ● · Vehicle360 ● | Both | — |
| C | Toll Tag | master | D07 Cards, Programs & Users | toll_services | the toll platform, to confirm per country | Vehicle360 ● | Mobility | EETS (Directive (EU) 2019/520); ISO 12855 toll data exchange |
| C | Charge Token | master | D07 Cards, Programs & Users | ev_charging | Spirii, to confirm | User360 ○ · Vehicle360 ○ · Infrastructure360 ● | Mobility | OCPI Tokens |
| C | Transaction | event | D06 Payments & Settlement | transaction_processing | Paytech; the rewards platform of one Engagement business unit (to confirm) | Client360 ● · User360 ● · Vehicle360 ● · Merchant360 ● · Infrastructure360 ○ | Both | ISO 8583 card messages, moving to ISO 20022 card and acquiring messages |
| C | Merchant Settlement | event | D06 Payments & Settlement | merchant_acquiring_settlement | Paytech | Merchant360 ● | Both | ISO 20022 acquiring and settlement messages |
| C | Invoice | document | D10 Finance & Invoicing | invoicing_receivables | Oracle Finance | Client360 ● · Vehicle360 ○ · Infrastructure360 ○ | Both | EN 16931 European e-invoice (Peppol BIS) |
| C | Client Payment | event | D10 Finance & Invoicing | invoicing_receivables | Oracle Finance | Client360 ● | Both | ISO 20022 payments and statements (pain, camt) |
| C | Billing Account | master | D09 Billing & Subscription | billing_subscription | Zuora; Salesforce in simpler cases | Client360 ● | Both | — |
| C | Subscription | document | D09 Billing & Subscription | billing_subscription | Zuora; Salesforce in simpler cases | Client360 ● | Both | — |
| C | Balance Snapshot | event | D07 Cards, Programs & Users | program_card_management | Paytech, the Core Issuing & Payments Platform | User360 ● · Client360 ○ | Both | — |
| C | Basket Line | event | D06 Payments & Settlement | merchant_acquiring_settlement | The partner merchant's receipt data, under a merchant data contract | User360 ● · Merchant360 ○ | B&E | GS1 GTIN and GPC product codes |
| C | Cost Allocation | document | D10 Finance & Invoicing | general_ledger | Oracle Finance | Client360 ● · Infrastructure360 ○ | Both | — |
| C | Accounting Entry | event | D10 Finance & Invoicing | general_ledger | Oracle Finance | Client360 ○ | Both | — |
| C | Site Owner Payout | document | D10 Finance & Invoicing | ev_charging | Spirii, to confirm | Infrastructure360 ● | Mobility | — |
| C | Energy Supply Invoice | document | D10 Finance & Invoicing | general_ledger | Oracle Finance (supplier invoices) | Infrastructure360 ● | Mobility | — |
| C | Roaming Settlement | document | D06 Payments & Settlement | ev_charging | Spirii | Infrastructure360 ● | Mobility | OCPI charge detail records (CDR) |
| D | Vehicle | master | D13 Fleet & Telematics | fleet_management | Mobility Platform | Client360 ○ · Vehicle360 ● · Infrastructure360 ○ | Mobility | ISO 3779 Vehicle Identification Number (VIN) |
| D | Telematics Device | master | D13 Fleet & Telematics | telematics | Fleetlink, Edenred's telematics programme, through the Mobility Platform | Vehicle360 ● | Mobility | rFMS for trucks; ISO 15143-3 for mixed fleets; ISO 20078 extended vehicle |
| D | Charging Site | master | D13 Fleet & Telematics | ev_charging | Spirii | Vehicle360 ○ · Infrastructure360 ● | Mobility | OCPI Locations |
| D | Charge Point | master | D13 Fleet & Telematics | ev_charging | Spirii | Vehicle360 ○ · Infrastructure360 ● | Mobility | OCPP 2.1 (IEC 63584-210) charging station |
| D | EVSE | master | D13 Fleet & Telematics | ev_charging | Spirii | Vehicle360 ○ · Infrastructure360 ● | Mobility | OCPI EVSE, EVSE ID in the eMI3 format |
| D | Connector | master | D13 Fleet & Telematics | ev_charging | Spirii | Vehicle360 ○ · Infrastructure360 ● | Mobility | OCPI Connector; IEC 62196 plug types |
| D | Charging Session | event | D13 Fleet & Telematics | ev_charging | Spirii | User360 ○ · Vehicle360 ● · Infrastructure360 ● | Mobility | OCPI Sessions and charge detail records (CDR); ISO 15118 vehicle-to-charger |
| D | Maintenance Order | document | D13 Fleet & Telematics | fleet_management | Mobility platform | Vehicle360 ● | Mobility | — |
| D | Tyre Set | master | D13 Fleet & Telematics | fleet_management | Mobility platform | Vehicle360 ● | Mobility | — |
| D | Lease Contract | document | D13 Fleet & Telematics | fleet_management | Mobility platform | Vehicle360 ● | Mobility | — |
| D | Insurance Policy | document | D13 Fleet & Telematics | fleet_management | Mobility platform | Vehicle360 ● | Mobility | — |
| D | Vehicle Tax Record | document | D13 Fleet & Telematics | fleet_management | Mobility platform | Vehicle360 ● | Mobility | — |
| D | Inspection | document | D13 Fleet & Telematics | fleet_management | Mobility platform | Vehicle360 ● | Mobility | — |
| D | Fine | event | D13 Fleet & Telematics | fleet_management | Mobility platform | Vehicle360 ● | Mobility | — |
| D | EVSE Status Change | event | D13 Fleet & Telematics | ev_charging | Spirii | Infrastructure360 ● | Mobility | OCPP 2.1 status notifications |
| D | Home-Charging Reimbursement | document | D13 Fleet & Telematics | fleet_management | Mobility platform | Infrastructure360 ● · User360 ○ · Vehicle360 ○ | Mobility | — |
| D | Residual Value Reference | reference | D03 Enterprise Data & Referential | reference_data_register | The register, from a licensed valuation provider | Vehicle360 ● | Mobility | — |
| D | Price Index | reference | D03 Enterprise Data & Referential | reference_data_register | The register, from a licensed price provider | Vehicle360 ● | Mobility | EN 16942 fuel labels, per product |
| E | Call | event | D11 Customer & Service | contact_centre | Genesys, the standard; Zendesk in a few places | Client360 ○ · User360 ○ · Merchant360 ○ | Both | — |
| E | Conversation | event | D11 Customer & Service | conversations | Per instance: the Cloud-Native runtime for agent conversations; Salesforce messaging where no runtime runs — to confirm | Client360 ○ · User360 ○ · Merchant360 ○ | Both | — |
| E | Case | document | D11 Customer & Service | customer_service | Salesforce | Client360 ● · User360 ○ · Vehicle360 ○ · Merchant360 ○ | Both | — |
| E | Campaign | document | D12 Marketing, Prospects & Leads | marketing | Marketing Cloud Next in the Home Org; Selligent or Braze per country | Client360 ○ · Merchant360 ○ | Both | — |
| E | Consent | master | D12 Marketing, Prospects & Leads | consent | OneTrust, the standard; Didomi in a few places | Client360 ○ · User360 ○ | Both | — |
| E | Feedback | event | D11 Customer & Service | customer_feedback | Medallia | Client360 ○ · User360 ○ · Merchant360 ○ | Both | — |
| E | Digital Account | master | D02 Governance & Controls | customer_identity_access | The core products authentication service | Client360 ● · User360 ○ · Merchant360 ○ | Both | — |
| E | Sign-in | event | D02 Governance & Controls | customer_identity_access | The core products authentication service | Client360 ● · User360 ○ · Merchant360 ○ | Both | — |
| E | Engagement Activity | event | D11 Customer & Service | sales | Salesforce (the activity log: emails and meetings) | Client360 ○ · User360 ○ · Merchant360 ○ | Both | — |
| E | Activation Event | event | D12 Marketing, Prospects & Leads | marketing | Marketing Cloud Next in the Home Org; Selligent or Braze per country | Client360 ○ · User360 ● · Vehicle360 ○ · Merchant360 ○ | Both | — |
| E | Audience | document | D12 Marketing, Prospects & Leads | marketing | Marketing Cloud Next in the Home Org; Selligent or Braze per country — built from certified data | Client360 ○ · User360 ● · Vehicle360 ○ · Merchant360 ○ | Both | — |
| E | Recommendation | event | D03 Enterprise Data & Referential | recommendation_log | Core360, where models and agents record what they recommend | Client360 ○ · User360 ○ · Vehicle360 ○ · Merchant360 ○ · Infrastructure360 ○ | Both | — |
| E | Signal | event | D03 Enterprise Data & Referential | signal_register | Core360, from the sources, providers and models that report changes | Client360 ○ · User360 ○ · Vehicle360 ○ · Merchant360 ○ · Infrastructure360 ○ | Both | — |
| E | Product Event | event | D11 Customer & Service | product_analytics | Per portal: Mixpanel, the reference (Smarter, Summit…); Piano where a portal does not run Mixpanel — to confirm per portal | Client360 ● · User360 ○ · Merchant360 ○ · Infrastructure360 ○ | Both | — |
| F | Metric Definition | reference | D03 Enterprise Data & Referential | metric_semantic_catalogue | Unity Catalog + Atlan | Client360 ○ · User360 ○ · Vehicle360 ○ · Merchant360 ○ · Infrastructure360 ○ | Group | — |
| F | Knowledge Article | document | D01 Knowledge & Content | knowledge_documents | Confluence & SharePoint | — | Group | — |
| F | Document | document | D04 Collaboration & Productivity | knowledge_documents | Microsoft 365 | — | Group | — |
| F | GL Account | reference | D10 Finance & Invoicing | general_ledger | Oracle Finance | — | Group | — |
| F | Edenred Company | master | D10 Finance & Invoicing | general_ledger | Oracle Finance (entity management) | Client360 ○ · Merchant360 ○ | Group | — |
| F | Business Unit | reference | D03 Enterprise Data & Referential | general_ledger | The group's management structure — to confirm | Client360 ○ · User360 ○ · Vehicle360 ○ · Merchant360 ○ · Infrastructure360 ○ | Group | — |
| F | Work Item | document | D05 Work & Service Management | work_it_service_management | Jira | — | Group | — |
| F | Incident | document | D05 Work & Service Management | work_it_service_management | Jira (service management) | — | Group | — |
| F | Problem | document | D05 Work & Service Management | work_it_service_management | Jira (service management) | — | Group | — |
| F | Change | document | D05 Work & Service Management | work_it_service_management | Jira (service management) | — | Group | — |

### Key fields and relations — what each entity's contract carries

Field names are canonical; the source's own field names live only in the bindings. *Reference list* names a list of the Edenred Reference Framework (section 10); *local list* marks codes that no group list covers yet — candidates to govern.

#### Legal Entity

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `legal_entity_id` | Edenred identifier, per country | id, key |  |  |
| `tax_id / tax_id_type` | The anchor — the company's national tax identifier | text, validated | PII if sole trader | Tax-identifier type |
| `legal_name` | Dated | text |  |  |
| `country` | Scope | code |  | Country |
| `legal_status` | From the register | picklist |  | Legal status |
| `roles` | Client · Prospect · Partner Merchant · Distribution Partner · Supplier · Edenred Company | multi-value |  | Party role |
| `identity_grade` | A · B · C · D | picklist |  | Identity grade |
| `industry` | Industry class, from the register | code |  | Industry |
| `registered_address` | Registered office, resolved to a Place | ref |  |  |
| `verification_status` | Unverified · Pending · Verified · Rejected · Suspended, from the latest business verification | picklist |  | Verification status |

*Relations:* `registered_address` → Place (located at, decided at Primary)

#### Place

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `place_id` | Edenred identifier, per country | id, key |  |  |
| `address` | Normalised address | text |  |  |
| `geocode` | Latitude and longitude | geo |  |  |
| `country` | Scope | code |  | Country |
| `place_types` | Client site · acceptance point · charging site · outside point of interaction | multi-value |  | Place type |
| `status` | Active · closed | picklist |  | Entity status |

#### Client

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `client_id` | Edenred identifier, decided in Core360; it survives changes in the CRM | uuid, key |  |  |
| `legal_entity_ref` | The Legal Entity it is a role of (role bridge, dated) | ref, required |  |  |
| `legal_name` | Registered name | text, required |  |  |
| `country / bl` | Scope keys (one country + one BL) | code, required |  | Country · Business line |
| `segment` | SME · Middle Market · Key Account — computed in EDP 360 from its rule card; the CRM holds a copy | picklist, derived |  | Segment |
| `size_tier` | Micro · Small · Medium · Large | picklist |  | Size tier |
| `sector` | Private · Public | picklist |  | Sector |
| `status` | Relationship status: onboarding · live · suspended · terminated | lifecycle |  | Entity status |
| `employee_count` | Company headcount, declared or from the register | number |  |  |
| `client_since` | First contract date | date |  |  |
| `primary_contact` | Main contact ref | ref | (PII via Contact) |  |
| `client_group` | Its group, if any (dated) | ref |  |  |
| `labour_agreements` | Collective labour agreements it belongs to (joint committees, where the country has them) | multi-select |  | Collective labour agreement |

*Relations:* `primary_contact` → Client Contact · `client_group` → Client Group · `legal_entity_ref` → Legal Entity (role of, decided at Primary)

#### Client Group

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `group_id` | Identifier | id, key |  |  |
| `name` | Group name | text |  |  |
| `parent_group` | Higher group, if any | self ref |  |  |
| `key_account` | Managed as a key account | flag |  |  |
| `owner` | Group account owner (an employee identifier) | identifier |  |  |

*Relations:* `parent_group` → Client Group

#### Client Unit

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `unit_id` | Identifier | id, key |  |  |
| `client` | The Client it belongs to | ref |  |  |
| `type` | Site · department · cost centre | picklist |  | Unit type |
| `name` | Unit name | text |  |  |
| `address` | For sites and depots | address |  |  |
| `parent_unit` | Unit above it | self ref |  |  |
| `establishment_tax_id` | Establishment tax number where one exists | text, validated |  |  |

*Relations:* `client` → Client · `parent_unit` → Client Unit · Place (located at, decided at Primary)

#### Client Contact

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `client_contact_id` | Record id | id, key |  |  |
| `client_ref` | The Client — or the Prospect — the person acts for | ref, required |  |  |
| `first_name / last_name` | Person name | text | PII |  |
| `email` | Work email | email, unique-ish | PII |  |
| `phone / mobile_phone` | Phone numbers | phone | PII |  |
| `job_title` | Job title | text |  |  |
| `contact_role` | Owner · Fleet manager · Finance · Driver · Other (program admin in B&E) | picklist |  | Contact role and authority level |
| `preferred_language` | Comms language | picklist |  | Language |
| `contact_validation` | Unverified → Channel verified (one-time code) → Identity verified (with method, date) | picklist |  | Contact validation |
| `email_opt_out` | Marketing opt-out | boolean | PII (preference) |  |
| `authority_level` | Explorer · Authorised · Legal representative — only for a validated contact, with evidence (with method, date) | picklist |  | Contact role and authority level |
| `owner_ref` | Owning rep (an employee identifier) | identifier |  |  |

*Relations:* `client_ref` → Client · `client_ref` → Prospect

#### Beneficiary

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `beneficiary_id` | Core identifier | uuid, key |  |  |
| `full_name` | Person | text | PII |  |
| `national_id` | CPF etc. | text, validated | PII — sensitive |  |
| `email / phone` | Reachability (app invites) | contact points | PII |  |
| `employer_client` | Client ref | ref |  |  |
| `client_program` | Client Program enrolment | ref |  |  |
| `entitlement_amount` | Monthly load | currency |  |  |
| `card_ref` | Tokenised card link | token | PII-adjacent |  |
| `status` | enrolled → active → suspended → off-boarded | lifecycle |  | Entity status |
| `country / bl` | Scope (B&E) | code |  | Country · Business line |
| `consent` | LGPD consent state | consent record | PII (consent) |  |

*Relations:* `employer_client` → Client · `client_program` → Client Program · `card_ref` → Card

#### Driver

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `driver_id` | Identifier | uuid, key |  |  |
| `full_name` | Person | text | PII |  |
| `license_number` | Driving licence | text | PII — sensitive |  |
| `employer_client` | Fleet client | ref |  |  |
| `vehicle_assignment` | Current vehicle(s) | ref |  |  |
| `card_ref` | Fuel/fleet card token | token | PII-adjacent |  |
| `status` | active / suspended / off-boarded | lifecycle |  | Entity status |
| `telematics_consent` | Consent for vehicle data linkage | consent | PII (consent) |  |
| `country` | Scope (Mobility) | code |  | Country |

*Relations:* `employer_client` → Client · `vehicle_assignment` → Vehicle · `card_ref` → Card

#### Prospect

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `prospect_id` | Record id | id, key |  |  |
| `company_name` | Prospect company name | text, required |  |  |
| `legal_entity_ref` | The Legal Entity it is a role of, once resolved (role bridge, dated) | ref |  |  |
| `tax_id / tax_id_type` | Company tax identifier when known — used to resolve its Legal Entity | text, validated | PII if sole trader | Tax-identifier type |
| `lead_contact` | The person we are in touch with — a Client Contact record | ref | (PII via Contact) |  |
| `source_channel` | Channel (WhatsApp, web, campaign) | picklist |  | Interaction channel |
| `status` | open → working → qualified → converted | lifecycle |  | Entity status |
| `employee_count` | Declared size | number |  |  |
| `solution_interest` | Meal/food/multi/fleet… | multipicklist |  | Solution family |
| `score` | Composite lead score | number, shadow |  |  |
| `converted_client_ref / converted_opportunity_ref` | Conversion refs | ref |  |  |
| `propensity_score + grade` | Model score 0–100 and band A–D (behavioural and fit components), computed in marketing | number, computed |  |  |

*Relations:* `lead_contact` → Client Contact · `converted_client_ref / converted_opportunity_ref` → Client · `converted_client_ref / converted_opportunity_ref` → Opportunity · `legal_entity_ref` → Legal Entity (role of, decided at Primary)

#### Partner Merchant

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `merchant_id` | Network identifier | id, key |  |  |
| `legal_name` | Registered name | text |  |  |
| `tax_id` | CNPJ | text | PII if sole trader | Tax-identifier type |
| `acceptance_products` | Which Edenred products accepted | multipick |  | Solution family |
| `network_status` | active / suspended | lifecycle |  | Entity status |
| `address` | Location(s) | address |  |  |
| `settlement_account` | Payout bank ref | masked | business-sensitive · kept only in the Core Issuing & Payments Platform |  |
| `acceptance_points` | Its outlets, each an Acceptance Point | refs |  |  |

*Relations:* Legal Entity (role of, decided at Primary)

#### Acceptance Point

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `acceptance_point_id` | Edenred identifier | id, key |  |  |
| `partner_merchant` | The merchant it belongs to | ref |  |  |
| `acceptor_key` | The acceptor identifier in payment messages | External Reference `acceptor_ref` |  |  |
| `terminal_keys` | Terminal identifiers, each with valid from and to | External References `terminal_ref` |  |  |
| `mcc` | Category code (ISO 18245) | code |  | Merchant category |
| `address` | Location, resolved to a Place | address |  |  |
| `status` | Opened · active · suspended · closed | lifecycle |  | Entity status |

*Relations:* `partner_merchant` → Partner Merchant · Place (located at, decided at Primary)

#### Distribution Partner

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `partner_id` | Identifier | id, key |  |  |
| `legal_name` | Registered name | text |  |  |
| `tax_id` | Tax identifier | text | PII if sole trader | Tax-identifier type |
| `partner_type` | Reseller · broker · referral partner | picklist |  | Partner type |
| `promo_codes` | Referral or promotion codes | ref (Campaign) |  |  |

*Relations:* `promo_codes` → Campaign · Legal Entity (role of, decided at Primary)

#### Solution

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `solution_id` | Product master ID | id, key |  |  |
| `name` | Commercial name | text |  |  |
| `family` | Meal · food · gift · fuel · toll · charging · SaaS… | picklist |  | Solution family |
| `business_line` | Benefits & Engagement · Mobility · Complementary Solutions | picklist |  | Business line |
| `fulfilment_type` | Card · digital · tag · service | picklist |  | Fulfilment type |
| `pricing_model` | Commission · fee · subscription | picklist |  | Price type |

#### Opportunity

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `opportunity_id` | Record id | id, key |  |  |
| `client_ref` | Client | ref, required |  |  |
| `name` | Deal name | text |  |  |
| `stage` | Pipeline stage | picklist, required |  | Opportunity stage |
| `amount` | Expected value | currency |  |  |
| `close_date` | Expected close | date, required |  |  |
| `record_type / bl` | Benefits vs Mobility deal | picklist |  | Business line |
| `probability` | Win likelihood | %; stage-driven |  |  |
| `campaign_ref` | Source campaign | ref |  |  |
| `solution_family` | Product scope | picklist |  | Solution family |
| `reason_code` | If lost | picklist |  | Reason codes |
| `owner_ref` | Rep (an employee identifier) | identifier |  |  |

*Relations:* `client_ref` → Client · `campaign_ref` → Campaign

#### Quote

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `quote_id / quote_number` | Identifiers | id, key |  |  |
| `opportunity_ref` | Parent deal | ref, required |  |  |
| `status` | draft → presented → accepted/expired | lifecycle |  | Entity status |
| `total_price` | Quoted monthly value | currency |  |  |
| `discount` | Applied discount | %; guardrailed |  |  |
| `expiration_date` | Validity (e.g. 7 days) | date |  |  |
| `pricing_source` | Trace to pricing engine call | external ref |  |  |
| `margin_impact` | Guardrail metric | computed |  |  |
| `approval_status` | Approval state — a person approves | picklist |  | Approval status |
| `line_items` | Products, quantities, unit fees | related list |  |  |

*Relations:* `opportunity_ref` → Opportunity

#### Price List

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `price_list_id` | Identifier | id, key |  |  |
| `solution` | The Solution priced | ref |  |  |
| `country / bl` | Scope | code |  | Country · Business line |
| `segment` | SME · Middle Market · Key Account | picklist |  | Segment |
| `currency` | ISO 4217 | code |  | Currency |
| `price_type` | Fee · commission · subscription rate | picklist |  | Price type |
| `amount_or_rate` | The price | currency or % |  |  |
| `valid_from / valid_to` | Validity | date |  |  |
| `approval_status` | draft · approved | lifecycle |  | Approval status |

*Relations:* `solution` → Solution

#### Contract

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `contract_id / contract_number` | Identifiers | id, key |  |  |
| `client_ref` | Client | ref, required |  |  |
| `status` | draft → in approval → activated → terminated | lifecycle |  | Entity status |
| `start_date / contract_term` | Effectivity | date + months |  |  |
| `signed_date / signer` | Execution evidence | date + contact ref | PII (signer) |  |
| `e_sign_envelope` | Envelope/audit ref | external id |  |  |
| `compliance_check` | KYC/compliance verification state | checklist |  |  |
| `auto_renew` | Renewal flag | boolean |  |  |
| `terms_version` | Contract template version | version |  |  |
| `related_order / client_program` | Downstream refs | ref |  |  |

*Relations:* `client_ref` → Client · `signed_date / signer` → Client Contact · `related_order / client_program` → Sales Order · `related_order / client_program` → Client Program

#### Client Program

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `client_program_id` | Identifier | uuid, key |  |  |
| `client` | Owning client | ref |  |  |
| `bl_product` | Meal / food / multi / fleet… | picklist |  | Program type |
| `funding_model` | Prepaid / postpaid | picklist |  | Funding model |
| `load_cycle` | Monthly load rhythm | schedule |  |  |
| `status` | setup → live → suspended → closed | lifecycle |  | Entity status |
| `start_date` | Go-live | date |  |  |
| `beneficiary_count` | Funded population | number, derived |  |  |
| `country` | Scope | code |  | Country |

*Relations:* `client` → Client · `bl_product` → Solution

#### Sales Order

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `sales_order_id / order_number` | Identifiers | id, key |  |  |
| `client_ref / contract_ref` | Parents | ref |  |  |
| `type` | first / recurring / adjustment | picklist |  | Order type |
| `status` | draft → submitted → activated | lifecycle |  | Entity status |
| `effective_date` | Load/valid date | date |  |  |
| `total_amount` | Order value | currency |  |  |
| `final_order_ref` | The Final Order's ID in the back-office OMS | external id |  |  |
| `payment_status` | From the payment provider | picklist, read-only |  | Entity status |
| `beneficiary_count` | Funded population this order | number |  |  |
| `currency` | Currency | picklist |  | Currency |

*Relations:* `client_ref / contract_ref` → Client · `client_ref / contract_ref` → Contract

#### Final Order

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `backoffice_order_id` | Identifier in the OMS | id, key |  |  |
| `sales_order_ref` | The Sales Order it executes | ref |  |  |
| `client` | Client | ref |  |  |
| `items` | Products, quantities, loads or credentials | lines |  |  |
| `fulfilment_status` | received / in fulfilment / fulfilled / cancelled | lifecycle |  | Entity status |
| `invoice_ref` | The Invoice raised for it | ref |  |  |

*Relations:* `sales_order_ref` → Sales Order · `client` → Client · `invoice_ref` → Invoice

#### Verification

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `verification_id` | Identifier | id, key |  |  |
| `subject` | The Client or Partner Merchant | ref |  |  |
| `level` | Light · full | picklist |  | Verification level |
| `decision` | Verified · rejected · pending · suspended | lifecycle |  | Verification status |
| `decided_by` | Agent · person (by exception) | picklist |  | Handled by |
| `decided_at` | Decision date | date |  |  |

*Relations:* `subject` → Client · `subject` → Partner Merchant

#### Offer

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `offer_id` | Identifier | id, key |  |  |
| `sponsor` | The brand or Partner Merchant that pays | ref |  |  |
| `audience_ref` | The Audience it is shown to | ref |  |  |
| `start_date / end_date` | Validity | date |  |  |
| `budget` | Budget and currency | number, currency |  |  |
| `terms` | What the user gets | text |  |  |
| `status` | Draft · live · ended | lifecycle |  | Entity status |

*Relations:* `sponsor` → Partner Merchant · `sponsor` → Legal Entity · `audience_ref` → Audience

#### Roaming Agreement

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `roaming_agreement_id` | Identifier | id, key |  |  |
| `partner` | The partner's Legal Entity | ref |  |  |
| `direction` | Our drivers on their network · their drivers on ours · both | picklist |  | Roaming direction |
| `data_rights` | What each party may use from the other's charges | text |  |  |
| `start_date / end_date` | Validity | date |  |  |
| `status` | Draft · active · ended | lifecycle |  | Entity status |

*Relations:* `partner` → Legal Entity

#### Card

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `card_id` | Token (never PAN in platform) | token, key | PII-adjacent |  |
| `pan_masked` | Last-4 display | masked | PII (PCI) · kept only in the Core Issuing & Payments Platform |  |
| `holder_ref` | Beneficiary/Driver | ref | (PII via holder) |  |
| `client_program` | Client Program link | ref |  |  |
| `status` | issued → active → blocked → cancelled | lifecycle |  | Instrument status |
| `block_reason` | e.g. 3 PIN errors | code |  | Reason codes |
| `issue_date / expiry` | Dates | date | expiry is PCI-adjacent |  |
| `wallet_provisioned` | Mobile wallet | boolean |  |  |
| `shipping_status` | Physical delivery | status |  | local list — keep local |

*Relations:* `holder_ref` → Beneficiary · `holder_ref` → Driver · `client_program` → Client Program

#### Toll Tag

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `tag_id` | Tag identifier | id, key |  |  |
| `vehicle` | Vehicle it is bound to (dated) | ref |  |  |
| `network` | Toll network or interoperable service | picklist |  | Toll network |
| `status` | issued · active · blocked · returned | lifecycle |  | Instrument status |

*Relations:* `vehicle` → Vehicle

#### Charge Token

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `token_uid` | Token identifier | id, key | PII-adjacent |  |
| `type` | RFID · app | picklist |  | Charge token type |
| `holder` | Driver, vehicle or employee | ref | (PII via holder) |  |
| `status` | issued · active · blocked | lifecycle |  | Instrument status |

*Relations:* `holder` → Driver · `holder` → Vehicle

#### Transaction

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `transaction_id` | Identifier | uuid, key |  |  |
| `timestamp` | Event time | ts, required |  |  |
| `amount / currency` | Value | currency |  |  |
| `card_ref` | Tokenised card | token | PII-adjacent |  |
| `merchant_id / mcc` | Where | ref + code |  | Merchant category |
| `client_program` | Under which program | ref |  |  |
| `status` | authorised → cleared → settled → reversed | lifecycle |  | Entity status |
| `auth_code` | Authorisation trace from the payment network | text |  |  |
| `settlement_ref` | Clearing link | ref |  |  |
| `type` | load · purchase · redemption · fill-up · toll passage · charging payment · reversal | picklist, required |  | Transaction type |
| `channel` | POS / online / app | picklist |  | Payment channel |

*Relations:* `card_ref` → Card · `merchant_id / mcc` → Acceptance Point · `client_program` → Client Program · `settlement_ref` → Merchant Settlement

#### Merchant Settlement

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `settlement_id` | Identifier | uuid, key |  |  |
| `merchant` | Payee | ref |  |  |
| `period` | Settlement window | date range |  |  |
| `gross_amount / fees / net_amount` | Money movement | currency |  |  |
| `currency` | Currency | code |  | Currency |
| `status` | calculated → paid → reconciled | lifecycle |  | Entity status |
| `payout_date` | Value date | date |  |  |
| `payout_ref` | Bank or payment trace | identifier | business-sensitive |  |
| `reconciliation_ref` | Ledger link | identifier |  |  |

*Relations:* `merchant` → Partner Merchant

#### Invoice

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `invoice_id / number` | Identifiers | id, key |  |  |
| `client / billing_account` | Who | ref |  |  |
| `period` | Billing period | date range |  |  |
| `line_type` | Face value · commission · fee, per invoice line | picklist |  | Invoice line type |
| `amount / tax / total` | Money | currency |  |  |
| `currency` | Currency | code |  | Currency |
| `due_date` | Payment due | date |  |  |
| `status` | issued → paid → overdue → disputed | lifecycle |  | Entity status |
| `payment_ref` | Settlement link | identifier |  |  |
| `dunning_stage` | Collections state | picklist |  | Collections stage |
| `pdf_uri` | Document pointer | uri |  |  |

*Relations:* `client / billing_account` → Client · `client / billing_account` → Billing Account

#### Client Payment

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `payment_id` | Identifier | uuid, key |  |  |
| `invoice_ref / order_ref` | What it pays | ref |  |  |
| `method` | instant transfer / card / transfer / direct debit | picklist |  | Payment method |
| `amount / currency` | Money | currency |  |  |
| `payer_ref` | Paying party | ref | PII if individual |  |
| `date` | Value date | date |  |  |
| `status` | initiated → confirmed → reconciled → failed | lifecycle |  | Entity status |
| `bank_trace` | Payment rail reference | identifier | business-sensitive |  |
| `reconciliation_ref` | Ledger match | identifier |  |  |

*Relations:* `invoice_ref / order_ref` → Invoice · `invoice_ref / order_ref` → Sales Order · `payer_ref` → Client

#### Billing Account

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `billing_account_id / number` | Identifiers | id, key |  |  |
| `client` | Parent client | ref |  |  |
| `currency` | Billing currency | code |  | Currency |
| `payment_terms` | Net-30 etc. | picklist |  | Payment terms |
| `payment_method` | Stored method (masked) | masked ref | PII/financial — masked, SoR Zuora |  |
| `balance` | Outstanding | currency |  |  |
| `bill_cycle_day` | Invoicing rhythm | number |  |  |
| `status` | active / on hold / closed | lifecycle |  | Entity status |
| `collections_status` | Dunning state | picklist |  | Collections stage |

*Relations:* `client` → Client

#### Subscription

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `subscription_id / number` | Identifiers | id, key |  |  |
| `billing_account` | Parent | ref |  |  |
| `status` | active → suspended → cancelled | lifecycle |  | Entity status |
| `term` | Evergreen / termed | picklist |  | Term type |
| `start_date / end_date` | Effectivity | date |  |  |
| `mrr` | Monthly recurring revenue | currency, computed |  |  |
| `rate_plans` | Product composition | related |  |  |
| `auto_renew` | Renewal flag | boolean |  |  |
| `pending_amendment` | Change in progress (for example two more employees) | identifier |  |  |

*Relations:* `billing_account` → Billing Account

#### Balance Snapshot

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `snapshot_id` | Identifier | id, key |  |  |
| `card_ref` | The Card | ref |  |  |
| `client_program` | The Client Program | ref |  |  |
| `balance / currency` | Balance left | number, currency |  |  |
| `taken_at` | Time of the snapshot | ts |  |  |

*Relations:* `card_ref` → Card · `client_program` → Client Program

#### Basket Line

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `basket_line_id` | Identifier | id, key |  |  |
| `transaction_ref` | The Transaction | ref |  |  |
| `product_category` | Product category | picklist |  | Product category |
| `quantity` | Quantity | number |  |  |
| `amount / currency` | Amount | number, currency |  |  |

*Relations:* `transaction_ref` → Transaction

#### Cost Allocation

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `allocation_id` | Identifier | id, key |  |  |
| `period` | Period | date |  |  |
| `cost_type` | Service · fees · funding · energy | picklist |  | Cost type |
| `amount / currency` | Amount | number, currency |  |  |
| `client` | The Client it is allocated to | ref |  |  |
| `solution` | The Solution | ref |  |  |
| `charging_site` | The Charging Site, for energy | ref |  |  |
| `allocation_rule` | The rule card used, and its version | text |  |  |

*Relations:* `client` → Client · `solution` → Solution · `charging_site` → Charging Site

#### Accounting Entry

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `entry_id` | Identifier | id, key |  |  |
| `company` | The Edenred Company | ref |  |  |
| `gl_account` | The GL Account | ref |  |  |
| `period / posted_at` | Period and posting date | date |  |  |
| `amount / currency` | Amount | number, currency |  |  |
| `client` | The Client, where the ledger carries it | ref |  |  |
| `solution` | The Solution, where the ledger carries it | ref |  |  |

*Relations:* `company` → Edenred Company · `gl_account` → GL Account · `client` → Client · `solution` → Solution

#### Site Owner Payout

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `payout_id` | Identifier | id, key |  |  |
| `charging_site` | The Charging Site | ref |  |  |
| `owner` | The site owner (a Client) | ref |  |  |
| `period` | Period | date |  |  |
| `amount / currency` | Amount | number, currency |  |  |
| `status` | Calculated · approved · paid | lifecycle |  | Entity status |

*Relations:* `charging_site` → Charging Site · `owner` → Client

#### Energy Supply Invoice

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `supplier_invoice_id` | Identifier | id, key |  |  |
| `supplier` | The energy supplier (a Legal Entity) | ref |  |  |
| `charging_site` | The Charging Site | ref |  |  |
| `period` | Period | date |  |  |
| `energy_kwh` | Energy billed | number |  |  |
| `amount / currency` | Amount | number, currency |  |  |

*Relations:* `supplier` → Legal Entity · `charging_site` → Charging Site

#### Roaming Settlement

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `roaming_settlement_id` | Identifier | id, key |  |  |
| `agreement` | The Roaming Agreement | ref |  |  |
| `period` | Period | date |  |  |
| `direction` | We pay · we are paid | picklist |  | Roaming direction |
| `amount / currency` | Amount | number, currency |  |  |
| `status` | Calculated · agreed · paid | lifecycle |  | Entity status |

*Relations:* `agreement` → Roaming Agreement

#### Vehicle

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `vehicle_id` | Identifier | uuid, key |  |  |
| `plate` | Registration plate | text | quasi-PII (identifies driver in small fleets) |  |
| `vin` | Chassis number | text, unique |  |  |
| `make_model_year` | Description | text |  |  |
| `fleet_client` | Owning client | ref |  |  |
| `driver_assignment` | Current driver | ref | (PII via Driver) |  |
| `fuel_type` | Fuel/energy | picklist |  | Energy and fuel product |
| `vehicle_class / powertrain / emission_class` | National classes beneath a group level | picklist |  | Vehicle class, powertrain, emission class |
| `odometer_source` | Telematics vs declared | picklist |  | Distance source |
| `status` | active / maintenance / retired | lifecycle |  | Entity status |

*Relations:* `fleet_client` → Client · `driver_assignment` → Driver

#### Telematics Device

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `device_id` | Device identifier | id, key |  |  |
| `provider` | Telematics provider (the source product of the run) | text |  |  |
| `vehicle` | Vehicle (dated) | ref |  |  |
| `data_reported` | Odometer · trips · location · faults | multi-select | location is quasi-PII | Telematics data type |

*Relations:* `vehicle` → Vehicle

#### Charging Site

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `site_id` | Identifier | id, key |  |  |
| `address / geo` | Location | address |  |  |
| `owner` | Site owner (Client) | ref |  |  |
| `access` | Public · private · fleet only | picklist |  | Charging access |

*Relations:* `owner` → Client · Place (located at, decided at Primary)

#### Charge Point

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `charge_point_id` | Edenred identifier | id, key |  |  |
| `platform_identity` | Identity at the platform | text |  |  |
| `serial / model / firmware` | Hardware | text |  |  |
| `site` | Charging Site (dated) | ref |  |  |

*Relations:* `site` → Charging Site

#### EVSE

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `evse_id` | Published EVSE ID | id, key |  |  |
| `charge_point` | Charge Point | ref |  |  |
| `status` | available · charging · faulted · offline | lifecycle |  | Entity status |

*Relations:* `charge_point` → Charge Point

#### Connector

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `connector_no` | Number on the EVSE | id, key |  |  |
| `standard` | CCS · Type 2 · CHAdeMO | picklist |  | Connector standard |
| `max_power` | kW | number |  |  |

*Relations:* EVSE

#### Charging Session

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `session_id` | Identifier | id, key |  |  |
| `evse / connector` | Where | ref |  |  |
| `token` | Charge Token | ref | PII-adjacent |  |
| `energy_kwh / cost` | Energy and money | number, currency |  |  |
| `role` | Operator · service provider · home | picklist | home sessions are personal data, read with a recorded reason | Charging role |

*Relations:* `evse / connector` → EVSE · `evse / connector` → Connector · `token` → Charge Token

#### Maintenance Order

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `maintenance_order_id` | Identifier | id, key |  |  |
| `vehicle` | The Vehicle | ref |  |  |
| `maintenance_type` | Service · repair · tyres · bodywork | picklist |  | Maintenance type |
| `workshop` | The workshop (an Acceptance Point) | ref |  |  |
| `done_at` | Date | date |  |  |
| `amount / currency` | Amount | number, currency |  |  |
| `downtime_days` | Days off the road | number |  |  |

*Relations:* `vehicle` → Vehicle · `workshop` → Acceptance Point

#### Tyre Set

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `tyre_set_id` | Identifier | id, key |  |  |
| `vehicle` | The Vehicle (dated) | ref |  |  |
| `tyre_type` | Summer · winter · all-season | picklist |  | Tyre type |
| `fitted_at / removed_at` | Dates | date |  |  |
| `fitted_odometer` | Distance when fitted | number |  |  |

*Relations:* `vehicle` → Vehicle

#### Lease Contract

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `lease_id` | Identifier | id, key |  |  |
| `vehicle` | The Vehicle | ref |  |  |
| `lessor` | The lessor (a Legal Entity) | ref |  |  |
| `monthly_rent / currency` | Rent | number, currency |  |  |
| `start_date / end_date` | Term | date |  |  |
| `mileage_limit` | Contract mileage | number |  |  |

*Relations:* `vehicle` → Vehicle · `lessor` → Legal Entity

#### Insurance Policy

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `policy_id` | Identifier | id, key |  |  |
| `vehicle` | The Vehicle | ref |  |  |
| `insurer` | The insurer (a Legal Entity) | ref |  |  |
| `premium / currency` | Premium per year | number, currency |  |  |
| `start_date / end_date` | Dates | date |  |  |
| `claims` | Claims: date and amount | repeated |  |  |

*Relations:* `vehicle` → Vehicle · `insurer` → Legal Entity

#### Vehicle Tax Record

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `tax_record_id` | Identifier | id, key |  |  |
| `vehicle` | The Vehicle | ref |  |  |
| `tax_type` | Kind of tax or fee | picklist |  | Vehicle tax type |
| `amount / currency` | Amount | number, currency |  |  |
| `due_date` | Due date | date |  |  |
| `status` | Due · paid | lifecycle |  | Entity status |

*Relations:* `vehicle` → Vehicle

#### Inspection

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `inspection_id` | Identifier | id, key |  |  |
| `vehicle` | The Vehicle | ref |  |  |
| `inspection_type` | Kind of inspection | picklist |  | Inspection type |
| `due_date / done_at` | Dates | date |  |  |
| `result` | Passed · failed | picklist |  | Entity status |

*Relations:* `vehicle` → Vehicle

#### Fine

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `fine_id` | Identifier | id, key |  |  |
| `vehicle` | The Vehicle | ref |  |  |
| `offence_type` | Kind of offence | picklist |  | Offence type |
| `occurred_at` | Date | ts |  |  |
| `amount / currency` | Amount | number, currency |  |  |
| `driver` | The Driver it was assigned to | ref | PII |  |

*Relations:* `vehicle` → Vehicle · `driver` → Driver

#### EVSE Status Change

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `status_change_id` | Identifier | id, key |  |  |
| `evse` | The EVSE | ref |  |  |
| `status` | Available · charging · faulted · offline | lifecycle |  | Entity status |
| `changed_at` | Time | ts |  |  |

*Relations:* `evse` → EVSE

#### Home-Charging Reimbursement

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `reimbursement_id` | Identifier | id, key |  |  |
| `employer` | The employer (a Client) | ref |  |  |
| `charge_token` | The Charge Token | ref | PII-adjacent |  |
| `period` | Period | date |  |  |
| `energy_kwh` | Energy charged at home | number |  |  |
| `amount / currency` | Amount | number, currency |  |  |

*Relations:* `employer` → Client · `charge_token` → Charge Token

#### Residual Value Reference

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `make_model_year` | Make, model and year | text, key |  |  |
| `age_months / odometer_band` | Age and distance band | number |  |  |
| `residual_value / currency` | Expected resale value | number, currency |  |  |
| `valid_from / valid_to` | Validity | date |  |  |

#### Price Index

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `index_key` | Product, area and day | text, key |  |  |
| `energy_product` | Fuel or energy product | picklist |  | Energy and fuel product |
| `area` | Area | text |  |  |
| `price / currency` | Average price | number, currency |  |  |
| `valid_from / valid_to` | Validity | date |  |  |

#### Call

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `call_id` | Identifier | id, key |  |  |
| `direction` | Inbound · outbound | picklist |  | Interaction direction |
| `purpose` | Commercial or care, with its detail | picklist |  | Interaction purpose |
| `party` | Client Contact (of a Client or a Prospect) or user | ref | PII |  |
| `start / end` | Timing | ts |  |  |
| `handled_by` | Agent · digital flow · person | picklist |  | Handled by |
| `team` | Service · sales — the team that handled it | picklist |  | Team |
| `outcome` | Resolved · escalated · converted | picklist |  | Interaction outcome |

*Relations:* `party` → Client Contact

#### Conversation

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `conversation_id` | Identifier | id, key |  |  |
| `channel` | WhatsApp · chat · email | picklist |  | Interaction channel |
| `direction` | Inbound · outbound | picklist |  | Interaction direction |
| `purpose` | Commercial or care, with its detail | picklist |  | Interaction purpose |
| `party` | Client Contact (of a Client or a Prospect) or user | ref | PII |  |
| `start / end` | Timing | ts |  |  |
| `handled_by` | Agent · digital flow · person | picklist |  | Handled by |
| `team` | Service · sales — the team that handled it | picklist |  | Team |
| `outcome` | Resolved · escalated · converted | picklist |  | Interaction outcome |

*Relations:* `party` → Client Contact

#### Case

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `case_id / case_number` | Identifiers | id, key |  |  |
| `client_ref / contact_ref` | Who | ref | (PII via Contact) |  |
| `channel` | WhatsApp / email / phone / web | picklist |  | Interaction channel |
| `subject / description` | Issue text | text | PII possible in free text |  |
| `type / subtype` | Classification (card, invoice, access…) | picklist |  | Case taxonomy |
| `status / priority` | Workflow | picklist |  | Entity status · Priority |
| `card_ref` | Masked/tokenised card reference | token — never PAN | PII-adjacent (tokenised) |  |
| `ai_summary` | Agent-generated summary + root cause | text, generated |  |  |
| `suggested_resolution` | Agent proposal — a person confirms | text, generated |  |  |
| `escalated / owner_ref` | Human handoff | boolean + ref |  |  |
| `sla_targets` | First response / resolution targets | milestones |  |  |

*Relations:* `client_ref / contact_ref` → Client · `client_ref / contact_ref` → Client Contact · `card_ref` → Card

#### Campaign

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `campaign_id / name` | Identifiers | id/text, key |  |  |
| `type / channel` | Email, WhatsApp, paid, event | picklist |  | Campaign type · Interaction channel |
| `status` | planned → active → completed | lifecycle |  | Entity status |
| `start_date / end_date` | Window | date |  |  |
| `utm_ref` | Attribution key | text |  |  |
| `budgeted_cost` | Budget | currency |  |  |
| `actual_cost` | Spend | currency |  |  |
| `journey_ref` | Marketing journey id | external id |  |  |
| `prospect_count / converted_count` | Rollups | computed |  |  |
| `audience_ref` | The Audience targeted | ref |  |  |

*Relations:* `audience_ref` → Audience

#### Consent

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `consent_id` | Identifier | id, key |  |  |
| `person` | Individual | ref | PII |  |
| `purpose` | Marketing · service · data sharing | picklist | PII (preference) | Consent purpose and channel |
| `channel` | WhatsApp · email · SMS · voice | picklist |  | Consent purpose and channel |
| `status` | granted · withdrawn | lifecycle | PII (preference) | Entity status |
| `captured_at / source` | When and where it was given | date, text |  |  |

*Relations:* `person` → Client Contact

#### Feedback

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `feedback_id` | Identifier | id, key |  |  |
| `survey` | Survey, from the register | picklist |  | Survey and touchpoint |
| `touchpoint` | The moment it follows | picklist |  | Survey and touchpoint |
| `respondent_type` | Client contact · merchant user · beneficiary · driver | picklist |  | Holder type |
| `respondent` | Client Contact or merchant user reference; pseudonymous ID for a beneficiary or driver | ref | PII |  |
| `score_type / score` | NPS · CSAT · effort score, and its value | picklist + number |  | Score type |
| `themes / sentiment` | Classified at the source | picklist |  | Feedback theme |
| `related_record` | Case, Call, Conversation or Transaction | ref |  |  |
| `responded_at` | Time | ts |  |  |

*Relations:* `respondent` → Client Contact · `related_record` → Case · `related_record` → Call · `related_record` → Conversation · `related_record` → Transaction

#### Digital Account

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `digital_account_id` | Identifier | id, key |  |  |
| `holder_type` | Client contact · merchant user · beneficiary · driver | picklist |  | Holder type |
| `holder` | The person's record in its own entity | ref | PII |  |
| `portal` | Portal or app | picklist |  | Portal and app |
| `login_identifier` | Email or phone used to sign in | text | PII |  |
| `status` | Invited · active · locked · closed | lifecycle |  | Entity status |
| `created_at / closed_at` | Dates | ts |  |  |

*Relations:* `holder` → Client Contact · `holder` → Beneficiary · `holder` → Driver

#### Sign-in

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `sign_in_id` | Identifier | id, key |  |  |
| `digital_account` | The account used | ref | PII (via account) |  |
| `portal` | Portal or app | picklist |  | Portal and app |
| `signed_in_at` | Time | ts |  |  |
| `method` | Password · single sign-on · one-time code · biometric | picklist |  | Sign-in method and result |
| `result` | Success · failure · locked | picklist |  | Sign-in method and result |
| `device_type` | Web · iOS · Android | picklist |  | Device type |

*Relations:* `digital_account` → Digital Account

#### Engagement Activity

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `activity_id` | Identifier | id, key |  |  |
| `activity_type` | Email · meeting | picklist |  | Interaction channel |
| `direction` | Inbound · outbound | picklist |  | Interaction direction |
| `purpose` | Commercial or care, with its detail | picklist |  | Interaction purpose |
| `party` | Client Contact | ref | PII |  |
| `related_record` | The Client, Prospect or Opportunity it is about | ref |  |  |
| `occurred_at` | Time | ts |  |  |
| `team` | Service · sales | picklist |  | Team |
| `owner_ref` | Employee who recorded it (an employee identifier) | identifier |  |  |

*Relations:* `party` → Client Contact · `related_record` → Client · `related_record` → Prospect · `related_record` → Opportunity

#### Activation Event

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `activation_event_id` | Identifier | id, key |  |  |
| `campaign_ref` | Campaign | ref |  |  |
| `audience_ref` | Audience | ref |  |  |
| `recipient_type / recipient` | Client contact, prospect contact, user or merchant contact; pseudonymous for users | ref | PII |  |
| `channel` | Email · SMS · WhatsApp · push · in-app | picklist |  | Interaction channel |
| `event_type` | Held back · sent · delivered · shown · opened · clicked · replied · unsubscribed · bounced · converted | picklist |  | Activation event type |
| `occurred_at` | Time | ts |  |  |
| `offer_ref` | The offer or message shown | identifier |  |  |
| `recommendation_ref` | The Recommendation it acted on, if any | ref |  |  |

*Relations:* `campaign_ref` → Campaign · `audience_ref` → Audience · `recipient_type / recipient` → Client Contact · `recipient_type / recipient` → Beneficiary · `recipient_type / recipient` → Driver · `recommendation_ref` → Recommendation

#### Audience

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `audience_id` | Identifier | id, key |  |  |
| `name` | Name of the audience | text |  |  |
| `purpose` | The purpose its members agreed to | picklist |  | Consent purpose and channel |
| `subject_type` | Who it groups: clients, users, drivers, merchants | picklist |  | Subject type |
| `criteria_ref / version` | The certified rule that selects it, and its version | ref |  |  |
| `size` | Number of members; never below the minimum size | number |  |  |
| `control_share` | Share held back on purpose, to measure the impact | number |  |  |
| `business_line` | Business line | picklist |  | Business line |
| `status` | Draft · approved · active · retired | lifecycle |  | Entity status |
| `owner_ref` | Owner (an employee identifier) | identifier |  |  |

*Relations:* `criteria_ref / version` → Metric Definition

#### Recommendation

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `recommendation_id` | Identifier | id, key |  |  |
| `subject_type / subject` | What it is about | ref | PII when the subject is a person |  |
| `recommended_action` | The offer, solution or action proposed | text |  |  |
| `model_ref / model_version` | The model or rule card, and its version | ref |  |  |
| `score` | The score behind it | number |  |  |
| `explanation` | The main criteria and their weights | text |  |  |
| `issued_at` | Time | ts |  |  |
| `recipient` | Who received it: a client contact, a user or a driver; or an employee identifier | ref | PII |  |
| `response / responded_at` | Accepted · rejected · ignored · expired, and when | picklist |  | Recommendation response |
| `outcome_ref` | The order, opportunity or transaction that followed | ref |  |  |

*Relations:* `recipient` → Client Contact · `recipient` → Beneficiary · `recipient` → Driver · `subject_type / subject` → Client · `subject_type / subject` → Beneficiary · `subject_type / subject` → Driver · `subject_type / subject` → Vehicle · `subject_type / subject` → Partner Merchant · `subject_type / subject` → Charging Site · `model_ref / model_version` → Metric Definition · `outcome_ref` → Opportunity · `outcome_ref` → Sales Order · `outcome_ref` → Transaction

#### Signal

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `signal_id` | Identifier | id, key |  |  |
| `subject_type / subject` | What it is about | ref | PII when the subject is a person |  |
| `signal_type` | Kind of signal, from the group frame | picklist |  | Signal type |
| `origin` | Observed (from a source or provider) · derived (from one of our models) | picklist |  | Signal origin |
| `source` | The system, provider or model that reported it | text |  |  |
| `observed_at` | When it happened or was seen | ts |  |  |
| `severity` | Info · warning · critical | picklist |  | Signal severity |
| `evidence_ref` | The record or observation behind it | identifier |  |  |
| `status` | New · acknowledged · closed | lifecycle |  | Entity status |

*Relations:* `subject_type / subject` → Client · `subject_type / subject` → Legal Entity · `subject_type / subject` → Beneficiary · `subject_type / subject` → Driver · `subject_type / subject` → Vehicle · `subject_type / subject` → Card · `subject_type / subject` → Partner Merchant · `subject_type / subject` → EVSE

#### Product Event

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `event_id` | Identifier | id, key |  |  |
| `event_name` | From the tracking plan | picklist |  | Tracking plan |
| `account_pseudo_id` | Pseudonymous account ID | ref | pseudonymous |  |
| `portal` | Portal or app | picklist |  | Portal and app |
| `occurred_at` | Time | ts |  |  |
| `device_type` | Web · iOS · Android | picklist |  | Device type |
| `properties` | Contract properties of the event, from the tracking plan | map |  |  |

*Relations:* `account_pseudo_id` → Digital Account

#### Metric Definition

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `kpi_id` | Identifier | id, key |  |  |
| `name` | Business name | text, unique |  |  |
| `business_definition` | Plain-language meaning | text |  |  |
| `formula` | Certified calculation | expression |  |  |
| `grain` | Level (client / program / country / BL) | picklist |  | Metric level |
| `owner` | Accountable owner (an employee identifier) | identifier, required |  |  |
| `certification_status` | certified / draft / deprecated | lifecycle |  | Entity status |
| `source_asset` | The catalogued data asset it is computed from | identifier |  |  |
| `refresh_sla` | Freshness contract | duration |  |  |
| `scope` | One country + one BL rule | scope tag |  |  |

#### Knowledge Article

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `article_id` | Identifier | id, key |  |  |
| `title` | Title | text |  |  |
| `body` | Content | rich text |  |  |
| `language` | Locale | code |  | Language |
| `status` | draft → published → archived | lifecycle |  | Entity status |
| `valid_from / review_due` | Freshness | date |  |  |
| `owner` | Content owner (an employee identifier) | identifier |  |  |
| `space / domain` | Location and domain tag (D01 Knowledge & Content) | identifier |  |  |
| `citation_uri` | RAG citation target | uri |  |  |

#### Document

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `document_id / title` | Identifiers | id/text, key |  |  |
| `file_type / size` | Format | meta |  |  |
| `linked_record_ref` | Attached to (Account, Case…) | ref |  |  |
| `version_number` | Versioning | number |  |  |
| `owner_ref` | Uploader (an employee identifier) | identifier |  |  |
| `storage_url` | Pointer to the real estate | uri |  |  |
| `sensitivity_label` | Purview label | label | governs PII handling |  |
| `retention_class` | Retention policy | policy |  |  |

*Relations:* `linked_record_ref` → Client · `linked_record_ref` → Case

#### GL Account

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `gl_code` | Chart-of-accounts code | code, key |  | Chart of accounts |
| `name` | Account name | text |  |  |
| `type` | Asset / liability / P&L class | picklist |  | Account type |
| `entity` | Legal entity | ref |  |  |
| `currency` | Currency | code |  | Currency |
| `active` | In use | boolean |  |  |
| `mapping_rules` | Revenue/fee mapping | rules ref |  |  |

*Relations:* `entity` → Edenred Company

#### Edenred Company

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `company_id` | Identifier | id, key |  |  |
| `legal_entity` | The Legal Entity it is | ref |  |  |
| `country` | Country of incorporation | code |  | Country |
| `functional_currency` | ISO 4217 | code |  | Currency |
| `parent_company` | Group structure | ref |  |  |
| `business_units` | Business Units it serves | refs |  |  |
| `status` | Active · merged · closed | picklist |  | Entity status |

*Relations:* `legal_entity` → Legal Entity · `parent_company` → Edenred Company · `business_units` → Business Unit

#### Business Unit

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `business_unit_id` | Identifier | id, key |  |  |
| `name` | e.g. one business unit of Benefits & Engagement | text |  |  |
| `business_line` | Benefits & Engagement · Mobility · Complementary Solutions | picklist |  | Business line |
| `countries` | ISO codes | codes |  | Country |
| `edenred_companies` | Dated links | refs |  |  |
| `status` | Active · merged · closed | picklist |  | Entity status |

#### Work Item

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `work_item_id` | Identifier (source field: `key`) | id, key |  |  |
| `project` | Board or project | identifier |  |  |
| `type` | story / bug / task / epic | picklist |  | local list — keep local |
| `summary` | Title | text |  |  |
| `status` | workflow state | lifecycle |  | local list — keep local |
| `assignee` | Person (an employee identifier) | identifier | work PII (name) |  |
| `priority` | Ranking | picklist |  | Entity status · Priority |
| `sprint / epic_link` | Planning | identifier |  |  |
| `created / resolved` | Timing | ts |  |  |
| `labels / components` | Tagging | tags |  |  |

#### Incident

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `incident_id` | Identifier (source field: `number`) | id, key |  |  |
| `short_description` | What happened | text |  |  |
| `service_ci` | Affected service or configuration item | identifier |  |  |
| `priority / impact / urgency` | ITIL triage | matrix |  |  |
| `state` | new → in progress → resolved → closed | lifecycle |  | local list — keep local |
| `assignment_group` | Team that owns it | identifier |  |  |
| `opened_at / resolved_at` | Timing / MTTR | ts |  |  |
| `sla_breach` | SLA status | boolean |  |  |
| `problem_ref / change_ref` | Linkage | ref |  |  |

*Relations:* `problem_ref / change_ref` → Problem · `problem_ref / change_ref` → Change

#### Problem

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `problem_id` | Identifier (source field: `number`) | id, key |  |  |
| `statement` | Problem statement | text |  |  |
| `root_cause` | RCA outcome | text |  |  |
| `state` | open → known error → resolved | lifecycle |  | local list — keep local |
| `related_incidents` | Incident cluster | refs |  |  |
| `workaround` | Interim fix | text |  |  |
| `fix_change` | Resolving change | ref |  |  |
| `owner_group` | Team accountable | identifier |  |  |

*Relations:* `fix_change` → Change

#### Change

| Field | What it holds | Type | PII | Reference list |
|---|---|---|---|---|
| `change_id` | Identifier (source field: `number`) | id, key |  |  |
| `type` | standard / normal / emergency | picklist |  | local list — keep local |
| `description / scope` | What changes | text |  |  |
| `risk_assessment` | Risk class | matrix |  |  |
| `state` | draft → approved → implemented → reviewed | lifecycle |  | local list — keep local |
| `planned_window` | Start/end | ts range |  |  |
| `approvals` | CAB trail | refs |  |  |
| `affected_ci` | Systems touched | refs |  |  |
| `backout_plan` | Rollback | text |  |  |

## 5 · What every row carries

**Record ID at Certified:** `source_system` + `source_instance` + `source_record_id`. Canonical IDs (client_id, client_program_id, transaction_id…) are never assigned at Certified; masters get theirs at Primary through the bridges, documents and events from the envelope.

| Envelope field | Type | Note |
|---|---|---|
| `source_system` | code | one row = one generic SoR type; a product playing several types delivers one run per type |
| `source_product` | code | source_product |
| `source_instance` | text | an org, a tenant, a platform per country |
| `source_record_id` | text | the record's own ID in that instance |
| `country` | code | ISO-3166-1-alpha-2 |
| `bl` | code | business_line |
| `source_updated_at` | timestamp |  |
| `closed_at` | timestamp | delete or closure in the source; empty if live |
| `run_id` | text |  |
| `extracted_at` | timestamp | the run's watermark |

| External Reference field | Type | Note |
|---|---|---|
| `record` | envelope_id |  |
| `key_type` | code | key_type |
| `key_subtype` | code | tax_id_subtype |
| `key_value` | text | as the source gave it |
| `valid_from` | date |  |
| `valid_to` | date |  |

Bridges read External References by key_type, never by vendor field.

## 6 · Severity, run status and record states

| Severity | In plain words | Effect |
|---|---|---|
| block | Stop | The run is not promoted; the last certified run stays. |
| quarantine | Hold | The row is held, counted and reported to the source owner. |
| warn | Flag | The row promotes; the breach lowers coverage or the identity grade. |

| Run status | Meaning |
|---|---|
| certified | No Block, no Quarantine, no Warn breach. |
| certified with known gaps | No Block; quarantined rows and Warn breaches are counted and listed with their owners. |
| not fit for use | A Block rule failed; consumers keep reading the last certified run and see its date. |

| Record state | Meaning |
|---|---|
| closed | The source deleted or closed the record (closed_at). |
| inactive | The source keeps the record with an inactive status. |
| not received | Present in the previous full run, absent from this one, with no closure; flagged, never treated as deleted. |
| unmatched | Received but linked to no client at Primary (check X6). |

## 7 · Rules every run carries

| # | Rule | Severity |
|---|---|---|
| U1 | The envelope is complete; source_record_id is unique and not null within its instance. | block |
| U2 | One watermark per run. | block |
| U3 | Closures are kept as closed_at; rows are never dropped. | block |
| U12 | Four states, never confused: closed (deleted or closed in the source), inactive (kept with an inactive status), not received (absent from a full run, with no closure — never treated as deleted), unmatched (linked to no master at Primary). | warn |
| U4 | country and bl are set. | quarantine |
| U5 | Timestamps in UTC, with the source time zone recorded. | block |
| U6 | Coded values map to the reference-data register, by version. | quarantine |
| U7 | Only contract fields cross: no free text, no full card number, no field outside the entity's contract. | block |
| U8 | The run meets its freshness class; three misses in a row block certification of what is built on it. | warn → block |
| U9 | Every certified row keeps its source row and run. | block |
| U10 | No vendor field name in an entity's contract or a bundle; only in its binding. | block (ci) |
| U11 | A reference to a row delivered by another run of the same source instance resolves at the same or a later watermark. | quarantine |
| U13 | A bundle is promoted all or nothing; closing a parent closes its children in the same run. | block |

## 8 · Bundles and rules

**A bundle is a small set of entities from one System of Record that must arrive together to stay consistent:** created, changed and closed in one run, and promoted all or nothing. Every entity has its own pipeline and contract; most travel alone.

### The nine bundles

| Bundle | System-of-Record role | Entities | Bundle rules | Why together |
|---|---|---|---|---|
| Client account | `sales` | Client · Client Contact · Client Group | D11.1 · D11.2 | A client is created with its contacts; a merge or closure moves them all |
| Deal | `sales` | Opportunity · Quote | D08.5 | A quote exists only inside its opportunity |
| Billing | `billing_subscription` | Billing Account · Subscription | D09.2 | A subscription never exists without its account |
| Invoicing | `invoicing_receivables` | Invoice · Client Payment | D10.5 | Payments and credit notes point to invoices; corrections come as a set |
| Client Program | `program_card_management` | Client Program · Card · Client Unit | D07.3 | Opening or closing a program opens or closes its cards; units scope them |
| Merchant | `merchant_acquiring_settlement` | Partner Merchant · Acceptance Point · Merchant Settlement | D06.5 · D06.6 | A merchant opens and closes its acceptance points; settlements belong to a merchant, and a closed merchant settles its last batch |
| Fleet | `fleet_management` | Vehicle · Driver | D07.6 | Assignments change on both sides at once |
| Charging infrastructure | `ev_charging` | Charging Site · Charge Point · EVSE · Connector | D13.3 | One hierarchy; a decommissioned site takes its points with it |
| Company structure | `general_ledger` | Edenred Company · Business Unit | D03.7 | A reorganisation changes both on the same date |

### Entities that travel alone

Distribution Partner, Prospect, Beneficiary, Solution, Price List, Contract, Sales Order, Final Order, Verification, Toll Tag, Charge Token, Transaction, Telematics Device, Charging Session, Call, Conversation, Case, Feedback, Engagement Activity, Offer, Roaming Agreement, Balance Snapshot, Basket Line, Cost Allocation, Accounting Entry, Site Owner Payout, Energy Supply Invoice, Roaming Settlement, Maintenance Order, Tyre Set, Lease Contract, Insurance Policy, Vehicle Tax Record, Inspection, Fine, EVSE Status Change, Home-Charging Reimbursement, Residual Value Reference, Price Index, Campaign, Consent, Audience, Activation Event, Digital Account, Sign-in, Product Event, Recommendation, Signal, GL Account, Metric Definition, Knowledge Article, Document, Work Item, Incident, Problem, Change. The Legal Entity and the Place are not delivered: they are decided at Primary.

### Rules by domain

Each domain owns the rules of its entities. Kinds: **entity** (inside one entity) · **bundle** (across one bundle, in one run) · **reference** (across Systems of Record; held while the reference is missing, or checked at Primary).

### D11 Customer & Service

**Entities:** Client · Client Group · Client Unit · Client Contact · Distribution Partner · Opportunity · Call · Conversation · Engagement Activity · Case · Feedback · Product Event. **Delivered by:** sales · program_card_management (Client Unit) · customer_service · contact_centre · conversations · customer_feedback · product_analytics.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D11.1 | A Client Contact's client exists in the same run. | quarantine | bundle — Client account |
| D11.2 | Client Group and Client Unit parents exist; no cycle. | warn | bundle — Client account |
| D11.3 | A tax identifier delivered on a Client's or a Distribution Partner's record matches the format of its type and country. — the grade stays C or D | warn | entity |
| D11.4 | Two Clients with the same tax identifier in one instance are flagged, never merged here. | warn | entity |
| D11.5 | An Opportunity's or Case's client exists in the same instance; a Call's or Conversation's party resolves to a Client Contact (of a Client or a Prospect) or a user. | quarantine | reference |
| D11.6 | A Case's contact belongs to the same Client. | warn | reference |
| D11.7 | A Case's type and subtype are a valid pair in the case taxonomy. | warn | entity |
| D11.8 | A Client Unit carries a client reference that resolves in the same instance. | quarantine | reference |
| D11.9 | A Call's or Conversation's channel and escalation level map to the register. | quarantine | entity |
| D11.17 | A Call's or Conversation's team is set (service or sales); a sales call made through the CRM's own log is not delivered as a Call. | warn | entity |
| D11.10 | A Product Event's name is in the tracking plan of its portal, by version. | quarantine | entity |
| D11.11 | A Product Event carries a pseudonymous account ID, never a name, an email or a phone number. | block | entity |
| D11.12 | A Product Event is delivered only for a person whose analytics consent is recorded at the source. | block | entity |
| D11.13 | One analytics source per portal and instance: a second product's run for the same portal is not promoted. | block | entity |
| D11.14 | A Feedback's score lies within the scale of its score type; its survey and touchpoint map to the register. | quarantine | entity |
| D11.15 | No verbatim text crosses; only the themes and sentiment classified at the source. | block | entity |
| D11.18 | An Engagement Activity carries its type, direction, purpose and party; the body of an email or the notes of a meeting never cross. | block | entity |
| D11.16 | A Feedback's respondent type is set; a client contact's or merchant user's reference resolves at Primary; a beneficiary's or driver's is pseudonymous. | quarantine | entity |

**Bindings to check:** Salesforce per companion org (Account, Contact, Opportunity, Case — key-field standard); legacy CRM orgs while transitional; the contact-centre platform (Call); the Cloud-Native conversation runtime and Salesforce messaging (Conversation, per instance); the Core Issuing & Payments Platforms for Client Units; Mixpanel per portal (Smarter, Summit…) and Piano where a portal does not run Mixpanel (Product Event); Medallia per BL (Feedback).

### D02 Governance & Controls

**Entities:** Digital Account · Sign-in. **Delivered by:** customer_identity_access.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D02.1 | A Digital Account names its holder type and holder reference; its portal maps to the register. | quarantine | entity |
| D02.2 | A Sign-in's digital account exists in the same instance. | quarantine | reference |
| D02.3 | No password, secret, token or one-time code crosses; only the method and the result. | block | entity |
| D02.4 | A Sign-in's method and result map to the register. | quarantine | entity |

**Bindings to check:** the core products authentication service, per portal and app; which system creates a client administrator's account (the authentication service or the CRM).

### D12 Marketing, Prospects & Leads

**Entities:** Prospect · Campaign · Consent · Audience · Activation Event · Offer. **Delivered by:** sales · marketing · consent.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D12.1 | A Prospect's lead contact has a consent record before any outreach field is delivered. | quarantine | reference |
| D12.2 | A Prospect's tax identifier, when present, matches its type and country. | warn | entity |
| D12.3 | A Campaign's start date is on or before its end date. | quarantine | entity |
| D12.4 | A Consent names its person, purpose and channel, each mapped to the register. | quarantine | entity |
| D12.5 | An Audience has a purpose, a size above the minimum and a control share; its selection rule is a certified Metric Definition. | block | entity |
| D12.6 | An Activation Event's campaign and audience exist; a recipient who is a user is pseudonymous. | quarantine | reference |
| D12.7 | No "sent" event for a recipient without consent for the purpose and channel, or held back in the control group. | block | reference |
| D12.8 | A sponsored Offer names its sponsor, its dates, its budget and its Audience. | quarantine | entity |

**Bindings to check:** Salesforce (outbound Lead; Account in prospect status for self-serve); Marketing Cloud Next in the Home Org; HubSpot while transitional.

### D08 B2B Commerce & Contracts

**Entities:** Price List · Quote · Contract · Sales Order · Final Order · Roaming Agreement. **Delivered by:** pricing_rating (Price List) · sales (Quote) · contract_management · order_capture · order_management.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D08.1 | A Contract's or Sales Order's client exists in the D11 Customer & Service run of the same instance. | quarantine | reference |
| D08.2 | An active Contract has an end date or is evergreen. — sets the coverage of renewal verdicts | warn | entity |
| D08.3 | An activated prepaid Sales Order has a confirmed payment status. | warn | entity |
| D08.4 | A Final Order has at least one item. | quarantine | entity |
| D08.5 | A Quote's opportunity exists; its expiry date is after its creation date. | quarantine | bundle — Deal |
| D08.6 | A Price List's validity periods do not overlap for the same solution, segment and currency. | block | entity |
| D08.7 | A Roaming Agreement states the data rights of each party before partner charges enter a 360. | block | entity |

**Bindings to check:** Salesforce (Quote, Contract, Order — key-field standard); the back-office OMS per BL and country, through the orders API product; the pricing engine and the self-serve price books (Price List).

### D06 Payments & Settlement

**Entities:** Transaction · Partner Merchant · Acceptance Point · Merchant Settlement · Basket Line · Roaming Settlement. **Delivered by:** transaction_processing · merchant_acquiring_settlement.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D06.1 | A Transaction's program exists in the D07 Cards, Programs & Users run of the same instance. | quarantine | reference |
| D06.2 | A Transaction's type maps to the register, load included. | quarantine | entity |
| D06.3 | A reversal points to its original transaction. | warn | entity |
| D06.4 | A Transaction's acceptance point exists in the same instance, as of the transaction date; its category code is a valid ISO 18245 code. | quarantine | reference |
| D06.5 | A Merchant Settlement's merchant exists; net amount = gross amount − fees. | quarantine | bundle — Merchant |
| D06.7 | A Partner Merchant resolves to a Legal Entity at Primary; its acceptance products map to the solution families. | quarantine | reference |
| D06.6 | An Acceptance Point's merchant exists in the same run; its terminal keys are dated and do not overlap. | quarantine | bundle — Merchant |
| D06.8 | A Basket Line is delivered only under a merchant data contract and points to its Transaction; it is counted in groups, never shown for one person. | block | reference |
| D06.9 | A Roaming Settlement points to its Roaming Agreement and to the charges it settles. | quarantine | reference |

**Bindings to check:** Paytech, per country and business line instance; the vouchers and rewards platforms — the rewards platform of one Engagement business unit, to confirm with the BL.

### D07 Cards, Programs & Users

**Entities:** Client Program · Card · Beneficiary · Driver · Toll Tag · Charge Token · Balance Snapshot. **Delivered by:** program_card_management · beneficiary_management · fleet_management (Driver) · toll_services · ev_charging (Charge Token).

| # | Rule | Severity | Kind |
|---|---|---|---|
| D07.1 | Every Client Program carries a client reference. — sets coverage | warn | entity |
| D07.2 | A Client Program's product maps to a Solution. | quarantine | reference |
| D07.3 | A Card's program exists in the same run; its status maps to the instrument statuses. | quarantine | bundle — Client Program |
| D07.4 | No full card number crosses; only a token and the last four digits. | block | entity |
| D07.7 | A Beneficiary is matched within its employer and business line only, never across employers or business lines. | block | entity |
| D07.5 | A Toll Tag's and a Charge Token's status maps to the instrument statuses. | quarantine | entity |
| D07.6 | A Driver's assigned vehicle exists in the same run; a vehicle's driver assignments are dated and do not overlap. | quarantine | bundle — Fleet |
| D07.8 | A Balance Snapshot's card exists; the balance agrees with loads less purchases since the last snapshot, within the tolerance of its rule card. | warn | reference |

**Bindings to check:** Paytech; the Benefits & Engagement platform per country; the Mobility platform (Driver); the toll platform per country (to confirm); Spirii (Charge Token, to confirm).

### D13 Fleet & Telematics

**Entities:** Vehicle · Telematics Device · Charging Site · Charge Point · EVSE · Connector · Charging Session · Maintenance Order · Tyre Set · Lease Contract · Insurance Policy · Vehicle Tax Record · Inspection · Fine · EVSE Status Change · Home-Charging Reimbursement. **Delivered by:** fleet_management · telematics · ev_charging.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D13.1 | A Vehicle's VIN, when present, is 17 characters and unique in the instance. — the grade drops | warn | entity |
| D13.2 | A Telematics Device's vehicle links are dated and do not overlap. | quarantine | entity |
| D13.3 | Charge Point → Charging Site, EVSE → Charge Point, Connector → EVSE: each parent exists in the same run. | quarantine | bundle — Charging infrastructure |
| D13.4 | A Charging Session's EVSE and connector exist; energy is zero or more; Edenred's role is set. | quarantine | reference |
| D13.5 | A Maintenance Order, a Tyre Set, a Lease Contract, an Insurance Policy, a Vehicle Tax Record, an Inspection and a Fine each point to one Vehicle, as of their date. | quarantine | reference |
| D13.6 | A Lease Contract's term and mileage limit are set; a Vehicle has one lease in force at a time. | warn | entity |
| D13.7 | An EVSE Status Change points to an existing EVSE; the changes of one EVSE follow each other in time. | quarantine | reference |
| D13.8 | A Home-Charging Reimbursement references the employer and the Charge Token; the home address never crosses. | block | entity |

**Bindings to check:** the Mobility Platform; Fleetlink (telematics); Spirii; roaming data rights before partner sessions enter.

### D09 Billing & Subscription

**Entities:** Billing Account · Subscription. **Delivered by:** billing_subscription.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D09.1 | The billing account number is unique in the instance. | block | entity |
| D09.2 | A Subscription's billing account exists in the same run. | quarantine | bundle — Billing |
| D09.3 | Exactly one current version per subscription. | block | entity |
| D09.4 | Start date on or before end date. | quarantine | entity |
| D09.5 | A Billing Account carries at least one client reference. — sets coverage | warn | entity |

**Bindings to check:** Zuora per tenant; whether the Zuora 360 package is deployed in the Salesforce orgs (see Billing Account).

### D10 Finance & Invoicing

**Entities:** Invoice · Client Payment · GL Account · Edenred Company · Cost Allocation · Accounting Entry · Site Owner Payout · Energy Supply Invoice. **Delivered by:** invoicing_receivables · general_ledger. The billing system never delivers Invoices.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D10.1 | Invoice lines sum to the amount, within tolerance. | quarantine | entity |
| D10.2 | Total = amount + tax. | quarantine | entity |
| D10.3 | The fiscal document ID is unique per country. | block | entity |
| D10.4 | A credit note points to its invoice. | warn | entity |
| D10.5 | A Client Payment's invoice exists in the same instance. | quarantine | bundle — Invoicing |
| D10.6 | Every Invoice carries at least one client reference. — sets coverage | warn | entity |
| D10.7 | Every posting points to an active GL Account. | quarantine | reference |
| D10.8 | An Edenred Company resolves to one Legal Entity; its parent company, when set, exists. | quarantine | reference |
| D10.9 | A Cost Allocation names its rule, its period and what it is allocated to; the allocations of one period add up to the ledger. | quarantine | entity |
| D10.10 | An Accounting Entry points to an active GL Account and to an Edenred Company. | quarantine | reference |
| D10.11 | A Site Owner Payout points to its Charging Site and to the charges it pays for. | quarantine | reference |
| D10.12 | An Energy Supply Invoice points to a Charging Site and a period. | quarantine | reference |

**Bindings to check:** Oracle Finance per Edenred legal entity; the finance customer key on invoices (bridge 16).

### D03 Enterprise Data & Referential

**Entities:** Solution · Verification · Metric Definition · Business Unit · Signal · Recommendation · Legal Entity · Place · Residual Value Reference · Price Index · register observations. Legal Entity and Place are decided at Primary, in Core360. **Delivered by:** product_catalogue · business_verification · metric_semantic_catalogue · general_ledger (Business Unit) · official_register.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D03.1 | A Verification's subject exists in the D11 Customer & Service run of the same instance. | quarantine | reference |
| D03.2 | The Legal Entity's verification status, and its copy on the client's CRM record, agree with the latest Verification. | warn | reference |
| D03.3 | A stored register observation is allowed by the licence. | block | entity |
| D03.4 | No field about a person crosses from the register. | block | entity |
| D03.5 | A Solution's family and business line map to the register. | quarantine | entity |
| D03.6 | A certified Metric Definition has an owner, a grain and a scope. | block | entity |
| D03.7 | A Business Unit's Edenred Companies exist in the same run; the links are dated. | quarantine | bundle — Company structure |
| D03.8 | A Signal's type is in the signal frame; its origin is set; a derived Signal names its model and version. | quarantine | entity |
| D03.9 | A Signal's subject resolves at Primary; a signal about a person is read only with a recorded reason. | quarantine | reference |
| D03.10 | A Recommendation names its model or rule card and its version; its response is dated after it was issued. | block | entity |
| D03.11 | A Place carries a geocode and a country; a private home is never registered as a Place. | block | entity |
| D03.12 | A Legal Entity has one anchor of its country's tax-identifier types, or stays at grade C or D. — the grade stays C or D | warn | entity |
| D03.13 | A Residual Value Reference and a Price Index carry their source, version and validity dates. | block | entity |

**Bindings to check:** the product master per BL (to confirm); the KYB provider per country (Creditsafe and/or Pappers, to confirm) and the KYB file the CRM mirrors; Unity Catalog and Atlan; the register supplier per country (licence terms).

### D01 Knowledge & Content

**Entities:** Knowledge Article. **Delivered by:** knowledge_documents.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D01.1 | A published Knowledge Article has an owner, a review date and a language. | quarantine | entity |

**Bindings to check:** Confluence and SharePoint; that Lightning Knowledge holds only published copies.

### D04 Collaboration & Productivity

**Entities:** Document. **Delivered by:** knowledge_documents.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D04.1 | A Document carries a sensitivity label and a retention class. | quarantine | entity |

**Bindings to check:** Microsoft 365, with Purview labels.

### D05 Work & Service Management

**Entities:** Work Item · Incident · Problem · Change. **Delivered by:** work_it_service_management.

| # | Rule | Severity | Kind |
|---|---|---|---|
| D05.1 | An Incident's problem and a Problem's change, when set, exist in the same instance. | warn | reference |
| D05.2 | States follow each document's lifecycle. | warn | entity |
| D05.3 | A Work Item belongs to an existing project; a Change that fixes a Problem names it. | warn | reference |

**Bindings to check:** Jira.

## 9 · Checks across sources — at Primary

| Family | Example | Outcome |
|---|---|---|
| Declared links resolve | A billing account's CRM reference points to an existing Client; a card's holder reference points to an existing Beneficiary or Driver; a toll tag's vehicle reference points to an existing Vehicle; a Digital Account's holder points to an existing Client Contact, Partner Merchant, Beneficiary or Driver | Match: declared link on the bridge. Miss: W1 to both owners |
| Anchors agree | The tax identifier agrees across CRM, billing, finance, the Core Issuing & Payments Platform and the register; the VIN agrees across the fleet and telematics platforms | Agreement raises the grade; disagreement is a dated observation and a W1 to the SoR's owner |
| Documents match both ways | Sales Order ↔ Final Order; Final Order ↔ Invoice; Charging Session ↔ Invoice or payout | Orphans reported to both owners |
| Money reconciles | Invoiced amounts per billing account and month; settlements against transactions | Breaks reported; certified money metrics wait |
| Orphans are counted | Records with no client, no vehicle, no program | Sets each verdict's coverage rule |
| Links are right | The identity steward reviews a monthly sample of links per match method | Precision published per method; a method below threshold stops proposing links until reviewed |

**Before a binding is accepted:**

1. Every field maps to a key field of the entity, or is marked not delivered.
2. Every coded value maps to the register, by version.
3. Every key it carries is delivered as an External Reference with a key_type.
4. The SoR tag of each field — master, mirror or derived — agrees with the canonical model.
5. The as-of timestamp is named for each document and event.
6. The entity's and bundle's rules run on a sample run, with their counts reported.

## 10 · The Edenred Reference Framework

The governed subset of the reference-data register: the coded fields compared across countries and business lines. **Tier 1** group list · **Tier 2** group frame, local detail beneath · **Tier 3** local list, mapped by crosswalk.

| Value set | Values | Scope | Used by | Tier | Kind | Industry standard |
|---|---|---|---|---|---|---|
| Account type | asset · liability · income · expense | global | GL Account | 1 | value set | — |
| Activation event type | held back · sent · delivered · shown · opened · clicked · replied · unsubscribed · bounced · converted | global | Activation Event | 1 | value set | — |
| Approval status | draft · submitted · approved · rejected | global | Price List, Quote | 1 | value set | — |
| Business line | Benefits & Engagement · Mobility · Complementary Solutions | global | Audience, Beneficiary, Business Unit, Client, Opportunity, Price List, Solution | 1 | value set | — |
| Campaign type | email · paid media · event · journey | global | Campaign | 1 | value set | — |
| Charge token type | RFID card · app | global | Charge Token | 1 | value set | OCPI token types |
| Charging access | public · private · fleet only | global | Charging Site | 1 | value set | — |
| Charging role | operator · service provider · home | global | Charging Session | 1 | value set | OCPI roles (CPO, eMSP) |
| Connector standard | CCS · Type 2 · CHAdeMO | global | Connector | 1 | value set | IEC 62196; OCPI connector types |
| Contact role and authority level | Owner · Fleet manager · Finance · HR · Other; Explorer · Authorised · Legal representative | global | Client Contact | 1 | value set | — |
| Contact validation | unverified · channel verified · identity verified | global | Client Contact | 1 | value set | — |
| Cost type | service · fees · funding · energy | global | Cost Allocation | 1 | value set | — |
| Country | ISO 3166-1 alpha-2 — also the data-space partition key | global | Beneficiary, Business Unit, Client, Client Program, Driver, Edenred Company, Legal Entity, Place, Price List | 1 | value set | ISO 3166-1 |
| Currency | ISO 4217 | global | Billing Account, Edenred Company, GL Account, Invoice, Merchant Settlement, Price List, Sales Order | 1 | value set | ISO 4217 |
| Device type | web · iOS · Android | global | Product Event, Sign-in | 1 | value set | — |
| Distance source | telematics · declared at the pump | global | Vehicle | 1 | value set | rFMS; ISO 15143-3 |
| Energy and fuel product | diesel · petrol · ethanol · flex · CNG · electricity…; local product names mapped | global | Price Index, Vehicle | 1 | value set | EN 16942 fuel labels |
| Entity status | one list per master and document — client (onboarding · live · suspended · terminated, the relationship status), program, contract, merchant, acceptance point, subscription, sales order, final order; card statuses are the instrument statuses | global | Acceptance Point, Audience, Beneficiary, Billing Account, Business Unit, Campaign, Case, Client, Client Payment, Client Program, Consent, Contract, Digital Account, Driver, EVSE, EVSE Status Change, Edenred Company, Final Order, Inspection, Invoice, Knowledge Article, Merchant Settlement, Metric Definition, Offer, Partner Merchant, Place, Prospect, Quote, Roaming Agreement, Roaming Settlement, Sales Order, Signal, Site Owner Payout, Subscription, Transaction, Vehicle, Vehicle Tax Record, Work Item | 1 | value set | — |
| Fleet cost type | energy · tolls · maintenance · tyres · lease · insurance · taxes and fees · fines | global | Vehicle360 metrics | 1 | value set | — |
| Fulfilment type | card · digital · tag · service | global | Solution | 1 | value set | — |
| Funding model | prepaid · postpaid | global | Client Program | 1 | value set | — |
| Handled by | agent · digital flow · person | global | Call, Conversation, Verification | 1 | value set | — |
| Holder type | client contact · merchant contact · beneficiary · driver | global | Digital Account, Feedback | 1 | value set | — |
| Identity grade | A · B · C · D; the anchors behind each grade are rules per entity and country | global | Legal Entity | 1 | value set | — |
| Instrument status | issued · active · blocked · expired · cancelled | global | Card, Charge Token, Toll Tag | 1 | value set | — |
| Interaction channel | phone · email · SMS · WhatsApp · chat · web portal · app · push · in-app · partner portal · meeting | global | Activation Event, Campaign, Case, Conversation, Engagement Activity, Prospect | 1 | value set | — |
| Interaction direction | inbound · outbound | global | Call, Conversation, Engagement Activity | 1 | value set | — |
| Interaction outcome | resolved · escalated · converted | global | Call, Conversation | 1 | value set | — |
| Invoice line type | face value · commission · fee | global | Invoice | 1 | value set | EN 16931 |
| Language | ISO 639-1 codes (fr, nl, en, es, pt…) | global | Client Contact, Knowledge Article | 1 | value set | ISO 639-1 |
| Maintenance type | service · repair · tyres · bodywork | global | Maintenance Order | 1 | value set | — |
| Merchant category | ISO 18245 merchant category codes | global | Acceptance Point, Transaction | 1 | value set | ISO 18245 |
| Metric level | client · client program · country · business line | global | Metric Definition | 1 | value set | — |
| Order type | new · top-up · replacement · amendment | global | Sales Order | 1 | value set | — |
| Partner type | reseller · broker · referral partner | global | Distribution Partner | 1 | value set | — |
| Party role | Client · Prospect · Partner Merchant · Distribution Partner · Supplier · Edenred Company | global | Legal Entity | 1 | value set | — |
| Payment channel | in store · online · app | global | Transaction | 1 | value set | — |
| Place type | client site · acceptance point · charging site · outside point of interaction | global | Place | 1 | value set | — |
| Price type | commission · fee · subscription rate | global | Price List, Solution | 1 | value set | — |
| Priority | low · medium · high · urgent | global | Case, Work Item | 1 | value set | — |
| Recommendation response | accepted · rejected · ignored · expired | global | Recommendation | 1 | value set | — |
| Roaming direction | our drivers on their network · their drivers on ours · both; we pay · we are paid | global | Roaming Agreement, Roaming Settlement | 1 | value set | — |
| Score type | NPS 0–10 · CSAT 1–5 · effort score 1–7 | global | Feedback | 1 | value set | — |
| Sector | Private · Public | global | Client | 1 | value set | — |
| Segment | SME · Middle Market · Key Account | global | Client, Price List | 1 | value set | — |
| Sign-in method and result | password · single sign-on · one-time code · biometric; success · failure · locked | global | Sign-in | 1 | value set | — |
| Signal origin | observed · derived | global | Signal | 1 | value set | — |
| Signal severity | info · warning · critical | global | Signal | 1 | value set | — |
| Size tier | Micro · Small · Medium · Large | global | Client | 1 | value set | — |
| Solution family | meal · food · gift · fuel · multi-energy · toll · maintenance · EV charging · SaaS | global | Opportunity, Partner Merchant, Prospect, Solution | 1 | value set | — |
| Subject type | client · legal entity · client contact · beneficiary · driver · vehicle · card · partner merchant · acceptance point · charging site · EVSE | global | Audience | 1 | value set | — |
| Team | service · sales | global | Call, Conversation, Engagement Activity | 1 | value set | — |
| Telematics data type | odometer · trips · location · faults | global | Telematics Device | 1 | value set | rFMS; ISO 15143-3 |
| Term type | evergreen · fixed term | global | Subscription | 1 | value set | — |
| Transaction type | load · purchase · redemption · fill-up · toll passage · charging payment · reversal | global | Transaction | 1 | value set | ISO 8583 / ISO 20022 message and transaction types |
| Tyre type | summer · winter · all-season | global | Tyre Set | 1 | value set | — |
| Unit of measure | litre · kWh · km; how consumption is shown (L/100 km or km/L) is a display setting per country | global | Vehicle360 metrics | 1 | value set | UN/CEFACT Recommendation 20 |
| Unit type | site · department · cost centre | global | Client Unit | 1 | value set | — |
| Verification level | light · full | global | Verification | 1 | value set | — |
| Verification status | Unverified · Pending · Verified · Rejected · Suspended | global | Legal Entity, Verification | 1 | value set | — |
| Case taxonomy | record type × type × subtype | per BL | Case | 2 | value set | — |
| Chart of accounts | group frame: the group chart; each company's accounts mapped beneath | per country | GL Account | 2 | value set | — |
| Collections stage | group frame: a few group stages; each country's steps beneath | per country | Billing Account, Invoice | 2 | value set | — |
| Consent purpose and channel | group frame: marketing · service · data sharing; WhatsApp · email · SMS · voice; national legal bases beneath | per country | Audience, Consent | 2 | value set | — |
| Feedback theme | the themes and sentiment classified at the source, versioned | per BL | Feedback | 2 | value set | — |
| Industry | ISIC Rev. 4 at group level; NACE Rev. 2 at EU level; national classes beneath | per country | Legal Entity | 2 | value set | ISIC Rev. 4; NACE Rev. 2 |
| Inspection type | group frame: safety · emissions; national inspections beneath | per country | Inspection | 2 | value set | — |
| Interaction purpose | group frame: commercial · care; detail beneath — commercial: prospecting · sale · renewal · onboarding; care: request · complaint · incident · collections | per BL | Call, Conversation, Engagement Activity | 2 | value set | — |
| Legal status | group frame: active · in liquidation · closed; each register's statuses beneath | per country | Legal Entity | 2 | value set | — |
| Offence type | group frame: speeding · parking · toll · other; national offences beneath | per country | Fine | 2 | value set | — |
| Opportunity stage | group stages, with business-line stages beneath | per BL | Opportunity | 2 | value set | — |
| Payment method | group frame: card · transfer · direct debit; national methods beneath | per country | Client Payment | 2 | value set | ISO 20022 payment method codes |
| Payment terms | group frame: days to pay; local terms beneath | per country | Billing Account | 2 | value set | — |
| Portal and app | Smarter · Summit · … — one value per portal or app, with its analytics source | global | Digital Account, Product Event, Sign-in | 2 | value set | — |
| Product category | group frame of product categories; each merchant's categories mapped | global | Basket Line | 2 | value set | GS1 GPC |
| Program type | meal · food · gift · fuel · fleet… — each mapped to a solution family | per BL | Client Program | 2 | value set | — |
| Reason codes | group frame: lost · cancelled · not renewed · blocked, each with group reasons (price, competitor, service, fraud…); business-line reasons beneath | per BL | Card, Opportunity | 2 | value set | — |
| Signal type | group frame: company (insolvency notice · change of director · change of address) · relationship (contract ending · sponsor left) · instrument (card blocked for fraud · tag lost) · asset (charger offline · vehicle fault) · market (competitor price change) · model (score crossed a threshold); business-line types beneath | global | Signal | 2 | value set | — |
| Survey and touchpoint | the surveys and the moments they follow (onboarding, case closed, relationship survey, transaction…), versioned | per BL | Feedback | 2 | value set | — |
| Tax-identifier type | group frame: VAT number · company register number · tax number; national types beneath | per country | Distribution Partner, Legal Entity, Partner Merchant, Prospect | 2 | value set | ISO 17442 LEI beside national types |
| Toll network | group frame: interoperable services; national operators beneath | per country | Toll Tag | 2 | value set | EETS (Directive (EU) 2019/520) |
| Tracking plan | the event names of each portal or app, versioned | per portal | Product Event | 2 | value set | — |
| Vehicle class, powertrain, emission class | national classes beneath a group level | per country | Vehicle | 2 | value set | UNECE vehicle categories; Euro emission classes |
| Vehicle tax type | group frame: annual tax · registration fee; national taxes beneath | per country | Vehicle Tax Record | 2 | value set | — |
| CO₂ factors | per litre of fuel; per kWh by country and hour | per country | Vehicle360, Infrastructure360 | 3 | reference table | ISO 14083; GHG Protocol |
| Collective labour agreement | each country's labour agreements (joint committees), mapped | per country | Client | 3 | value set | — |
| Energy tariffs, time-of-use prices, grid fees | supplier and regulator tables | per country | Charging Session, Infrastructure360 | 3 | reference table | OCPI Tariffs |
| Toll tariffs | operator tables, by vehicle class and emission class | per country | Transaction (toll) | 3 | reference table | — |

**A published standard is adopted as it is, then mapped** (rule RD9): where a list or an entity follows an industry standard, its codes and names are the standard's, and each source's local codes map to them.

**The register is the System of Record of every internal list** (generic role `reference_data_register`); systems hold copies. Its rules:

| # | Rule | Severity |
|---|---|---|
| RD1 | Every value set has a meaning owner, a steward, a scope and a review date before it is published. | block |
| RD2 | A code is never reused and never deleted; a retired value carries a valid to date. | block |
| RD3 | Every change creates a new version; the previous version stays readable. | block |
| RD4 | Every label exists in the group's four languages before a value is published for use in that language. | warn |
| RD5 | A source code with no crosswalk entry is held and reported to the source owner. | quarantine |
| RD6 | A crosswalk maps each source code to exactly one register code per version. | block |
| RD7 | A system copy that differs from the register is reported to the system's owner. | warn |
| RD8 | A value set past its review date is shown as not reviewed. | warn |
| RD9 | A published standard is adopted as it is, then mapped: where a list or an entity follows an industry standard, its codes and names are the standard's, and local codes map to them. | warn |

### Local lists — recommendations

These key fields carry codes that no group list covers yet. Each one has a recommendation, for the register steward and the meaning owners to decide.

| Entity | Field | Recommendation | Why |
|---|---|---|---|
| Card | `shipping_status` | Keep local | An operational detail of the card platform. No 360 reads it today. |
| Change | `type` | Keep local | An internal tool list (D05 Work & Service Management). No 360 reads it. |
| Change | `state` | Keep local | An internal tool list (D05 Work & Service Management). No 360 reads it. |
| Incident | `state` | Keep local | An internal tool list (D05 Work & Service Management). No 360 reads it. |
| Problem | `state` | Keep local | An internal tool list (D05 Work & Service Management). No 360 reads it. |
| Work Item | `type` | Keep local | An internal tool list (D05 Work & Service Management). No 360 reads it. |
| Work Item | `status` | Keep local | An internal tool list (D05 Work & Service Management). No 360 reads it. |

## 11 · Primary assets

Each entity has one Primary asset per country and business line: one identity, bridges to every source key, history as of each date, and an identity grade with its coverage. Some Primary assets are built across several entities.

| Entity | Class | Primary asset | Anchor, or what it is re-keyed to | 360 assets |
|---|---|---|---|---|
| Legal Entity | master | Resolved master | Tax identifier; grade A–D. Holds the legal name, industry, registered address and verification status | Client360 (built on) · Vehicle360 (reads) · Merchant360 (built on) · Infrastructure360 (reads) |
| Place | master | Resolved master | Geocoded, normalised address | Client360 (reads) · User360 (reads) · Vehicle360 (reads) · Merchant360 (built on) · Infrastructure360 (built on) |
| Client | master | Resolved master | Its Legal Entity (role bridge); CRM record ID per org | Client360 (built on) · User360 (reads) · Vehicle360 (reads) · Infrastructure360 (reads) |
| Client Group | master | Resolved master | Group ID from the CRM's account hierarchy, dated — the group above one or more Clients; not the billing tree | Client360 (built on) |
| Client Unit | master | Resolved master | Unit ID from the Core Issuing & Payments Platform; establishment tax number where one exists | Client360 (built on) · User360 (reads) · Vehicle360 (reads) · Infrastructure360 (reads) |
| Client Contact | master | Resolved master | Normalised email or phone within the same client or prospect (never across them) | Client360 (built on) |
| Beneficiary | master | Resolved master | Employer + employee reference, within the role only; a national ID is read only with a recorded reason, never across roles | Client360 (reads) · User360 (built on) |
| Driver | master | Resolved master | Fleet client + driver reference, within the role only | User360 (built on) · Vehicle360 (reads) · Infrastructure360 (reads) |
| Prospect | master | Resolved master | The company: its Legal Entity when the tax identifier is known, CRM record ID otherwise. The person we talk to is a Client Contact | Client360 (reads) |
| Partner Merchant | master | Resolved master | Its Legal Entity (role bridge) | User360 (reads) · Vehicle360 (reads) · Merchant360 (built on) |
| Acceptance Point | master | Resolved master | Acceptor key; terminal keys dated | User360 (reads) · Vehicle360 (reads) · Merchant360 (built on) · Infrastructure360 (reads) |
| Distribution Partner | master | Resolved master | Its Legal Entity (role bridge) | Client360 (reads) |
| Solution | master | Resolved master | Product-master code | Client360 (reads) · User360 (reads) · Merchant360 (reads) |
| Opportunity | document | Resolved document | Client | Client360 (built on) |
| Quote | document | Resolved document | Opportunity, Client | Client360 (reads) |
| Price List | reference | Conformed reference | Versioned; from its System of Record | Client360 (reads) · Merchant360 (reads) |
| Contract | document | Resolved document | Client, Legal Entity | Client360 (built on) · Vehicle360 (reads) · Merchant360 (reads) |
| Client Program | master | Resolved master | Client Program ID from the Core Issuing & Payments Platform | Client360 (built on) · User360 (built on) · Vehicle360 (reads) |
| Sales Order | document | Resolved document | Client, Contract | Client360 (built on) |
| Final Order | document | Resolved document | Sales Order, Client | Client360 (built on) |
| Verification | document | Resolved document | Legal Entity, Client | Client360 (built on) · Merchant360 (reads) |
| Card | master | Resolved master | Card token (never the full number) | Client360 (reads) · User360 (built on) · Vehicle360 (built on) |
| Toll Tag | master | Resolved master | Tag ID | Vehicle360 (built on) |
| Charge Token | master | Resolved master | Token UID | User360 (reads) · Vehicle360 (reads) · Infrastructure360 (built on) |
| Transaction | event | Resolved event | Client Program, Card, Acceptance Point → Client, Vehicle (through the card bridge, as of the date) | Client360 (built on) · User360 (built on) · Vehicle360 (built on) · Merchant360 (built on) · Infrastructure360 (reads) |
| Merchant Settlement | event | Resolved event | Partner Merchant, Acceptance Point | Merchant360 (built on) |
| Invoice | document | Resolved document | Client (through the billing-account or the finance-customer bridge, as of the issue date), Billing Account, Edenred Company | Client360 (built on) · Vehicle360 (reads) · Infrastructure360 (reads) |
| Client Payment | event | Resolved event | Invoice, Client | Client360 (built on) |
| Billing Account | master | Resolved master | Billing account number | Client360 (built on) |
| Subscription | document | Resolved document | Billing Account → Client | Client360 (built on) |
| Vehicle | master | Resolved master | VIN; registry number as second anchor; grade A–D | Client360 (reads) · Vehicle360 (built on) · Infrastructure360 (reads) |
| Telematics Device | master | Resolved master | Device serial | Vehicle360 (built on) |
| Charging Site | master | Resolved master | Site ID; its Place | Vehicle360 (reads) · Infrastructure360 (built on) |
| Charge Point | master | Resolved master | Platform identity + serial | Vehicle360 (reads) · Infrastructure360 (built on) |
| EVSE | master | Resolved master | EVSE ID | Vehicle360 (reads) · Infrastructure360 (built on) |
| Connector | master | Resolved master | EVSE + connector number | Vehicle360 (reads) · Infrastructure360 (built on) |
| Charging Session | event | Resolved event | EVSE, Connector, Charge Token → Vehicle, Client | User360 (reads) · Vehicle360 (built on) · Infrastructure360 (built on) |
| Call | event | Resolved event | Client Contact (of a Client or a Prospect) or user → Client | Client360 (reads) · User360 (reads) · Merchant360 (reads) |
| Conversation | event | Resolved event | Client Contact (of a Client or a Prospect) or user → Client | Client360 (reads) · User360 (reads) · Merchant360 (reads) |
| Case | document | Resolved document | Client, Client Contact | Client360 (built on) · User360 (reads) · Vehicle360 (reads) · Merchant360 (reads) |
| Campaign | document | Resolved document | — | Client360 (reads) · Merchant360 (reads) |
| Consent | master | Resolved master | Person + purpose + channel | Client360 (reads) · User360 (reads) |
| Feedback | event | Resolved event | respondent → Client, Partner Merchant (counts only for users) | Client360 (reads) · User360 (reads) · Merchant360 (reads) |
| Digital Account | master | Resolved master | Login identifier per portal | Client360 (built on) · User360 (reads) · Merchant360 (reads) |
| Sign-in | event | Resolved event | Digital Account → Client (through the Client Contact) | Client360 (built on) · User360 (reads) · Merchant360 (reads) |
| Product Event | event | Resolved event | Digital Account (pseudonymous) → Client, as counts | Client360 (built on) · User360 (reads) · Merchant360 (reads) · Infrastructure360 (reads) |
| Engagement Activity | event | Resolved event | Client Contact → Client, Prospect or Opportunity, as of the email or meeting | Client360 (reads) · User360 (reads) · Merchant360 (reads) |
| Audience | document | Resolved document | its selection rule (Metric Definition) and version | Client360 (reads) · User360 (built on) · Vehicle360 (reads) · Merchant360 (reads) |
| Activation Event | event | Resolved event | Campaign, Audience, recipient → Client, user, driver or merchant (pseudonymous for users), as of the event | Client360 (reads) · User360 (built on) · Vehicle360 (reads) · Merchant360 (reads) |
| Recommendation | event | Resolved event | its subject, its model and version, and the outcome that followed | Client360 (reads) · User360 (reads) · Vehicle360 (reads) · Merchant360 (reads) · Infrastructure360 (reads) |
| Signal | event | Resolved event | its subject (client, legal entity, user, vehicle, card, merchant, charger), as of the time observed | Client360 (reads) · User360 (reads) · Vehicle360 (reads) · Merchant360 (reads) · Infrastructure360 (reads) |
| Offer | document | Resolved document | its sponsor (Partner Merchant or Legal Entity) and its Audience | Client360 (reads) · User360 (built on) · Merchant360 (reads) |
| Roaming Agreement | document | Resolved document | the partner's Legal Entity | Infrastructure360 (reads) |
| Balance Snapshot | event | Resolved event | Card → user and Client Program, as of the snapshot | Client360 (reads) · User360 (built on) |
| Basket Line | event | Resolved event | Transaction → Acceptance Point, counted in groups only | User360 (built on) · Merchant360 (reads) |
| Cost Allocation | document | Resolved document | Client, Solution or Charging Site, per period | Client360 (built on) · Infrastructure360 (reads) |
| Accounting Entry | event | Resolved event | GL Account, Edenred Company, and the Client and Solution where the ledger carries them | Client360 (reads) |
| Site Owner Payout | document | Resolved document | Charging Site and its owner (a Client), per period | Infrastructure360 (built on) |
| Energy Supply Invoice | document | Resolved document | Charging Site and the supplier's Legal Entity, per period | Infrastructure360 (built on) |
| Roaming Settlement | document | Resolved document | Roaming Agreement and the charges it settles | Infrastructure360 (built on) |
| Maintenance Order | document | Resolved document | Vehicle and the workshop (an Acceptance Point), as of the job | Vehicle360 (built on) |
| Tyre Set | master | Resolved master | Tyre set ID; its Vehicle, dated | Vehicle360 (built on) |
| Lease Contract | document | Resolved document | Vehicle and the lessor's Legal Entity | Vehicle360 (built on) |
| Insurance Policy | document | Resolved document | Vehicle and the insurer's Legal Entity | Vehicle360 (built on) |
| Vehicle Tax Record | document | Resolved document | Vehicle, as of its due date | Vehicle360 (built on) |
| Inspection | document | Resolved document | Vehicle, as of its due date | Vehicle360 (built on) |
| Fine | event | Resolved event | Vehicle and, where the law allows, its Driver, as of the offence | Vehicle360 (built on) |
| EVSE Status Change | event | Resolved event | EVSE → Charge Point → Charging Site, as of the change | Infrastructure360 (built on) |
| Home-Charging Reimbursement | document | Resolved document | the employer (a Client) and the Charge Token; never the home address | User360 (reads) · Vehicle360 (reads) · Infrastructure360 (built on) |
| Residual Value Reference | reference | Conformed reference | Versioned; from the register | Vehicle360 (built on) |
| Price Index | reference | Conformed reference | Versioned; from the register | Vehicle360 (built on) |
| Metric Definition | reference | Conformed reference | Versioned; from the register | Client360 (reads) · User360 (reads) · Vehicle360 (reads) · Merchant360 (reads) · Infrastructure360 (reads) |
| Knowledge Article | document | Resolved document | — | — |
| Document | document | Resolved document | — | — |
| GL Account | reference | Conformed reference | Versioned; from its System of Record | — |
| Edenred Company | master | Resolved master | Its Legal Entity (tax identifier) | Client360 (reads) · Merchant360 (reads) |
| Business Unit | reference | Conformed reference | Versioned; from its System of Record | Client360 (reads) · User360 (reads) · Vehicle360 (reads) · Merchant360 (reads) · Infrastructure360 (reads) |
| Work Item | document | Resolved document | — | — |
| Incident | document | Resolved document | — | — |
| Problem | document | Resolved document | — | — |
| Change | document | Resolved document | — | — |

**Interaction** — Resolved event, across entities. Built from Call · Conversation · Engagement Activity · Case · Activation Event · Feedback. *Identity:* The source record ID of each exchange; one row per exchange, never merged across sources *History:* Append-only; the outcome is dated *Resolution:* Party → Client Contact, user, driver or merchant contact → Client, user, vehicle or merchant, as of the exchange *Common fields:* party · subject · channel (Interaction channel) · direction (Interaction direction) · purpose (Interaction purpose: commercial or care) · team · handled by (person or agent) · outcome · time · source *Coverage:* Exchanges resolved to no subject; channels with no source in the instance *Owners:* Each source's domain owner (D11 Customer & Service, D12 Marketing, Prospects & Leads); the Interaction asset by the business line

## 12 · The four 360s — Complex assets and their business rules

Each 360 is a Complex asset built out of Primary assets. Each Complex asset below has a written business rule and a named owner.

### Client360 — Benefits & Engagement

Who the client is, how it uses us, what it is worth, whether it will stay — and what more we could offer, within one business line.

| Complex asset | Business rule | Counted per | Owner | Coverage | Reads |
|---|---|---|---|---|---|
| Client profile & identity grade | One row per client: legal name, tax identifier, industry, segment, size tier, sector, relationship status, distribution partner if any, and identity grade A–D. Name, tax identifier and industry come from its Legal Entity. The segment is computed here and sent to the CRM. At first, the tax identifier and the business verification set the grade; later, the official register confirms it. If the same company is a client of another business line, the page shows only a flag: known to Edenred — contact the owner. | client × month | Group (D03 Enterprise Data & Referential) for identity; the business line for segment | Share of clients at grade A or B | Legal Entity · Client · Legal Entity, by tax identifier (dated) · Official register entry · CRM record · Distribution partner (reseller, broker) · Same company in another business line · Verification · Reference lists |
| Group roll-up | Clients rolled up to their Client Group, as of the date, so a key account is seen whole before a renewal. The group is the account hierarchy of the CRM — not the billing tree, and not the chain of shareholders. | group × month | The business line | Clients with a group link | Client · Client Group · Client group (dated) · Legal Entity |
| Active client status | Two signals, both required, in each month of the window. The client orders again and again: a load or an order every month. Its people use what it buys: purchases, redemptions or fill-ups, counted per client, never per person. The window (for example 3 months) and the minimum share of active users are set per business line. | client × month | The business line, with one named person who decides between product lines | Share of loads, orders and purchases resolved to a client | Client · Client Program · Sales Order & Final Order · Transaction · Core Issuing & Payments client ID · Platform client code · Funded population (count only) |
| Digital engagement | Monthly sign-ins, active digital accounts and key product events per client. Counts only — never one person's path. | client × month | The business line | Sign-ins linked to a client through its contacts | Client · Client Contact · Digital Account · Sign-in · Product Event · Digital account · Contact (dated, personal data) |
| Funded population trend | Number of beneficiaries the client funds each month, and its trend. A count, never a list of people. | client × month | The business line | Programs with a client reference | Client Program · Funded population (count only) · Client |
| Revenue trend | Invoiced revenue: invoices net of credit notes, excluding tax, by issue date, in the invoice currency; trend over 12 months. | client × month | Finance, with the business line | Share of invoices resolved to a client | Client · Billing Account · Invoice · Billing account · Finance customer |
| Price realised against list | The price actually invoiced against the price list for the same solution, segment and currency. | client × solution × month | Pricing owner of the business line | Invoices with a price list in force | Invoice · Subscription · Price List · Contract · Solution |
| Cost to serve | Service contacts, fees and funding cost allocated to the client by the ledger's cost allocations, per month. The allocation rule is a Finance rule card. | client × month | Finance | Clients with an allocation for the month | Case · Interaction · Transaction · Cost Allocation |
| Margin | Invoiced revenue minus cost to serve, per client and month. | client × month | Finance | Clients with revenue and an allocation for the month | Invoice · Cost Allocation |
| Lifetime value estimate | The value a client is expected to bring over the rest of its relationship: yearly margin times the expected years left, from the contract term and the churn risk. | client × year | Finance, with the business line | Clients with invoices over at least 12 months | Invoice · Contract · Subscription · Cost Allocation |
| Payment behaviour | Days to pay and collections status, per client and month. | client × month | Finance | Payments linked to an invoice | Client Payment · Invoice · Billing Account · Payment behaviour |
| Contract at risk | A contract renewing within 90 days, combined with risk signals: escalated cases, a sponsor contact who left, falling activity. | contract × month | The business line | Contracts with a renewal date — missing on part of the book today | Contract · Contract · Case · Service case · Client Contact · Contact (dated, personal data) |
| Churn risk score | A model score built on Client360 itself, from activity, sign-ins, cases, payment and contract dates, and from observed signals such as a sponsor who left or an insolvency notice. | client × month | The business line | Clients with all inputs present | Transaction · Sign-in · Case · Client Payment · Contract · Feedback · Signal |
| Satisfaction score | NPS or CSAT from survey answers, per client and quarter. Covers only the contacts who answer. | client × quarter | Service owner of the business line | Clients with at least one answer | Feedback · Client Contact · Contact (dated, personal data) |
| Service health | Open and escalated cases, contacts per month and resolution time. | client × month | Service owner | Cases linked to a client | Case · Interaction · Service case |
| Solvency and credit risk | Legal status (active, bankrupt, in judicial reorganisation) and the credit score, from the company-data provider, dated. An insolvency notice arrives as a Signal and raises an alert. | client × month | Finance (credit) | Clients with a company-data record | Legal Entity · Official register entry · Verification · Signal |
| Business volume per product | The face value loaded or ordered, per client, product and month. It is not revenue: revenue is the fees we invoice. | client × product × month | The business line, with Finance | Loads resolved to a client and a product | Transaction · Client Program · Solution · Core Issuing & Payments client ID |
| Client seniority per product | The date of the client's first invoice for each product, from the finance system. The CRM's first-invoice date is not used: it resets when a contract is renegotiated. | client × product | The business line | Clients whose first invoice is inside the history kept; an empty date means older than the history | Invoice · Finance customer · Client Program · Solution |
| Last sales contact | The latest date, per client and product, of an exchange with the sales team — a call, a conversation, an email or a meeting — or of a change of stage on an Opportunity. Whether an opportunity is open on the product. | client × product | Sales lead of the business line | Exchanges resolved to a client and tagged with a team | Interaction · Opportunity · Client |
| Cross-sell eligibility | A client and a product are eligible when: the client is active (Active client status); it is solvent and its credit score is above the threshold; it has business volume in the recent window for its segment; it is old enough as a client of that product; it has not been contacted, and has no open opportunity, on the product recently; no offer on the product was lost recently; and it has no open escalated Case. Thresholds and windows are parameters of the rule card, set per country. | client × product × month | The business line | Clients for which every input is present | Client · Legal Entity · Official register entry · Transaction · Client Program · Invoice · Opportunity · Interaction · Case · Solution · Reference lists |
| Solutions held and not held | Which solution families the client holds and does not hold, in this business line only — from its programs mapped to solution families. | client × solution family | The business line | Programs mapped to a solution | Client Program · Solution · Client · Contract · Reference lists |
| Sites without a program | The client's sites that have no program yet. Needs the client's sites, which no bundle feeds into Client360 yet (the site link). | client × site | The business line | Clients with their sites | Client Unit · Client Program · Site |
| Cross-sell score | Ranks the eligible clients for each product. Built from criteria such as business volume, active products, funded population, industry, solvency and seniority, each with a weight — or from a model. Weights are parameters of the rule card, set per country. Only data of the same business line is used. | client × product × month | The business line | Eligible clients with every criterion present | Transaction · Client Program · Invoice · Legal Entity · Solution · Client Group · Opportunity · Funded population (count only) · Reference lists |
| Score explanation | Shows the weight of each criterion next to the score, so a salesperson can explain the offer in one sentence. | client × product × month | The business line | Scores with every criterion present | Transaction · Client Program · Invoice · Legal Entity · Solution · Funded population (count only) · Reference lists |
| Next best offer | The solution to propose next, from the cross-sell score, past offers and how they ended (opportunity stages and reason codes), and the recommendations already made and how the account manager and the client responded. Each proposal is recorded as a Recommendation, so the model is checked against what followed. Outside company data enters as observed Signals. | client × month | The business line | Clients with a cross-sell score | Opportunity · Quote · Sales Order & Final Order · Solution · Recommendation · Activation Event · Signal · Reference lists |

*Primary assets it reads:* Legal Entity · Client · Client Group · Client Unit · Client Contact · Client Program · Billing Account · Digital Account · Solution · Transaction · Invoice · Client Payment · Subscription · Contract · Opportunity · Quote · Sales Order & Final Order · Case · Interaction · Signal · Recommendation · Activation Event · Feedback · Sign-in · Product Event · Verification · Price List · Reference lists · Cost Allocation.

### Vehicle360 — Mobility

What each vehicle really costs, where the money goes, and what to decide — keep, replace or electrify.

| Complex asset | Business rule | Counted per | Owner | Coverage | Reads |
|---|---|---|---|---|---|
| Energy cost per vehicle per month | Fuel and energy spend per vehicle and month, from fill-ups and charging payments tied to the vehicle through its card, as of the transaction date. | vehicle × month | Mobility data owner, per country | Share of fill-ups resolved to a vehicle | Vehicle · Transaction · Card · Fuel card |
| Trusted distance (odometer) | Distance driven per vehicle and month — from telematics first; the odometer typed at the pump only as a flagged fallback. | vehicle × month | Mobility data owner | Vehicles with a telematics device for the whole month | Vehicle · Telematics Device · Telematics device |
| Cost per km | Costs per vehicle and month divided by trusted distance. Certified only where telematics covers the period; absolute cost is published for the rest (coverage rule). | vehicle × month | Mobility data owner | Vehicles with a trusted distance — the coverage rule | Vehicle · Transaction · Telematics Device · Fuel card · Telematics device · Toll tag · In-service and out-of-service dates |
| Toll cost per vehicle | Toll passages tied to the vehicle through its tag, or through its plate as of the passage date for free-flow tolls. | vehicle × month | Mobility data owner | Passages resolved to a vehicle | Toll Tag · Toll tag · Plate (dated) · Transaction · Vehicle |
| Full cost of ownership | All costs per vehicle and month: energy, tolls, maintenance, tyres, lease, insurance, taxes and fines, each as of its date. | vehicle × month | Mobility data owner | Vehicles with every cost source connected | Energy and fuel products · Transaction · Vehicle · Maintenance Order · Tyre Set · Lease Contract · Insurance Policy · Vehicle Tax Record · Fine |
| Fleet cost by type, and its trend | The fleet's total cost of ownership split by fleet cost type — energy, tolls, maintenance, tyres, lease, insurance, taxes and fees, fines — month by month, with each type's share and its change over the last three months. Each cost counts in the month it was incurred, not the month it was invoiced. | fleet × fleet cost type × month | Mobility data owner | Vehicles with every cost source connected for all three months | Energy and fuel products · Transaction · Vehicle · Maintenance Order · Tyre Set · Lease Contract · Insurance Policy · Vehicle Tax Record · Fine |
| Price paid by site | Price per litre or kWh paid at each acceptance point, per month. | acceptance point × month | Mobility data owner | Fill-ups resolved to an acceptance point | Transaction · Acceptance Point · Point of interaction · Place |
| Price against the regional index | Price paid against the regional price index of the same product and day. | acceptance point × month | Mobility data owner | Fill-ups with an index for their area and day | Transaction · Acceptance Point · Place · Price Index |
| Card misuse flags | Fill bigger than the tank, two fills in an hour, a fill far from base — each a flag that a person checks, recorded as a derived Signal — never an automatic block. Observed signals, such as a vehicle fault or a card blocked for fraud, are read alongside. | card × day | Mobility risk owner | Flags need telematics or a known tank size | Transaction · Card · Fuel card · Telematics device · Plate (dated) · Vehicle · Place · Signal |
| Cost by site and cost centre | Costs rolled up the way the client is organised — by site and cost centre, as of the date of each cost. | cost centre × month | The client's fleet manager defines the tree; Mobility certifies | Vehicles assigned to a site, with dates | Client Unit · Site and cost centre · Client · Client legal entity · Transaction · Invoice |
| Fuel per 100 km by driver, same model | Consumption per driver on the same vehicle model — for coaching. Driver figures are personal data: they are read only with a recorded reason. | driver × model × month | Mobility data owner | Drivers assigned with dates | Driver · Driver (dated, personal data) · Telematics Device · Transaction · Vehicle |
| CO₂ per km | Emissions from energy used, with the CO₂ factor of each fuel or of electricity by country and hour. Exact emission class needs a VIN (grades A and B). | vehicle × month | Mobility data owner | Vehicles with energy and distance | Transaction · Emission factor · CO₂ factors and fuel types · Vehicle · Telematics device |
| Electric against diesel cost per km | Cost per km of electric vehicles — public, depot and home charging split — against comparable diesel vehicles. | vehicle × month | Mobility data owner | Charging sessions resolved to a vehicle | Charging Session · Charge Token · Charge card or depot charge point · Charging infrastructure · Transaction · Vehicle |
| Replace or keep | When to replace each vehicle, from cost trends, downtime and resale value, against the end of its lease. | vehicle × month | Mobility data owner | Vehicles with maintenance history and a resale value | Vehicle · Energy and fuel products · Maintenance Order · Residual Value Reference · Lease Contract |
| Taxes, inspections and fines calendar | One calendar of what is owed, and when: taxes and registration fees, inspections, unpaid fines. | vehicle × date | Mobility data owner | Vehicles with their tax records and inspections | Vehicle · Plate (dated) · Vehicle Tax Record · Inspection · Fine |
| Mileage forecast against contract | Projected mileage against the lease contract's limit, months ahead, from the trusted distance. | vehicle × month | Mobility data owner | Leased vehicles with a trusted distance | Vehicle · Telematics device · Lease Contract |

*Primary assets it reads:* Vehicle · Client · Client Unit · Driver · Card · Toll Tag · Charge Token · Telematics Device · Acceptance Point · Place · Charging infrastructure · Signal · Transaction · Charging Session · Invoice · CO₂ factors and fuel types · Energy and fuel products · Maintenance Order · Tyre Set · Lease Contract · Insurance Policy · Vehicle Tax Record · Inspection · Fine · Residual Value Reference · Price Index.

### User360 — Benefits & Engagement

Who uses our benefits, how and where — to grow the use of every solution, and to build retail media and data products that protect privacy.

| Complex asset | Business rule | Counted per | Owner | Coverage | Reads |
|---|---|---|---|---|---|
| Solutions held and used per user | Per user and month: the solutions the employer funds for them, and the ones they used at least once. | user × solution × month | Benefits & Engagement | Cards linked to a user | Beneficiary · Card · Client Program · Solution · Transaction · Card (dated) · Employer (dated) |
| Unused benefits | Dormant cards (no purchase in 60 days), balance left unspent, and solutions funded but never activated. | user × solution × month | Benefits & Engagement | Users with a balance snapshot | Card · Client Program · Transaction · Sign-in · Balance Snapshot |
| Next solution for this user | Among the solutions the employer can fund, the one this user is most likely to value, from their use and from users like them. Proposed to the employer first; shown in the app only once it is funded. | user × solution × month | Benefits & Engagement | Users with 6 months of use | Client Program · Solution · Transaction · Client · Recommendation · Activation Event · Reference lists |
| App engagement | Monthly sign-ins, key events (balance check, wallet added, offer opened) and satisfaction, per user — counted on a pseudonymous ID. | user × month | Benefits product manager | Users with a digital account | Digital Account · Sign-in · Product Event · Feedback · Digital account |
| Spending patterns, in aggregate | Spending by merchant category, area and time of day, for groups above the minimum size. Product-level detail comes from basket lines, where a merchant data contract exists. | group × category × area × week | Retail media lead | Purchases resolved to an acceptance point and a Place | Transaction · Acceptance Point · Place · Point of sale · Reference lists · Basket Line |
| Consented audiences | Groups of users built from spending patterns, with consent for personalised offers, above the minimum size. Activated in our own channels; the list of people never leaves Edenred. | audience × week | Retail media lead | Users with a recorded consent | Transaction · Consent · Consent (dated) · Digital Account · Audience |
| Offer uplift | The difference in spending between users who saw a sponsored offer and the control group held back from the same audience, at the brand's merchants, during and after the offer. | offer × week | Retail media lead | Exposures linked to a user and a control group | Offer · Activation Event · Audience · Transaction · Acceptance Point |
| Acceptance network gaps | Areas where users' cards are declined at non-partner merchants, or where users travel far to the nearest accepting merchant. | area × month | Merchant acquisition lead | Declined attempts resolved to a place | Transaction · Acceptance Point · Place |
| Employer insight, anonymised | Adoption, use rate and satisfaction per employer, shown only in aggregate and above the minimum size — never one employee. | client × month | Account manager, Benefits & Engagement | Employers with enough users | Client · Employer (dated) · Transaction · Sign-in · Feedback |
| Use check | Before any activation or sharing: consent for the purpose is recorded, the purpose is logged, the audience or group is above the minimum size, and nothing crosses to another business line. | use × date | Data protection officer, with the asset owner | Uses checked before activation | Consent · Consent (dated) · Audience · Reference lists |

*Primary assets it reads:* Beneficiary · Card · Client Program · Client · Solution · Digital Account · Acceptance Point · Place · Recommendation · Transaction · Sign-in · Product Event · Feedback · Consent · Reference lists · Balance Snapshot · Offer · Activation Event · Audience · Basket Line.

### Infrastructure360 — Mobility

Whether our chargers work, how much they are used, whether every charge becomes the right money — and where the next ones should go.

| Complex asset | Business rule | Counted per | Owner | Coverage | Reads |
|---|---|---|---|---|---|
| Charger availability | Share of time each charging point (EVSE) is available or charging, against faulted or offline, per site and month, from every status change and its time. Offline alerts arrive as Signals. | EVSE × month | Charging operations (D13 Fleet & Telematics) | EVSEs with a status history for the whole month | EVSE · Charge Point · Charging Site · Signal · EVSE Status Change |
| Failed and short charges | Charges that ended with no energy, or in under 2 minutes, per charging point and connector. The thresholds are parameters of the rule card. | EVSE × month | Charging operations (D13 Fleet & Telematics) | Charges linked to an EVSE and a connector | Charging Session · EVSE · Connector · Published EVSE ID |
| Go-live check | A charge point goes live when: its site points to a Place; the site owner is a Client whose Legal Entity is at grade A or B; each EVSE has a published, unique ID; each connector has its standard and maximum power; a tariff is in force for its power; and the country's legal checks are done. The last condition sits outside the data and is recorded by its owner. | charge point | Charging operations, with the site owner's account manager | Charge points waiting to go live | Charge Point · Charging Site · EVSE · Connector · Place · Place (dated) · Client · Site owner (dated) · Legal Entity · Tariffs · Reference lists |
| Site use | Charges, energy delivered and occupancy (time charging against time available) per site, charging point and month. | site × month | Network manager of the business line | Charges linked to an EVSE | Charging Session · EVSE · Charge Point · Charging Site |
| Charge records ready for billing | Each charge record is closed, its energy is zero or more, a tariff was in force, Edenred's role is set and its charge token is known. Charge records are money: this gate is stricter than for analysis. | charge | Finance, with charging operations | Charges closed in the month | Charging Session · Charge Token · Charge token holder (dated) · Tariffs |
| Money reconciled, by role | Every charge ends in exactly one place, by Edenred's role: an invoice to the client (service provider), a payout to the site owner (operator), a reimbursement to the employee (home), or a settlement with a roaming partner. | charge × month | Finance | Charges matched to their money | Charging Session · Invoice · Invoice line · Site Owner Payout · Home-Charging Reimbursement · Roaming Settlement · Roaming Agreement |
| Charging revenue per site, by role | Charging revenue per site and month, by Edenred's role: invoiced to clients, and paid on the spot by card. | site × role × month | Business line management, with Finance | Charges linked to an invoice line or a card payment | Charging Session · Invoice · Invoice line · Transaction · Charging Site |
| Price against the area | Our price per kWh against our other sites in the same area and power class. Other operators' prices would need outside data, which the model does not hold. | site × power class × month | Pricing owner of the business line | Sites with a tariff in force | Tariffs · Charging Site · Place · EVSE |
| Energy cost per site | What the energy delivered cost us, per site and month, from the energy supplier's invoices. | site × month | Finance | Sites with a supplier invoice for the month | Energy Supply Invoice · Charging Site |
| Margin per site | Revenue minus energy cost, roaming fees and the site owner's share, per site and month. | site × month | Finance, with the business line | Sites with revenue, energy cost and payouts for the month | Invoice · Energy Supply Invoice · Site Owner Payout · Roaming Settlement |
| Who charges here | Share of charges and energy by Edenred's role and by who charged: our client fleets (their charge tokens), roaming drivers, or card payments on the spot. Counted only — never one driver's path. | site × month | Network manager of the business line | Charges with a known token or payment | Charging Session · Charge Token · Charge token holder (dated) · Driver · Client · Transaction |
| CO₂ avoided per client | Energy charged by a client's fleet × (emissions of the diesel it replaces − emissions of the grid at that hour in that country), from the CO₂ factors by version. Counted per client and month. | client × month | Fleet manager's report, owned by the business line | Charges resolved to a client — part of public charging is not | Charging Session · Charge Token · Charge token holder (dated) · Vehicle · Driver · Client · CO₂ factors |
| Our fleets' charging elsewhere | Energy our client fleets charge on partner networks, by area — where a site of our own would capture it. Reads roaming data only where the roaming contract allows it. | area × month | Network manager of the business line | Charges on partner networks with a known place | Charging Session · Charge Token · Charge token holder (dated) · Vehicle · Place |
| Demand with no charger | Failed start attempts and charger searches in the app, by area, where we have no charger. Counted by area only, on pseudonymous accounts. | area × month | Network manager | Searches with a known area | Product Event · Charging Session · Place |
| Site owner and host | Per site: its owner (a Client, through its Legal Entity and its grade), its Place, and the client's depot when the site is one. | site | Identity steward, with the account manager | Sites with an owner resolved to a Legal Entity | Charging Site · Site owner (dated) · Client · Legal Entity · Place (dated) · Place · Client depot · Client Unit |
| Site as a place of acceptance | Whether a charging site shares its Place with an acceptance point, or its owner's Legal Entity with a partner merchant. Shown as a link only. | site | Identity steward | Sites with a Place | Place · Legal Entity · Acceptance Point · Acceptance point at the same Place |
| Use check | Before any analysis or offer: home charging is read only with a recorded reason and never shown at an address; roaming partner data is used only where the contract allows it; drivers are counted, never followed; nothing crosses to another business line. | use × date | Data protection officer, with the asset owner | Uses checked before they run | Charging Session · Charge Token · Driver · Roaming Agreement · Reference lists |

*Primary assets it reads:* Charging Site · Charge Point · EVSE · Connector · Charging Session · Charge Token · Driver · Vehicle · Client · Legal Entity · Place · Client Unit · Acceptance Point · Signal · Transaction · Invoice · Tariffs · CO₂ factors · Reference lists · EVSE Status Change · Site Owner Payout · Home-Charging Reimbursement · Roaming Agreement · Roaming Settlement · Energy Supply Invoice · Product Event.

## 13 · Glossary — in plain words

### Sources

**System of Record (SoR)** — The one system where a kind of information is created and corrected. Copies are useful, but when they disagree, the System of Record wins. *Example:* The finance system for invoices, because that is where an invoice becomes legally valid. *Not:* A copy, even a good one — such as the view of invoices inside the CRM.

**Generic System-of-Record role** — A System of Record named by what it masters, not by its brand — Sales, Billing & subscription, Invoicing & receivables. There are 33 roles. In each country and business line, one product plays each role. *Example:* Contract management is played by the CRM in one country and by a contract tool in another. The Contract entity stays the same. *Not:* A vendor name.

**Core Issuing & Payments Platform** — Edenred's processing platform, where programs and cards are issued and every transaction happens — loads, payments, merchant acceptance and settlement. It is Paytech, in every country and both business lines. *Example:* A meal card is loaded on the 1st and used in a restaurant on the 3rd — both happen in Paytech. *Not:* Core360, which holds certified data.

### Canonical model

**Entity** — One kind of business thing, with one Edenred name that every business line recognises. The model has 60. *Example:* Client, Client Program, Transaction, Invoice, Vehicle. *Not:* A system's object name, such as Account or Lead.

**Data class** — The kind of data an entity is. A master is a thing with an identity; a document is a record with a life; an event is a fact that happened; a reference is a shared list. The class sets how the entity is kept and checked. *Example:* Client is a master, Invoice a document, Transaction an event, Price List a reference.

**Legal Entity and roles** — Every company is one Legal Entity, anchored on its tax identifier. Being a Client, a Prospect, a Partner Merchant, a Distribution Partner or an Edenred Company is a role it plays. *Example:* A supermarket chain is a Client of Mobility and a Partner Merchant of Benefits & Engagement — one Legal Entity, two roles.

**Place** — A physical location, recognised once, that sites, acceptance points and charging sites point to. *Example:* A depot that is both a client's site and a charging site. *Not:* A private home — never registered.

**Acceptance Point** — One place where our cards are accepted — the card acceptor of payment networks — with its own category code and terminals. *Example:* One restaurant of a chain, with three payment terminals.

**Canonical model** — Our common language for data, in three parts — the entities, the bundles that keep some of them together, and the contracts they must meet to be certified. One model, applied one country and one business line at a time. *Example:* Clients in two countries follow the same description, and are never mixed in one list.

**Contract (entity contract)** — What an entity's data must meet to be certified — its fields, its keys, its rules and its freshness. *Example:* A billing account has a unique number and at least one link to a client. *Not:* The commercial Contract with a client, which is an entity of its own.

**Bundle** — A few entities from one system that must arrive together to stay consistent — created, changed and closed as one, and accepted whole or not at all. Most entities travel alone. *Example:* A program and its 1,200 cards close in the same delivery, so no report shows a closed program with active cards. *Not:* A domain.

### Delivery

**Pipeline** — The channel that brings one entity's data in, in the standard shape. Built once, reused by every business unit that runs the same system. *Example:* The Billing Account pipeline written for one country is reused for the next by configuration only.

**Binding** — The translation from one product's own field names to the entity's fields. It is the only place where vendor field names are written. *Example:* The billing system's AcctNo becomes billing_account_number.

**Envelope** — The few fields every row carries to say where it comes from — system, instance, record number, country, business line, dates and run.

**External Reference** — A key that a record carries from another system. Bridges are built from them. *Example:* A billing account carries the CRM's client number; an invoice carries the client's tax identifier.

**Run and run status** — One delivery of an entity or a bundle, checked against its contract and published as certified, certified with known gaps, or not fit for use.

**Stop · Hold · Flag** — What a broken rule does. Stop — the whole run is not used and yesterday's trusted data stays. Hold — the row waits for correction. Flag — the row goes through and the number shows lower coverage.

**Risk tier (R0 · R1 · W1 · W2)** — How much care an action needs, set per action. R0: read ordinary data. R1: read personal or sensitive data, with a recorded reason. W1: a change a person confirms, easy to undo. W2: a change with real impact — money, a customer, a merge — that needs approval and can be reversed. *Example:* Reading a client's segment is R0; reading a contact's phone number is R1; reporting a data error to its owner is W1; merging two client records is W2. *Not:* A level given to a whole agent or person. The tier belongs to each action.

### Assets

**Refinement ladder** — Raw → Certified → Primary → Complex. Each step adds trust — a check, then an identity, then a rule.

**Raw** — Data as it lands from a system, before any check.

**Certified** — Data that met its contract, one system at a time. It is not yet joined with any other system. *Not:* Said of people — people earn belts and habilitations.

**Primary asset** — One trusted record per thing or per fact, with one Edenred ID, linked to every system, dated and graded. Primary assets are derived from the canonical model, not designed per question. *Example:* Maison Lemaire's four records in four systems become client 000184.

**Resolved master** — A Primary asset for a thing with an identity — one row per client, vehicle or program, with its history.

**Bridge** — A dated link between a thing and a key that a system carries. A bridge is never overwritten — a change closes one link and opens another. *Example:* Client 000184 ↔ billing account GH-1001, since March 2024.

**Resolved event** — A fact re-keyed to Edenred IDs as of the day it happened. *Example:* A load made on 1 October, tied to client 000184 through its program.

**Anchor** — The strongest outside identifier of a thing. *Example:* The tax identifier for a company; the VIN for a vehicle. *Not:* A name or a plate — never a key.

**Identity grade (A–D)** — How sure we are that a record is one real thing. A — anchor confirmed; B — anchor present; C — two facts agree; D — one record only. The grade travels with every number.

**Identity registry** — The role, played by Core360, that decides one Legal Entity and one Place across all systems. Nothing is written back to the systems.

**Complex asset** — A trusted answer to a business question, built from Primary assets with business rules and arithmetic only. *Example:* Revenue down 8% over 12 months.

**Feature** — One column of a 360's monthly row — active status, revenue trend, cost per km.

**Rule card** — The written definition of a feature — the formula in words, the owner, the arbitrator who settles disagreements, the coverage and the expiry.

**Coverage** — The share of the population a number is certified for, shown beside it. Poor data makes an answer smaller, not later. *Example:* Revenue computed for 94% of invoices.

**360** — The most complete Complex asset about one thing — Client360, Vehicle360. It is never finished — it has an owner who keeps it up.

**Lineage** — The chain from an answer back to the systems it comes from — built backwards, from the question to the Systems of Record.

### Reference data

**Reference-data register** — The single home of every internal pick list — segment, reason codes, statuses. Systems copy the lists; they never edit them.

**Edenred Reference Framework** — The pick lists we compare across countries and business lines, governed in three tiers — one group list, a group frame with local detail, or a local list mapped to the group. *Example:* One country's "Perdido — precio" and another country's "Churn — concorrência" both map to lost · price or lost · competitor.

**Crosswalk** — The mapping from a system's local codes to the group codes. *Example:* The platform's product code TR-GIFT-02 maps to the solution family gift.

### Organisation

**Domain** — One of 13 areas of the business that owns the meaning of its entities. Always written with its code and name. *Example:* D11 Customer & Service.

**Core360** — The certified core of EDP 360, where Certified, Primary and Complex assets live and where identity is decided. *Not:* The Core Issuing & Payments Platform.

