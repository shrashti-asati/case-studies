# Consent and Data Principal Rights Lifecycle Specification

**Document ID:** DOC-05-03  
**Version:** 1.0  
**Status:** Proposed Target Design (Not Implemented)  

---

## 1. Proposed Architecture Components (`SOL-01` – `SOL-03`)

- **`SOL-01` Notice, Age-Gate & Consent Ledger:** Serves config-driven multilingual Rule 3 notices (`FR-01`, `FR-02`, `NFR-10`), executes pre-persistence `<18` DOB/PAN checks (`FR-06`), stores immutable JSON Consent Receipts per purpose (`P01`–`P04`), and emits withdrawal events.
- **`SOL-02` Rule 4 Consent Manager Adapter:** Exposes signed REST endpoints accepting grant, review, and withdrawal webhooks from DPBI-registered Consent Managers (in force since **13 Nov 2026**).
- **`SOL-03` Rights & Unified GRO Portal:** OTP/PAN-authenticated customer portal + internal GRO case console handling Access (`Sec. 11`), Correction (`Sec. 12`), Erasure (`Sec. 12`), Nomination (`Sec. 14`), and 15d/30d SLA timers (`BRL-12`).

---

## 2. Consent Lifecycle State Machine

```mermaid
stateDiagram-v2
    [*] --> NOTICE_DISPLAYED : Rule 3 Notice Rendered (EN/HI/MR/TA)
    NOTICE_DISPLAYED --> REJECTED_UNDERAGE : Age < 18 (Zero PII Saved)
    NOTICE_DISPLAYED --> GRANTED : Affirmative Action (P01-P04)
    GRANTED --> WITHDRAWN : 2-Tap Opt-out OR Rule 4 CM Webhook
    WITHDRAWN --> GRANTED : Fresh Explicit Re-Consent
    WITHDRAWN --> EXPIRED_PURGED : Retention Clock Ends (SOL-04)
```

---

## 3. Rights Fulfilment Specifications

1. **Right of Access (`FR-08`):** Authenticated borrower receives downloadable JSON/PDF within 15d target showing PII categories, active purposes, and exact LSP/Processor identities (`BRL-07`).
2. **Right to Correction (`FR-10`):** Non-KYC preferences update immediately; KYC fields require OVD upload $\rightarrow$ Ops verification $\rightarrow$ atomic LOS/LMS/CRM commit $\rightarrow$ CKYCR/CICRA outbox sync (`BRL-08`).
3. **Right to Erasure (`FR-12`, `FR-13`):** Evaluated by `SOL-04` Legal-Hold Engine (`DOC-05-04`) before deletion.
4. **Right to Nominate (`FR-11`):** Profile registration via OTP; activation by nominee requires GRO verification of KYC + death/incapacity certificate (`LQ-07`).
5. **Grievance Redressal (`FR-09`):** Single GRO queue with Day 10 reminder, Day 15 GRO escalation, and Day 25 Compliance alert to guarantee resolution inside **30 calendar days** (`DEC-03`).
