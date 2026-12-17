# Consent and Data Principal Rights Lifecycle Specification

**Document ID:** DOC-05-03  
**Version:** 1.0  
**Status:** Proposed Target Design (Not Implemented)  

---

## 1. Proposed Architecture Components (`SOL-01` – `SOL-03`)

- **`SOL-01` Notice, Age-Gate & Consent Ledger:** Serves config-driven multilingual Rule 3 notices (`FR-01`, `FR-02`, `NFR-10`), executes pre-persistence `<18` DOB/PAN checks (`FR-06`), stores immutable JSON Consent Receipts only for purposes where consent is the approved ground and the Data Principal affirmatively opts in; records non-consent lawful-ground decisions separately and emits withdrawal events only for consent-backed purposes.
- **`SOL-02` Rule 4 Consent Manager Adapter:** Exposes signed REST endpoints accepting grant, review, and withdrawal webhooks from DPBI-registered Consent Managers (in force since **13 Nov 2026**).
- **`SOL-03` Rights & Unified GRO Portal:** OTP/PAN-authenticated customer portal + internal GRO case console handling Access (`Sec. 11`), Correction (`Sec. 12`), Erasure (`Sec. 12`), Nomination (`Sec. 14`), and 15-business-day internal target / conditional RB-IOS escalation threshold SLA timers (`BRL-12`).

---

## 2. Consent Lifecycle State Machine

```mermaid
stateDiagram-v2
    [*] --> NOTICE_DISPLAYED : Rule 3 Notice Rendered (EN/HI/MR/TA)
    NOTICE_DISPLAYED --> REJECTED_UNDERAGE : Adult-only product gate fails
    NOTICE_DISPLAYED --> NON_CONSENT_GROUND : Approved lawful ground is not consent
    NOTICE_DISPLAYED --> CONSENT_GRANTED : Affirmative opt-in where consent is approved
    CONSENT_GRANTED --> CONSENT_WITHDRAWN : 2-Tap Opt-out or valid Rule 4 CM instruction
    CONSENT_WITHDRAWN --> CONSENT_GRANTED : Fresh explicit re-consent
    CONSENT_WITHDRAWN --> EXPIRED_PURGED : Approved retention/erasure workflow (SOL-04)
    NON_CONSENT_GROUND --> NON_CONSENT_GROUND : Purpose-specific processing under approved ground
```

---

## 3. Rights Fulfilment Specifications

1. **Right of Access (`FR-08`):** Authenticated borrower receives downloadable JSON/PDF within 15d target showing PII categories, active purposes, and exact LSP/Processor identities (`BRL-07`).
2. **Right to Correction (`FR-10`):** Non-KYC preferences update immediately; KYC fields require OVD upload $\rightarrow$ Ops verification $\rightarrow$ atomic LOS/LMS/CRM commit $\rightarrow$ CKYCR and applicable Credit Information Company reporting outbox sync (`BRL-08`).
3. **Right to Erasure (`FR-12`, `FR-13`):** Evaluated by `SOL-04` Legal-Hold Engine (`DOC-05-04`) before deletion.
4. **Right to Nominate (`FR-11`):** Profile registration via OTP; activation by nominee requires GRO verification of KYC + death/incapacity certificate (`LQ-07`).
5. **Grievance Redressal (`FR-09`):** Single GRO queue with Day 10 reminder, Day 15 internal escalation and Day 25 Compliance early-warning alert for cases approaching applicable external timelines. The Day 25 alert is an internal control only; it does not guarantee resolution by 30 days or create a universal statutory deadline (`DEC-03`).


## 4. RBI Responsible Product-Sale Consent Extension (`SOL-01`; conditional `REG-19`)

For an entity and activity in scope of Chapter IIIA of the RBI NBFC Responsible Business Conduct Directions (as amended in 2026; effective 1 January 2027), extend the consent ledger beyond DPDP-purpose receipts to a product-sale evidence record. This is a separate sectoral control and does not decide the DPDP lawful ground for loan origination or credit-bureau checks.

Minimum proposed record fields: `customer_ref`, `product_sale_id`, own/third-party indicator, provider identity and disclosed AFL role, product/service identifier, terms/version, key features, fees/charges/rate, material risks, financial commitment, lock-in/exit terms, customer choice per product, affirmative action method, timestamp, channel/language, consent-record reference, and agreement-cessation date. A multi-product form must present each product separately with a customer choice; default is `No`. The customer must pass through applicable terms before giving consent.

Promotional communication permission is a separate opt-in from the product-sale record. Store the promotional-purpose evidence, channel, timestamp and unsubscribe state; suppress promotional messages without explicit opt-in and make unsubscribe simple. Preserve product-sale consent and related records until one year after the relevant product/service contract ceases, subject to any other independently applicable legal hold/retention requirement.

**Applicability gate:** Compliance must determine whether AFL and each product activity fall within Chapter IIIA before treating this design as mandatory. The project does not infer that all LSPs are DSAs/DMAs; classify each partner by its actual sales/marketing function. See `FR-23`, `BRL-20`, `US-19`, `TC-27` and `TC-28`.
