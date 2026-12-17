# Vendor, Processor, Security, and Breach Control Specification (`SOL-05` – `SOL-08`)

**Document ID:** DOC-05-05  
**Version:** 1.0  
**Status:** Proposed Target Design (Not Implemented)  

---

## 1. Proposed Rule 6 & RBI NBFC Cybersecurity Directions 2026 Governance Security Controls (`SOL-05`)

- **Encryption & Masking (`NFR-01`, `FR-15`):** TLS 1.3 in transit; AES-256 at rest with KMS annual key rotation; Aadhaar, PAN and bank-account fields use field-specific masking rules. Do not reuse one mask format across identifiers: PAN is alphanumeric; Aadhaar and bank-account masking must follow their respective applicable rules and approved display policy.
- **Branch Hardening (`FR-15`):** Branch loan tablets operate in managed kiosk mode streaming KYC scans straight to encrypted DMS via V-CIP/LOS; USB exports, local disk PDF saves, and PII email attachments blocked via DLP.
- **Access & Assurance (`NFR-02`, `NFR-05`, `NFR-06`):** RBAC + MFA for internal/recovery portals; quarterly access recertification; SIEM retention is mapped separately to Rule 6(1)(e) security purposes and Rule 8(3) Seventh Schedule purposes, each for one year where applicable; append-only storage is a proposed control; half-yearly VA, annual PT, and half-yearly DR drills (RPO <=15m, RTO <=4h).

---

## 2. LSP, DLA & Processor Governance (`SOL-06`)

Mandatory API Gateway & Contractual DPA Addendum requirements (`FR-18`–`FR-20`, `BRL-15`):
1. **RBI Digital Lending 2025 Alignment:** evidence of the RE-submitted DLA reporting record/current published details (CIMS reporting is not RBI registration, authorisation or endorsement), public LSP/DLA disclosures, direct bank-to-bank fund flow, strict ban on mobile contacts/call logs/files/media access, and India-server storage for data within the scope of the Directions. Where in-scope data is processed outside India, overseas copies must be deleted and data brought back to India within 24 hours. `ap-south-1` is a proposed architecture baseline; the egress scrubber is an additional internal control.
2. **DPDP Sec. 8(1)–(2) Processor Clauses:** Process solely on AFL documented instructions; Rule 6 safeguards; zero unapproved sub-outsourcing; immediate halt/delete confirmation on withdrawal webhooks; **2-hour vendor incident notice SLA** to AFL.
3. **Recovery Portal (`FR-19`):** Replace emailed overdue CSVs (`TR-04`) with RBAC-masked view-only portal auto-revoking agent access within 15 minutes of loan regularization/closure.



### 2.1 Sales / Marketing DSA-DMA Overlay (Conditional `REG-19`)

If AFL engages a DSA/DMA for sales or marketing (including an LSP only when it performs those functions), the partner-governance workflow shall maintain pre/post-engagement due diligence, eligibility checks, required training/qualification evidence, permitted activities, periodic performance review, audit rights, a Code of Conduct and signed undertakings. The public website list shall identify the engaged agent, type, address, engagement period and products/services, with updates within seven calendar days after a change. Representatives of agents/third-party product providers at AFL premises shall be distinguishable from AFL employees where required. Classify by actual function, not contract label; do not assume every LSP is a DSA/DMA.

The proposed control also supports customer privacy, approved communication channels, approved calling/visit windows, post-sale feedback within 30 days, and complaint/refund/compensation handling for substantiated mis-selling, subject to the exact Direction and any other applicable sector-specific timelines. This section is a proposed design; confirm Chapter IIIA scope with Compliance before implementation (`LQ-13`).

---

## 3. Dual-Clock Breach Orchestrator (`SOL-07`) & SDF/FREE-AI Hub (`SOL-08`)

- **`SOL-07` (`FR-16`, `BRL-13`):** Zero-materiality breach triage from `T0`: automated **6-hour** CERT-In and the applicable RBI reporting channel timer, immediate (`<=24h` target) DPBI alert, **<=72-hour** DPBI detailed filing template, and affected Data Principal notification dispatch.
- **`SOL-08` (`FR-21`, `FR-22`, `DEC-04`):** Houses DPIA registry, credit-underwriting explainability/fairness logs aligned to **RBI FREE-AI Committee Report recommendations**, independent audit evidence exports, and public Rule 9 business contact page identifying the DPO where applicable, or another person able to answer Data Principal questions.
