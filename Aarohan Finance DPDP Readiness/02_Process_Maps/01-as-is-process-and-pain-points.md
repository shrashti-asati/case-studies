# AS-IS Process Maps and Pain Points

**Document ID:** DOC-03-03  
**Version:** 1.0  
**Status:** Simulated Current State  

---

## 1. AS-IS Workflows (`PROC-ASIS-01` – `PROC-ASIS-04`)

### `PROC-ASIS-01`: Onboarding, Notice & KYC
```mermaid
flowchart LR
    A[Applicant on Aarohan QuickLoan / LSP DLA / Branch] --> B[Enters Name, Phone, PAN, DOB -> Saved to CRM Immediately]
    B --> C[Single Bundled Checkbox: 14-Pg English T&C PDF]
    C --> D{Channel?}
    D -->|Digital| E[V-CIP / e-KYC uploaded to LOS]
    D -->|Branch| F[Paper KYC scanned & emailed; local PC copy remains]
    E --> G[Underwriting + CIC Pull]
    F --> G
    G --> H{>=18 & Eligible?}
    H -->|No| I[Rejected; PII remains in CRM indefinitely]
    H -->|Yes| J[Disbursed; boolean consent=Y stored]
```

### `PROC-ASIS-02`: LSP Lead Sharing & Collections Recovery
```mermaid
flowchart LR
    A[LSP DLA collects lead] --> B[Pushes JSON/CSV to AFL CRM without consent receipt]
    B --> C[Loan booked in LMS]
    C --> D{>60 DPD Overdue?}
    D -->|Yes| E[Ops exports overdue Excel -> Emailed w/ static password to Agency]
    E --> F[No automated access revocation on loan closure]
```

### `PROC-ASIS-03`: DSAR & Grievance Handling
```mermaid
flowchart TB
    A[Customer emails/calls for Opt-out, Correction, or Erasure] --> B[Logged in shared Excel sheet]
    B --> C{Request Type}
    C -->|Opt-out| D[Manual CRM flag after 5-10d; LSPs never notified]
    C -->|Erasure| E[Ad-hoc IT email; stalls over PMLA / NBFC KYC rule confusion]
    C -->|Complaint| F[18-45 day manual resolution -> may exceed the conditional RBI Ombudsman approach threshold]
```

### `PROC-ASIS-04`: Breach Response & Retention
```mermaid
flowchart LR
    A[Security Incident] --> B[CERT-In only playbook; no 72h DPBI or user templates]
    C[Closed Loans / Old Leads] --> D[Retained actively forever; SIEM logs purged at 90 days]
```

---

## 2. Simulated Pain Points (`PP-01` – `PP-10`)

| ID | Area | Pain Point Description (Simulated) | Statutory / Business Exposure |
|---|---|---|---|
| `PP-01` | Onboarding Notice | Bundled 14-page English PDF instead of standalone multilingual Rule 3 notice. | DPDP Sec. 5, Rule 3 (up to ₹50 Cr). |
| `PP-02` | Consent Withdrawal | No self-service opt-out; withdrawal requires email & takes days; LSPs still call. | DPDP Sec. 6(4), 6(6). |
| `PP-03` | Legacy CRM Leads | ~180k inactive leads >3 yrs old with zero notice/consent provenance (`ISS-01`). | Unlawful post-May 2027 marketing. |
| `PP-04` | PMLA vs. Erasure | IT/Ops lack rules distinguishing PMLA / NBFC KYC holds from purgeable optional PII. | PMLA Sec. 12 vs. DPDP Sec. 12 clash. |
| `PP-05` | Manual DSAR & SLA | Shared Excel & manual DB edits take 18–45 days; no Sec. 14 nominee flow. | May trigger an Ombudsman approach where RB-IOS 2026 coverage and preconditions are met. |
| `PP-06` | Branch KYC Sprawl | Scanned Aadhaar/PAN PDFs emailed and cached on branch PCs (`ISS-03`). | High breach risk (Sec. 8(5): up to ₹250 Cr). |
| `PP-07` | Unsecured LSP/Recovery | Emailed overdue CSVs; 3 LSPs missing DPAs; legacy DLA mobile permissions. | DPDP Sec. 8(1)–(2) & RBI Digital Lending Ch. IV. |
| `PP-08` | Short SIEM Logs | 90-day SIEM retention may be insufficient for specific data categories and purposes covered by Rule 6(1)(e) or Rule 8(3); scope requires mapping. | Potential audit/forensic-readiness gap pending data-purpose classification. |
| `PP-09` | Siloed Breach IR | Playbook lacks CERT-In six-hour reporting (where applicable), RBI notification per applicable direction, and DPBI Rule 7 clocks. | Sec. 8(6) / Rule 7 (up to ₹200 Cr). |
| `PP-10` | Adult-Only Product Eligibility Gate | In the simulated current state, the lead form is assumed to persist a lead/application record before the adult-only product eligibility check. | Product-policy control gap; separately assess Section 9 and applicable Rules if child personal data is processed. |
