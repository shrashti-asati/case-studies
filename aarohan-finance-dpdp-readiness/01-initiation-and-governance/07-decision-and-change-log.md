# Architecture, BA Decision, and Change Control Log

**Document ID:** DOC-01-07  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Decision Log (`DEC-01` – `DEC-08`)

| ID | Date | Decision | Alternatives Considered | Rationale | Approver (Simulated) |
|---|---|---|---|---|---|
| `DEC-01` | 2026-12-16 | Adopt Hybrid BABOK v3 approach (Baselined BRD/FRD/RTM + Agile Stories). | Pure Waterfall; Pure Scrum without formal RTM. | Statutory auditability requires baselined RTM; 5-month runway benefits from agile sprint delivery. | `STK-01`, `STK-02` |
| `DEC-02` | 2026-12-16 | Select **Option C: Hybrid Decoupled Privacy Layer** (India SaaS CMP core + custom NBFC Legal-Hold & Breach Orchestrator). | Option A (100% Custom Build); Option B (Generic SaaS CMP only). | Custom misses May 2027 (`RSK-02`); generic SaaS may lack category-based PMLA / NBFC KYC retention, credit-information integration and configurable incident-notification workflows. | `STK-05`, `STK-06` |
| `DEC-03` | 2026-12-16 | Harmonize grievance/DSAR SLA to **15 business days target / 30 calendar days hard cap**. | Separate 90-day DPDP SLA vs. 30-day RBI Ombudsman SLA. | Prevents 30-day RBI Ombudsman escalations while comfortably meeting Rule 14's <=90-day statutory ceiling. | `STK-02`, `STK-08` |
| `DEC-04` | 2026-12-16 | Embed **SDF & FREE-AI Readiness Hooks** (DPIA, credit-model explainability log, DPO display) proactively. | Defer all SDF controls until notified. | Avoids emergency rework if MeitY notifies retail NBFCs as SDFs (`RSK-05`). | `STK-01`, `STK-02` |
| `DEC-05` | 2026-12-16 | Enforce **Pre-Persistence `<18` Age Gate** rather than building full parental-consent lending flows. | Build Sec. 9 verifiable parental consent for minor borrowers. | Minors cannot enter valid credit contracts; zero-persistence rejection eliminates Sec. 9 risk (`ASS-04`). | `STK-03`, `STK-07` |
| `DEC-06` | 2026-12-16 | Adopt a **category-based `LEGAL_HOLD_ARCHIVE`** preserving only records subject to verified statutory retention, with purpose/access restrictions and expiry controls, while purging optional PII. | Full delete on request; Indefinite active retention. | Supports DPDP Sec. 8(7)(a) and applicable PMLA / NBFC KYC / CICRA obligations, subject to record-level legal validation. | `STK-03`, `STK-04` |
| `DEC-07` | 2026-12-16 | Launch Rule 3 notices in **English + Hindi + Marathi + Tamil** Day 1 via metadata CMS supporting all 22 Eighth Schedule languages. | English only; All 22 languages Day 1. | Balances Sec. 5(3) statutory access with realistic pre-May 2027 translation readiness. | `STK-02`, `STK-07` |
| `DEC-08` | 2026-12-16 | Exclude SQL/Excel/Power BI execution; document handoff in `analytics-handoff/01-analytics-scope-handoff-note.md`. | Build SQL/Power BI inside BA repo. | Strict compliance with Section 2 analytics exclusion boundary. | Portfolio Owner |

---

## 2. Change Log (`CHG-01` – `CHG-03`)

| ID | Date | Scope Affected | Summary of Change | Status |
|---|---|---|---|---|
| `CHG-01` | 2026-12-16 | Full Repository (`01`–`07` + `analytics-handoff`) | Initial v1.0 baseline built from scratch to exact locked folder schema and `CC-BY-4.0` licence. | Baselined |
| `CHG-02` | 2026-12-16 | `02-regulatory-and-domain-research/*` | Incorporated verified `G.S.R. 843(E)/844(E)/846(E)` dates, RBI Digital Lending `Notification Id=12848`, CICRA 2005, and RBI FREE-AI `ID=1306`. | Applied in `v1.0` |
| `CHG-03` | 2026-12-16 | `04-requirements-engineering/*`, `06-validation-and-uat/*` | Programmatic cross-reference audit confirming 100% ID parity across RTM, UAT CSV, and Markdown specs. | Verified in `v1.0` |
