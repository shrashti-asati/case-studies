# Gap Analysis, Root Causes, and Business Needs

**Document ID:** DOC-03-04  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Business Needs & Root-Cause Hypotheses (`BN-01` – `BN-09`)

| Need ID | Business Need | Root-Cause Hypothesis (5-Whys Summary) | Linked `PP-*` |
|---|---|---|---|
| `BN-01` | Deliver standalone multilingual Rule 3 notices and granular, easily withdrawable consent before PII capture. | Legacy onboarding prioritized single-click conversion, and core LOS lacked purpose-level consent metadata (`ASS-07`). | `PP-01`, `PP-02` |
| `BN-02` | Remediate historical consent gaps and establish Rule 4 Consent Manager interoperability readiness. | Pre-DPDP lead capture stored zero provenance; Consent Manager integration only entered force Nov 2026. | `PP-03` |
| `BN-03` | Automate authenticated Data Principal rights (Access, Correction, Erasure, Nomination) and grievance handling against applicable DPDP and RBI Scheme timelines. | Manual Excel tracking across 4 siloed databases without identity-verified self-service caused 18–45 day delays. | `PP-04`, `PP-05` |
| `BN-04` | Enforce automated, category-based retention/erasure: purge optional PII while retaining only records subject to verified statutory or legal-hold requirements. | Absence of enterprise data classification separating statutory legal-hold records from marketing/telemetry PII. | `PP-03`, `PP-04` |
| `BN-05` | Enforce the assumed adult-only lending eligibility policy before creating an application record; separately assess Section 9 / Rules 10–12 if child data is processed. | Lead forms wrote raw inputs to CRM prior to DOB/PAN eligibility validation. | `PP-10` |
| `BN-06` | Enforce Rule 6 safeguards, branch paperless hardening, and one-year retention only for datasets and purposes within Rule 6(1)(e) and Rule 8(3); tamper-evident immutability is a proposed control. | Branch email scanning persisted from legacy manual ops, and SIEM storage was cost-capped at 90 days. | `PP-06`, `PP-08` |
| `BN-07` | Synchronize CERT-In reporting (six-hour deadline where applicable), separately confirmed RBI incident notifications, and DPDP Rule 7 breach communications. | Cyber IR playbook pre-dated DPDP Rule 7 and lacked automated Data Principal scoping/templates. | `PP-09` |
| `BN-08` | Govern LSPs, DLAs, recovery partners, India residency, and SDF/FREE-AI readiness via binding technical & contractual controls. | Vendor onboarding lacked RE DLA reporting-evidence / DPA API gates, and global SaaS tools bypassed India data-residency checks. | `PP-07` |
| `BN-09` | Govern own/third-party product sales, add-on consent and promotional communications under the RBI NBFC Responsible Business Conduct requirements where AFL is in scope. | Existing onboarding and cross-sell journeys were designed around conversion, without a distinct control set for product-specific explicit consent, no-dark-pattern testing and promotion opt-out evidence. | `PP-02`, `PP-07` |

---

## 2. Comprehensive Gap Analysis (`GAP-01` – `GAP-13`)

| Gap ID | Domain | AS-IS State | Target TO-BE State | Severity | Linked `REG-*` | Linked `BN-*` |
|---|---|---|---|---|---|---|
| `GAP-01` | Privacy Notice | Bundled 14-pg English PDF | Standalone multilingual Rule 3 notice (EN/HI/MR/TA) + Sec. 5(2) campaign | Critical | `REG-01`, `REG-03` | `BN-01` |
| `GAP-02` | Consent & Withdrawal | Single `Y/N` flag; manual opt-out | Purpose-granular JSON receipts; 2-tap withdrawal + LSP webhook | Critical | `REG-02` | `BN-01` |
| `GAP-03` | Legacy Leads & CM | 180k unconsented leads; no CM adapter | Pre-cutover CRM purge/refresh + Rule 4 CM REST adapter (`SOL-02`) | High | `REG-03`, `REG-04` | `BN-02` |
| `GAP-04` | Access, Correction, Nominee | Manual email + 45d SQL queries | Self-service Rights Portal (`SOL-03`) + CKYCR / Credit Information Company reporting + Sec. 14 nominee | High | `REG-05`–`REG-07` | `BN-03` |
| `GAP-05` | Grievance & Dual SLA | Shared Excel; 18–45 day delays | Unified GRO workflow with 15-business-day internal target / conditional RB-IOS approach threshold + Rule 9 contact | Critical | `REG-08` | `BN-03` |
| `GAP-06` | Erasure vs. PMLA/CICRA | Indefinite storage / deletion confusion | Category-based `LEGAL_HOLD_ARCHIVE` with approved statutory periods + optional PII purge | Critical | `REG-09`, `REG-10` | `BN-04` |
| `GAP-07` | Adult-Only Product Eligibility | Age eligibility check occurs after application record creation | Pre-persistence adult-only product eligibility check; apply Rule 11 guardian-verification steps only where personal data of a person with disability with a lawful guardian is processed | Critical | `REG-14` | `BN-05` |
| `GAP-08` | Security & Branch DLP | Emailed branch PDFs; unmasked UI | AES-256, UI masking, branch tablet direct V-CIP/DMS + DLP block | Critical | `REG-11` | `BN-06` |
| `GAP-09` | Security & Consent Logs | 90-day SIEM purge | purpose-specific one-year Rule 6(1)(e) / Rule 8(3) retention mapping with proposed tamper-evident storage | High | `REG-11`, `REG-17` | `BN-06` |
| `GAP-10` | Breach Clocks (6h / 72h) | CERT-In-only IR plan | Unified CERT-In six-hour (where reportable) and separately applicable RBI incident reporting + immediate/72h DPBI + user notice SOAR | Critical | `REG-12`, `REG-13` | `BN-07` |
| `GAP-11` | LSP, Recovery & Residency | Emailed CSVs; 3 outdated DPAs; offshore email SaaS | API-only recovery portal, DPA + RE DLA reporting-evidence gateway gate, India storage for data within RBI Digital Lending scope, and controlled overseas processing/24-hour return where applicable | Critical | `REG-15`, `REG-16` | `BN-08` |
| `GAP-12` | SDF & FREE-AI Hooks | No DPIA or AI bias log | Reusable DPIA registry, Rule 9 contact hub; DPO only where applicable and non-binding FREE-AI governance reference | Medium | `REG-18` | `BN-08` |
| `GAP-13` | Product Marketing, Cross-Sell & Add-on Conduct | Optional marketing flag exists, but there is no dedicated per-product sales/consent audit or dark-pattern test evidence | Where RBI Chapter IIIA applies: dedicated product modules; prominent product terms/risks/charges; explicit per-product consent; no preselected add-ons/dark patterns/compulsory bundling; explicit marketing opt-in and simple unsubscribe | High | `REG-19` | `BN-09` |
