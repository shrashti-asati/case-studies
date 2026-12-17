# RAID Log (Risks, Assumptions, Issues, and Dependencies)

**Document ID:** DOC-01-05  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Risks (`RSK-01` – `RSK-10`)

| ID | Category | Risk Description | L | I | Mitigation | Owner |
|---|---|---|---|---|---|---|
| `RSK-01` | Regulatory | **PMLA/CICRA vs. DPDP Erasure Conflict:** Deleting KYC/loan/credit files on borrower erasure violates PMLA / NBFC KYC & CICRA mandates. | H | Crit | Implement `LEGAL_HOLD_ARCHIVE` (`BRL-09`, `BRL-10`) retaining statutory KYC/CICRA data while purging optional marketing/telemetry data. | `STK-02` / `STK-03` |
| `RSK-02` | Schedule | **5-Month Runway to 13 May 2027:** Delayed build misses DPDP Phase III compliance date. | H | Crit | Recommend Hybrid CMP + custom NBFC orchestrator (`DEC-02`) and prioritize Must-Haves (`TR-01`). | `STK-01` / `STK-05` |
| `RSK-03` | Third-Party | **LSP / DLA Non-Compliance:** LSPs scrape phone resources or fail to honour consent withdrawal webhooks. | H | H | Enforce RBI Digital Lending Ch. IV API checks, RE DLA reporting-evidence validation, and DPA addenda (`FR-18`, `BRL-15`). | `STK-10` / `STK-03` |
| `RSK-04` | Security | **Incomplete Breach Telemetry:** 90-day SIEM retention may be insufficient for the specifically scoped one-year Rule 6(1)(e) / Rule 8(3) categories and purposes and impair 6h/72h reporting. | M | Crit | Expand immutable SIEM & consent log retention to one year for the specifically scoped Rule 6(1)(e) / Rule 8(3) data and purposes and deploy dual-clock playbook (`FR-16`, `FR-17`). | `STK-04` |
| `RSK-05` | Regulatory | **Future SDF Notification:** Central Government later notifies AFL or NBFCs as Significant Data Fiduciaries (`Sec. 10`). | M | H | Build SDF-ready hooks (DPIA, FREE-AI explainability log, DPO visibility, audit export) upfront (`DEC-04`). | `STK-02` |
| `RSK-06` | Business | **Onboarding Drop-Off:** Layered Rule 3 notices slow *Aarohan QuickLoan* conversions. | M | M | Keep mandatory vs. optional toggles cleanly separated in progressive plain-language UI (`SR-01`). | `STK-07` |
| `RSK-07` | Legacy Data | **Pre-May 2027 Unverified Leads:** ~180k inactive CRM leads lack notice/consent receipts (`ISS-01`). | H | H | Execute pre-cutover CRM audit, purge >3-yr unconsented leads, and run Sec. 5(2) notice campaign (`TR-02`, `TR-03`). | `STK-02` / `STK-07` |
| `RSK-08` | Legal | **Unresolved Legal Interpretations:** Ambiguity on Sec. 6 vs. Sec. 7 basis or Rule 4 CM schema version. | M | M | Track formally in `LQ-01`–`LQ-13` (`02-05`) for counsel resolution prior to build freeze. | `STK-03` |
| `RSK-09` | Operational | **Dual-SLA Breach (30d RBI vs. 90d DPDP):** Support defaults to 90 days, triggering RBI Ombudsman complaints. | M | H | Enforce 15-business-day internal target plus separately configured DPDP and conditional RB-IOS clocks (`DEC-03`, `BRL-12`). | `STK-08` |
| `RSK-10` | Regulatory | **Adult-Only Product Eligibility Control:** The age check may occur after an application record is created, contrary to the fictional product policy. | L | H | Enforce pre-persistence `<18` DOB/PAN age gate rejecting prior to DB write (`BRL-14`, `FR-06`). | `STK-07` |

---

## 2. Assumptions (`ASS-01` – `ASS-10`)

| ID | Assumption | Basis / Impact if Invalidated |
|---|---|---|
| `ASS-01` | AFL is a mid-sized RBI-registered non-deposit-taking retail NBFC (~300k–350k active borrowers, ~1.2M records). | Scope/scale reference for sizing and RBI SBR governance. |
| `ASS-02` | All core LOS, LMS, DMS, and DLA databases reside in India cloud regions (Mumbai/Hyderabad). | Satisfies RBI Digital Lending Ch. IV India localization (`SRC-06`). |
| `ASS-03` | No SDF designation is assumed for fictional AFL in this case-study source set; confirm current Gazette notices before determining applicability. Credit ML model use is a separate governance consideration. | Triggers proactive SDF + FREE-AI hooks (`DEC-04`). |
| `ASS-04` | AFL retail lending products are assumed to be adult-only (18+). This is a product eligibility assumption, not a blanket DPDP prohibition on processing child data. | Justifies block-at-gate (`BRL-14`) plus a conditional Rule 11 lawful-guardian verification path where that processing occurs. |
| `ASS-05` | AFL acts as a Data Fiduciary interfacing with DPBI-registered Rule 4 Consent Managers, not a CM itself. | Avoids separate ₹2 Cr CM entity registration. |
| `ASS-06` | Rule 3 notices launch Day 1 in English + Hindi + Marathi + Tamil (extensible to all 22 Eighth Schedule languages). | Config-driven CMS templates (`NFR-08`, `NFR-10`). |
| `ASS-07` | Legacy LOS/LMS lack native purpose-granular consent receipts. | Justifies decoupled Privacy & Consent Layer (`DEC-02`). |
| `ASS-08` | Emailed recovery CSVs and branch desktop PDF scans exist in AS-IS and must be eliminated pre-May 2027. | Addressed via `FR-15`, `FR-19`, `TR-04`. |
| `ASS-09` | Underwriting uses semi-automated credit scoring models subject to RBI FREE-AI governance reference. | Logged in `FR-21` & `SOL-08` fairness/explainability checks. |
| `ASS-10` | Phase A SQL and Excel analytics are included in `06_Analytics_Workstream/` on **100% synthetic data only** (`DEC-09` / `CHG-04`); the Power BI dashboard is built separately by the portfolio owner. | Synthetic-only boundary preserves the no-real-PII position; simulated KPI results are scenario outputs, not real-lender performance. |

---

## 3. Issues (`ISS-01`–`ISS-05`) & Dependencies (`DEP-01`–`DEP-06`)

| ID | Type | Description | Resolution Path |
|---|---|---|---|
| `ISS-01` | Issue | Simulated CRM audit flagged ~180k historical leads (>3 yrs) with zero consent metadata. | Pre-cutover purge/re-consent (`TR-02`). |
| `ISS-02` | Issue | 3 of 8 LSP contracts lack DPDP processor clauses and RBI Digital Lending 2025 addenda. | Mandatory DPA Addenda (`TR-05`, `FR-18`). |
| `ISS-03` | Issue | Branch staff email scanned KYC PDFs and save local desktop copies. | Branch DLP + direct V-CIP/DMS upload (`FR-15`). |
| `ISS-04` | Issue | *Aarohan QuickLoan* uses a bundled 14-page English T&C PDF instead of Rule 3 notice. | Standalone multilingual Rule 3 UI (`FR-01`). |
| `ISS-05` | Issue | Rights & grievances tracked manually in shared Excel/email taking 18–45 days. | Unified Rights & GRO Portal (`FR-09`). |
| `DEP-01` | Dependency | Legal Counsel sign-off on `LQ-01`–`LQ-13` prior to build freeze. | Required Jan 2027 (`STK-03`). |
| `DEP-02` | Dependency | DPBI/industry Consent Manager Rule 4 JSON schema stability (effective Nov 2026). | Modular Adapter `SOL-02` (`DEC-02`). |
| `DEP-03` | Dependency | Core LOS/LMS vendor API patch for `consent_receipt_id` and `LEGAL_HOLD` flags. | Early vendor engagement in Jan 2027. |
| `DEP-04` | Dependency | SIEM storage upgrade from 90 days to one year for the specifically scoped Rule 6(1)(e) / Rule 8(3) data and purposes (`Rule 6(1)(e)` / `8(3)`). | Infra sizing in Phase 2 (`STK-04`). |
| `DEP-05` | Dependency | Legal & linguistic validation of 4 Day-1 notice languages. | Parallel track in Phase 1. |
| `DEP-06` | Dependency | Completion of LSP RE DLA reporting-evidence verification & DPA execution. | Go-live gate for `SOL-06`. |
