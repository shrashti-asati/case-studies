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
    SOL5[SOL-05 AES-256, Branch DLP & purpose-specific one-year SIEM retention where applicable] --> SOL7[SOL-07 6h/72h Breach SOAR]
    SOL7 --> REG[CERT-In / applicable RBI channel / DPBI]
    SOL8[SOL-08 SDF, DPIA & FREE-AI Hub] -.-> SOL1
```

## 2. `PROC-TOBE-01`: Onboarding Notice, `<18` Gate & Granular Consent

```mermaid
flowchart LR
    A[Applicant opens Aarohan QuickLoan] --> B[Selects Language EN/HI/MR/TA]
    B --> C[Reads Standalone Rule 3 Notice BRL-01]
    C --> D[Enters DOB/PAN -> SOL-01 Age Gate]
    D -->|Age < 18| E[HTTP 422 product-policy rejection; no loan application record persisted BRL-14]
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
    T -->|Correct Sec 12| CR[OVD Verify -> Atomic LOS/LMS Update -> CKYCR / Credit Information Company reporting]
    T -->|Grievance| GR[15-business-day Internal Target / Regime-Specific DPDP and RB-IOS Clocks]
```

## 4. `PROC-TOBE-03`: Unified 6h CERT-In (RBI reporting per applicable direction) & 72h DPBI Breach Response

```mermaid
sequenceDiagram
    participant SIEM as SOL-05 SIEM (purpose-scoped 1y retention)
    participant SOAR as SOL-07 Breach Orchestrator
    participant CISO as CISO & Privacy Lead
    participant CERT as CERT-In
    participant RBI as Applicable RBI Incident Reporting
    participant DPBI as DPBI & Data Principals

    SIEM->>SOAR: Record personal data breach awareness T0 (DPDP: no materiality screen)
    SOAR->>CISO: Start 6h Cyber + 72h DPDP Clocks
    CISO->>CERT: File report for specified incident <=6 Hours
    CISO->>RBI: File only where separate RBI direction applies, within its confirmed timeline
    CISO->>DPBI: Intimate without delay (24h is internal target only)
    SOAR->>DPBI: Detailed information <=72h + Data Principal notices without delay
```
