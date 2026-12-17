# Functional Requirements Document (FRD)

**Document ID:** DOC-04-02  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## Functional Requirements (`FR-01` – `FR-22`)

### Group A: Notices, Consent Lifecycle & Age Gate (`BR-01`–`BR-03`)

| FR ID | Linked `BR-*` | Title | Functional Specification | Linked `BRL-*` | Priority |
|---|---|---|---|---|---|
| `FR-01` | `BR-01` | Standalone Rule 3 Notice Screen | *Aarohan QuickLoan*, web portal, and branch tablet UI shall display a standalone, plain-language Rule 3 notice prior to persisting PII, listing itemized data fields, specific purposes, withdrawal mechanism, DPO contact, and DPBI complaint info (unbundled from T&Cs/KFS). | `BRL-01` | Must Have |
| `FR-02` | `BR-01` | Multilingual Versioned Notice Service | The Notice Service (`SOL-01`) shall serve notices in English, Hindi, Marathi, and Tamil (extensible to 22 Eighth Schedule languages), logging `notice_version_id` and `language_code` per consent event. | `BRL-01` | Must Have |
| `FR-03` | `BR-01` | Sec. 5(2) Retrospective Notice Batch | The system shall dispatch itemized Rule 3 notices via SMS/email/in-app banner to pre-May 2027 active borrowers (`TR-03`), logging delivery and acknowledgement timestamps without interrupting loan servicing. | `BRL-02` | Must Have |
| `FR-04` | `BR-02` | Purpose-Granular Consent Receipt Capture | The Consent Ledger (`SOL-01`) shall capture unticked-by-default affirmative consent per purpose (`P01_LOAN_ORIGINATION_KYC`, `P02_CREDIT_BUREAU_CHECK`, `P03_MARKETING_PROMO`, `P04_PARTNER_CROSS_SELL`) and store an immutable JSON Consent Receipt (`consent_id`, timestamp, notice version, purpose list). | `BRL-02`, `BRL-03` | Must Have |
| `FR-05` | `BR-02` | Self-Service Withdrawal & LSP Sync | Borrowers shall withdraw optional consents in <=2 taps via the Preference Centre; status shall flip immediately to `WITHDRAWN`, suppress CRM campaigns, and fire signed withdrawal webhooks to linked LSPs within 60 seconds. | `BRL-03`, `BRL-04` | Must Have |
| `FR-06` | `BR-03` | Pre-Persistence `<18` Gate & PwD Queue | Onboarding APIs shall validate DOB/PAN age *before* CRM/LOS database write. Applicants `<18` shall be rejected immediately with zero PII stored (`BRL-14`); Rule 11 PwD lawful-guardian cases shall route to a verified branch legal queue. | `BRL-14` | Must Have |
| `FR-07` | `BR-02` | Rule 4 Consent Manager Adapter | `SOL-02` shall expose a REST adapter ingesting signed consent grant, review, and withdrawal payloads from DPBI-registered Consent Managers (`Sec. 6(9)`). | `BRL-05` | Should Have |

### Group B: Data Principal Rights & Grievance Redressal (`BR-04`–`BR-05`)

| FR ID | Linked `BR-*` | Title | Functional Specification | Linked `BRL-*` | Priority |
|---|---|---|---|---|---|
| `FR-08` | `BR-04` | Sec. 11 Data Access Summary | Authenticated borrowers (`SOL-03`) shall request and download a PDF/JSON summary of personal data categories processed, active purposes, and exact Processor/LSP identities. | `BRL-06`, `BRL-07` | Must Have |
| `FR-09` | `BR-05` | Unified Rights & GRO SLA Workflow | `SOL-03` shall log all DSARs & complaints across channels, classify type (`ACCESS`, `CORRECTION`, `ERASURE`, `NOMINATION`, `GRIEVANCE_DPDP`, `GRIEVANCE_RBI`), and trigger automated SLA alerts at Day 10, Day 15 (target), and Day 25 (30-day hard cap). | `BRL-12` | Must Have |
| `FR-10` | `BR-04` | KYC/Profile Correction & CICRA/CKYCR Sync | Verified correction requests (requiring OVD proof for KYC attributes) shall update LOS, LMS, and CRM atomically and queue CKYCR & CICRA credit bureau updates (`LQ-09`). | `BRL-08` | Must Have |
| `FR-11` | `BR-04` | Sec. 14 Right to Nominate Workflow | Borrowers shall register/update a DPDP nominee in profile settings; nominee activation requests shall require GRO verification of nominee KYC + death/incapacity certificate (`LQ-07`). | `BRL-06` | Must Have |

### Group C: Retention, Legal Hold & Erasure (`BR-06`)

| FR ID | Linked `BR-*` | Title | Functional Specification | Linked `BRL-*` | Priority |
|---|---|---|---|---|---|
| `FR-12` | `BR-06` | Category-Based Statutory Retention and Legal-Hold Engine | Before any erasure/purge, `SOL-04` shall evaluate the approved record-class retention schedule, documented lawful basis, applicable PMLA / NBFC KYC requirements, credit-information obligations and any specific legal/court hold (`BRL-09`, `BRL-10`). An active-loan flag alone shall not create a blanket retention hold. | `BRL-09`, `BRL-10` | Must Have |
| `FR-13` | `BR-06` | Cascading Erasure & Partial-Hold Certificate | `SOL-04` shall hard-delete/anonymize non-statutory optional PII (marketing tags, telemetry, non-dispute audio) across CRM/LSPs and issue a timestamped Erasure or Partial-Hold Certificate stating the approved legal basis, retained data categories, applicable trigger and scheduled review/expiry date. | `BRL-09`, `BRL-11` | Must Have |
| `FR-14` | `BR-06` | Automated Scheduled Expiry Purge | Daily batch jobs shall purge unconverted leads only after the approved inactivity period and purge archived records only after their record-class-specific statutory retention period and any applicable legal hold have expired, subject to dual-control bulk-delete approval. | `BRL-11` | Must Have |

### Group D: Security, Breach Orchestration & Audit (`BR-07`–`BR-08`)

| FR ID | Linked `BR-*` | Title | Functional Specification | Linked `BRL-*` | Priority |
|---|---|---|---|---|---|
| `FR-15` | `BR-07` | Encryption, Masking & Branch V-CIP DLP | Aadhaar/PAN/bank numbers shall be encrypted at rest (AES-256) and masked in UI/logs; branch tablets shall stream KYC scans directly to encrypted DMS, blocking local saves and email attachments (`ISS-03`). | `BRL-16` | Must Have |
| `FR-16` | `BR-08` | Zero-Threshold Dual-Clock Breach SOAR | `SOL-07` shall track detection `T0` with zero materiality threshold: automated CERT-In deadline tracking where reportable and separately configured RBI incident reporting timelines after applicability review, immediate + 72-hr countdown for DPBI detailed report, and affected Data Principal notice dispatch. | `BRL-13` | Must Have |
| `FR-17` | `BR-07` | >=365-Day Immutable Audit & SIEM Ledger | Consent receipts, DSAR actions, legal holds, PII access and security events shall write to an append-only WORM audit store retained for at least 365 days where Rule 6(1)(e)/Rule 8(3) applies. Any longer retention must be tied to a specific record class and verified legal trigger. | `BRL-16` | Must Have |

### Group E: LSP/Processor Governance, Residency & SDF Hooks (`BR-09`–`BR-10`)

| FR ID | Linked `BR-*` | Title | Functional Specification | Linked `BRL-*` | Priority |
|---|---|---|---|---|---|
| `FR-18` | `BR-09` | LSP DPA & RBI CIMS API Gate | `SOL-06` API Gateway shall reject inbound LSP/DLA calls unless `dpa_status = VALID`, RBI CIMS DLA ID is active, and banned mobile-permission flags are absent (`HTTP 403`). | `BRL-15` | Must Have |
| `FR-19` | `BR-09` | API-Only Recovery Portal & Auto-Revocation | Overdue borrower data (>60 DPD) shall be shared solely via RBAC-masked recovery portal (`SOL-06`), automatically revoking agency access within 15 minutes of loan regularization or closure. | `BRL-15` | Must Have |
| `FR-20` | `BR-09` | India Residency & Offshore Scrubber Gate | All borrower/DLA databases shall reside strictly on India cloud servers (`ap-south-1`), and an egress scrubber shall strip PII prior to any external SaaS call (`LQ-08`). | `BRL-15` | Must Have |
| `FR-21` | `BR-10` | SDF DPIA & RBI FREE-AI Governance Hub | `SOL-08` shall house DPIA workflows, credit-underwriting explainability/fairness logs (`FREE-AI ID=1306`), and independent audit export packs (`DEC-04`). | `BRL-16` | Should Have |
| `FR-22` | `BR-10` | Public DPO Contact & Transparency Hub | *Aarohan QuickLoan* and website shall display reachable Privacy Lead/DPO contact info (`Rule 9`), published `<=30d` SLA, LSP list (`SRC-06`), and DPBI complaint link. | `BRL-01` | Must Have |
