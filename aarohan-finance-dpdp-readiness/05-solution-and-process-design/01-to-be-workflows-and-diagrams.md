# TO-BE Process Workflows and System Context Diagrams

**Document ID:** DOC-05-01  
**Version:** 1.0  
**Status:** Proposed Target Design (Not Implemented)  

---

## 1. Proposed System Context (`SOL-01` – `SOL-08`)

```mermaid
flowchart TB
    CUST[Borrowers & Nominees STK-11] --> APP[Aarohan QuickLoan & Web Portal]
    CUST --> CM[Registered Consent Managers Rule 4]
    LSP[8 LSPs & Recovery Partners STK-10] --> GW[SOL-06 API Gateway & Recovery Portal]
    APP --> SOL1[SOL-01 Notice, Age-Gate & Consent Ledger]
    CM --> SOL2[SOL-02 Rule 4 CM Adapter] --> SOL1
    GW --> SOL1
    CUST --> SOL3[SOL-03 Rights & GRO Portal]
    SOL1 --> CORE[LOS / LMS / V-CIP DMS AWS Mumbai]
    SOL1 --> CRM[Marketing CRM Opt-in Filtered]
    SOL3 --> SOL4[SOL-04 Retention & Category-Based Statutory Retention Hold Engine]
    SOL4 --> CORE
    SOL4 --> CRM
    SOL5[SOL-05 AES-256, Branch DLP & >=365d SIEM] --> SOL7[SOL-07 6h/72h Breach SOAR]
    SOL7 --> REG[CERT-In / applicable RBI channel / DPBI]
    SOL8[SOL-08 SDF, DPIA & FREE-AI Hub] -.-> SOL1
```

## 2. `PROC-TOBE-01`: Onboarding Notice, `<18` Gate & Granular Consent

```mermaid
flowchart LR
    A[Applicant opens Aarohan QuickLoan] --> B[Selects Language EN/HI/MR/TA]
    B --> C[Reads Standalone Rule 3 Notice BRL-01]
    C --> D[Enters DOB/PAN -> SOL-01 Age Gate]
    D -->|Age < 18| E[Immediate HTTP 422 Reject; Zero PII Persisted BRL-14]
    D -->|Age >= 18| F[Toggles P01/P02 Mandatory vs P03/P04 Optional OFF by default]
    F --> G[Immutable JSON Consent Receipt -> V-CIP/LOS + KFS]
```

## 3. `PROC-TOBE-02`: Data Principal Rights & Dual-SLA GRO Workflow

```mermaid
flowchart LR
    U[Borrower / Nominee / CM] --> P[SOL-03 Rights Portal / SOL-02]
    P --> AUTH{OTP + PAN/Loan Auth}
    AUTH -->|Pass| T{Request Type}
    T -->|Withdraw| W[Update Ledger -> Block CRM + LSP Webhook <60s]
    T -->|Access Sec 11| AC[Return Data Summary + Processor List]
    T -->|Correct Sec 12| CR[OVD Verify -> Atomic LOS/LMS Update -> CKYCR/CICRA Sync]
    T -->|Grievance| GR[15d Target / 30d Hard Cap + DPBI Escalation Link]
```

## 4. `PROC-TOBE-03`: Unified 6h CERT-In (RBI reporting per applicable direction) & 72h DPBI Breach Response

```mermaid
sequenceDiagram
    participant SIEM as "SOL-05 SIEM (>=365d Logs)"
    participant SOAR as SOL-07 Breach Orchestrator
    participant CISO as CISO & Privacy Lead
    participant CERT as CERT-In / Applicable RBI Channel
    participant DPBI as DPBI & Data Principals

    SIEM->>SOAR: Confirm Breach T0 (Zero Materiality Threshold)
    SOAR->>CISO: Start 6h CERT-In + 72h DPBI Clocks
    CISO->>CERT: File CERT-In (<=6h if reportable) & RBI Report (per direction)
    CISO->>DPBI: Immediate Intimation (<=24h Internal Target)
    SOAR->>DPBI: Detailed DPBI Report <=72h + Direct User Notices
```
