# Solution Alternatives, Trade-Off Analysis, and Recommendation

**Document ID:** DOC-05-06  
**Version:** 1.0  
**Status:** Proposed Architectural Recommendation (`DEC-02`)  

---

## 1. Options Evaluated Ahead of 13 May 2027

| Criterion | Option A: 100% Custom In-House Build | Option B: Pure Generic Off-the-Shelf SaaS CMP | Option C: **Hybrid Decoupled Privacy Layer** *(Recommended)* |
|---|---|---|---|
| **Architecture Summary** | Build Notice CMS, Consent Ledger, CM Adapter, Rights Portal, Retention Engine, and Breach SOAR completely in-house. | Procure a generic SaaS Consent Management Platform (CMP) and rely on out-of-box workflows. | License an India-hosted SaaS Notice/Consent & CM core (`SOL-01`/`SOL-02`) + build lightweight custom NBFC **Category-Based Statutory Retention Hold, Recovery Gate & 6h/72h Breach Orchestrator** (`SOL-03`/`04`/`06`/`07`). |
| **Timeline Fit (5 Months to 13 May 2027)** | **High Risk (7–9 mos):** Likely misses statutory deadline (`RSK-02`). | **Fast (2–3 mos):** Ready early for notices, weak elsewhere. | **Optimal (3.5–4 mos):** Parallelizes SaaS config with focused NBFC orchestration build. |
| **NBFC / RBI / PMLA Fit** | High once built, but heavy engineering load. | **Poor:** Lacks category-based statutory retention controls, CICRA/CKYCR integration, RE DLA reporting-evidence checks and configurable incident-notification workflows. | **High:** Custom middleware can support category-based retention, lawful-basis decisions, credit-information workflows and applicable RBI Digital Lending controls, subject to legal validation. |
| **Rule 4 CM Readiness** | High ongoing maintenance as DPBI specs evolve. | **Strong:** SaaS vendor absorbs Rule 4 schema changes. | **Strong:** SaaS CMP core manages Rule 4 updates via `SOL-02`. |
| **Total Cost & Risk** | Highest engineering cost & schedule risk. | Low licence cost, high compliance-gap workaround risk. | **Balanced:** Predictable SaaS subscription + contained custom scope. |
| **Decision** | **Rejected** | **Rejected** | **Recommended (`DEC-02`)** |
