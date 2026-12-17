# Vendor, Processor, Security, and Breach Control Specification (`SOL-05` – `SOL-08`)

**Document ID:** DOC-05-05  
**Version:** 1.0  
**Status:** Proposed Target Design (Not Implemented)  

---

## 1. Proposed Rule 6 & RBI NBFC Cybersecurity Directions 2026ernance Security Controls (`SOL-05`)

- **Encryption & Masking (`NFR-01`, `FR-15`):** TLS 1.3 in transit; AES-256 at rest with KMS annual key rotation; Aadhaar/PAN/bank fields masked (`XXXX-XXXX-1234`) in UI and application logs.
- **Branch Hardening (`FR-15`):** Branch loan tablets operate in managed kiosk mode streaming KYC scans straight to encrypted DMS via V-CIP/LOS; USB exports, local disk PDF saves, and PII email attachments blocked via DLP.
- **Access & Assurance (`NFR-02`, `NFR-05`, `NFR-06`):** RBAC + MFA for internal/recovery portals; quarterly access recertification; append-only SIEM retained **>=365 days** (`Rule 6(1)(e)` / `8(3)`); half-yearly VA, annual PT, and half-yearly DR drills (RPO <=15m, RTO <=4h).

---

## 2. LSP, DLA & Processor Governance (`SOL-06`)

Mandatory API Gateway & Contractual DPA Addendum requirements (`FR-18`–`FR-20`, `BRL-15`):
1. **RBI Digital Lending 2025 Alignment:** Active **CIMS DLA registration ID**, public LSP listing, direct bank-to-bank fund flow, strict ban on mobile contacts/call logs/files/media access, and **100% India data residency**.
2. **DPDP Sec. 8(1)–(2) Processor Clauses:** Process solely on AFL documented instructions; Rule 6 safeguards; zero unapproved sub-outsourcing; immediate halt/delete confirmation on withdrawal webhooks; **2-hour vendor incident notice SLA** to AFL.
3. **Recovery Portal (`FR-19`):** Replace emailed overdue CSVs (`TR-04`) with RBAC-masked view-only portal auto-revoking agent access within 15 minutes of loan regularization/closure.

---

## 3. Dual-Clock Breach Orchestrator (`SOL-07`) & SDF/FREE-AI Hub (`SOL-08`)

- **`SOL-07` (`FR-16`, `BRL-13`):** Zero-materiality breach triage from `T0`: automated **6-hour** CERT-In and the applicable RBI reporting channel timer, immediate (`<=24h` target) DPBI alert, **<=72-hour** DPBI detailed filing template, and affected Data Principal notification dispatch.
- **`SOL-08` (`FR-21`, `FR-22`, `DEC-04`):** Houses DPIA registry, credit-underwriting explainability/fairness logs aligned to **RBI FREE-AI (`ID=1306`)**, independent audit evidence exports, and public Rule 9 DPO/Privacy contact pages.
