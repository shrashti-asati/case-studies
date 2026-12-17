# Implementation Roadmap and Operational Readiness Plan

**Document ID:** DOC-07-01  
**Version:** 1.0  
**Status:** Proposed Roadmap (Not Executed)  
**Target Phase III Readiness Date:** 2027-05-13 (commencement date for specified Phase III provisions)  

---

## 1. Phased Roadmap (Dec 2026 – May 2027)

```mermaid
flowchart LR
    P1["Phase 1: Legal Freeze & CMP Procurement<br/>(Dec 2026 – Jan 2027)"] --> P2["Phase 2: Core Privacy & Security Build<br/>(Feb – Mar 2027)"]
    P2 --> P3["Phase 3: Remediation, Training & UAT<br/>(Apr 2027)"]
    P3 --> P4["Phase 4: Cutover Before May 13<br/>(01 – 10 May 2027)"]
    P4 --> P5["Phase 5: Hypercare & Steady State<br/>(May – Jun 2027)"]
```

| Phase | Dates | Key Milestones | Linked `TR-*` / `DEP-*` | Owner |
|---|---|---|---|---|
| **Phase 1** | Dec 2026 – Jan 2027 | Resolve `LQ-01`–`LQ-13`; finalize EN/HI/MR/TA Rule 3 notice copy; license India CMP (`DEC-02`); issue LSP DPA addenda; ban branch email PDFs; confirm RBI Chapter IIIA applicability and prepare product-specific consent, promotional opt-in/unsubscribe and DSA/DMA governance controls for the 1 Jan 2027 effective date (`REG-19`). | `TR-05`, `DEP-01`, `DEP-05` | `STK-02`, `STK-03` |
| **Phase 2** | Feb – Mar 2027 | Integrate `SOL-01`–`SOL-08`: adult-only product eligibility check, branch V-CIP/DLP (`FR-15`), purpose-specific one-year SIEM retention where applicable (`FR-17`), Category-Based Statutory Retention Hold (`FR-12`), recovery portal (`FR-19`), offshore SaaS scrub. | `TR-01`, `TR-04`, `DEP-03`, `DEP-04` | `STK-04`, `STK-05` |
| **Phase 3** | Apr 2027 | Purge/refresh ~180k CRM leads (`TR-02`); dispatch Sec. 5(2) notices (`TR-03`); run UAT (`TC-01`–`TC-32`); execute 6h/72h breach tabletop & training (`TR-06`). | `TR-02`, `TR-03`, `TR-06` | `STK-08`, `STK-09` |
| **Phase 4** | 01 – 10 May 2027 | Production cutover ahead of **13 May 2027**; verify public Rule 9 privacy/data-processing contact (DPO only where applicable) and RE DLA reporting disclosures (`FR-22`). | `TR-01` | `STK-01`, `STK-05` |
| **Phase 5** | May – Jun 2027 | 30-day hypercare; tune Rule 4 CM Adapter (`SOL-02`) and BAU governance. | `REG-04`, `REG-18` | `STK-02`, `STK-07` |

---

## 2. Cutover, Continuity & Readiness Checklist

- **Cutover Strategy:** Feature-flagged rollout of `SOL-01` across *Aarohan QuickLoan* and web portal; fail-closed enforcement on `<18` age gate and LSP DPA and RE DLA reporting-evidence API gates (`FR-06`, `FR-18`).
- **Business Continuity (`NFR-06`):** Include Consent Ledger (`SOL-01`) and Rights Portal (`SOL-03`) in half-yearly RBI NBFC Cybersecurity Directions 2026 Governance DR drills (RPO <=15 min, RTO <=4 hrs).
- **Pre-Go-Live Readiness Gate:** Legal sign-off on `LQ-01`–`LQ-13` (`DEP-01`), 8/8 LSP DPAs signed (`TR-05`), UAT 100% pass (`DOC-06-02`), 100% staff SOP training (`TR-06`), and CISO security sign-off.
