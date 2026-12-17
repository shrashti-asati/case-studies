# RBI, PMLA, CICRA, and Sectoral Regulatory Alignment

**Document ID:** DOC-02-03  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Applicable Sectoral Frameworks for AFL

| Regulation / Direction | Effective / Issue Details | Mandatory Obligations Intersecting DPDP |
|---|---|---|
| **RBI (Digital Lending) Directions, 2025** (`Notification Id=12848`) | Issued **8 May 2025**; DLA directory reporting **15 Jun 2025**; Multi-lender LSP rules **1 Nov 2025** | - **Chapter IV Data Protection:** Need-based collection with explicit borrower consent and audit trails.<br>- **Prohibited Mobile Access:** Strict ban on accessing contacts, call logs, files/media, and telephony.<br>- **India Localization:** **All lending & DLA data must be stored on servers located in India** (applies alongside DPDP Act Section 16; assess both regimes).<br>- **Transparency:** Comprehensive privacy policy, public LSP/DLA listing (CIMS), and Key Facts Statement (KFS). |
| **RBI (NBFC – KYC) Directions, 2025 & PMLA 2002 / applicable PML Rules** | Active; clause-level review required | - Apply NBFC-specific customer due diligence, record maintenance and FIU reporting requirements. Retention periods and their trigger dates must be mapped to the exact PMLA/PML Rules and RBI KYC provisions; do not collapse all record categories into one generic five-year clock. |
| **Credit Information Companies (Regulation) Act, 2005 (CICRA)** | Active | - Map credit-institution membership, furnishing, accuracy and privacy duties under CICRA and applicable RBI directions. Do not treat CICRA as a blanket override of every consent withdrawal; the lawful basis and data scope require legal/compliance validation. |
| **RBI NBFC IT Governance / IT Framework Directions (2023)** | Historical; repealed for NBFCs by the 2026 Directions, subject to savings | Retain only as historical context. Do not use the 2023 framework as the current standalone NBFC baseline. Validate continuing obligations against the 2026 Directions and applicable savings provisions. |
| **RBI NBFC Cybersecurity, Technology: Risk, Resilience and Assurance Framework Directions, 2026** (`RBI/DoS/2026-27/461`, 31 Jul 2026) | Effective immediately | Applicability depends on NBFC layer and, for Base Layer, asset size (below ₹500 crore vs. ₹500 crore and above). Includes board-approved policies, cybersecurity, audit, incident response, BCP/DR and IT outsourcing requirements. Entity classification is not established in this fictional case; applicability remains an open legal/compliance decision. |
| **RBI FREE-AI Committee Report (`ID=1306`)** | Issued **13 Aug 2025** | - Non-binding governance benchmark for **explainability, fairness, and human oversight** in automated credit underwriting models (`ASS-09`). |
| **RBI Integrated Ombudsman Scheme (RB-IOS), 2026 & CERT-In Directions, 2022** | RB-IOS 2026 effective 1 Jul 2026 | - A customer may generally approach the RBI Ombudsman where the regulated entity has not replied within 30 days or the complaint remains unresolved to the customer's satisfaction, subject to Scheme coverage and conditions. CERT-In directions prescribe six-hour reporting for specified cyber incidents. RBI incident reporting must be assessed separately under applicable RBI directions. |

---

## 2. Regulatory Conflict & Reconciliation Matrix

| Conflict Area | DPDP Provision | Sectoral Mandate | Reconciled AFL Control Rule |
|---|---|---|---|
| **Erasure vs. Statutory Record Retention** | DPDP Sec. 8(7)(a): erasure is not required where retention is necessary for compliance with a law in force. | PMLA Sec. 12(3) and applicable PML Rules / RBI NBFC KYC Directions prescribe retention for defined identity and transaction records, with different trigger dates. | **Category-based hold (`BRL-09`):** Retain only the minimum records covered by an identified legal requirement, record the exact provision and trigger date, restrict use/access, and delete or anonymize when the period expires. |
| **Withdrawal vs. Credit Reporting** | DPDP Sec. 6(4): right to withdraw consent where processing is based on consent. | CICRA 2005 and applicable RBI directions: credit-information furnishing duties, subject to statutory conditions. | **Legal-basis reconciliation (`BRL-04`, `BRL-08`):** Honour marketing opt-outs; separately document the lawful basis, purpose, data fields and retention for credit-information furnishing. Do not assume a blanket CICRA reporting basis of consent withdrawal; obtain legal/compliance approval. |
| **Cross-Border Transfers** | DPDP Act Sec. 16 / Rule 15: transfers are subject to restrictions notified by the Central Government. | RBI Digital Lending Directions, 2025 include India-location requirements for digital-lending data storage. | **Concurrent obligations (`BRL-15`):** Design for the applicable RBI India-storage requirement while separately assessing DPDP transfer restrictions and vendor/sub-processor flows. Section 38 is a non-derogation provision, not a standalone rule that every RBI obligation automatically overrides DPDP. Validate data scope and permitted exceptions against the exact RBI paragraphs. |
| **Grievance SLA** | Rule 14(3): <=90-day published response cap. | RBI Integrated Ombudsman Scheme 2026: 30-day escalation threshold. | **Strictest SLA (`DEC-03`, `BRL-12`):** Single 15-business-day target / 30-calendar-day hard cap across all DPDP & RBI tickets. |
| **Breach Notification Clock** | DPDP Rule 7: intimation without delay and detailed information within 72 hours, subject to the Rule. | CERT-In: six-hour reporting for specified cyber incidents. RBI incident reporting timelines depend on the applicable RBI directions and entity classification. | **Multi-clock SOAR (`BRL-13`):** Start parallel clocks at detection; target CERT-In filing within six hours where the incident is reportable; use an internal 24-hour target for initial DPBI intimation and track the Rule 7 72-hour detailed-information deadline. Configure any RBI notification clock only after legal/compliance confirms the applicable instrument and trigger. |


## 3. Regulatory Currency and Applicability Control (Added 17 December 2026)

RBI issued the *Reserve Bank of India (Non-Banking Financial Companies – Cybersecurity, Technology: Risk, Resilience and Assurance Framework) Directions, 2026* on 31 July 2026, effective immediately. Chapter I paragraph 3 segments applicability by NBFC layer and Base Layer asset size. Chapter VI paragraph 155 states that existing directions, instructions and guidelines relating to the IT Framework and IT Governance applicable to NBFCs stand repealed, subject to savings for prior actions, rights, liabilities and proceedings. The case study does not establish Aarohan Finance's NBFC layer or asset size; a qualified compliance/legal reviewer must determine the applicable chapter and map controls before the pack is treated as a compliance baseline. Official source: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13592&Mode=0
