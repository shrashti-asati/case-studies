# Training, SOP Ownership, and BA Operating Model

**Document ID:** DOC-08-02  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Standard Operating Procedures (SOPs) & Operational Ownership

| SOP ID | SOP Title | Process Owner (`STK-*`) | Key Controls Governed |
|---|---|---|---|
| `SOP-01` | Rule 3 Notice Versioning & 8th Schedule Updates | `STK-02` (Privacy Lead) | `BRL-01`, `NFR-10` |
| `SOP-02` | Branch Paperless V-CIP Scan & Rule 11 Lawful-Guardian Verification Queue | `STK-07` (Lending Ops) | `FR-06`, `FR-15` |
| `SOP-03` | Unified DSAR, Nominee & 15-business-day internal target / conditional RB-IOS escalation threshold Grievance Handling | `STK-08` (GRO) | `BRL-06`, `BRL-08`, `BRL-12` |
| `SOP-04` | Category-Based Statutory Retention Hold & Dual-Control Bulk Purge Approval | `STK-03` (Legal) & `STK-05` (IT) | `BRL-09`, `BRL-10`, `BRL-11` |
| `SOP-05` | CERT-In 6h (where reportable), applicable RBI and DPDP Rule 7 breach playbook | `STK-04` (CISO) & `STK-02` | `BRL-13`, `FR-16` |
| `SOP-06` | LSP / Recovery Onboarding, RE DLA Reporting Evidence Check & Annual Audit | `STK-10` & `STK-03` | `BRL-15`, `FR-18`, `FR-19` |

---

## 2. Role-Based Training Plan (`TR-06`)

- **Branch & Credit Ops (`STK-07`):** Mandatory paperless V-CIP tablet upload training, ban on local PDF saves/emails, adult-only product eligibility check handling, and Rule 11 lawful-guardian verification escalation, where applicable.
- **Support & GRO (`STK-08`):** Unified Rights Portal operation, statutory partial-hold customer scripting, nominee activation verification, Day 10/Day 15 workflow alerts, and Day 25 internal early-warning escalation for applicable external timelines.
- **SecOps & IT (`STK-04`, `STK-05`):** >=2 pre-May 2027 tabletop drills for 6h/72h breach clocks, purpose-specific one-year SIEM retention where applicable alerting, and dual-control bulk purge sign-off.
- **Marketing & LSPs (`STK-10`):** Ban on dark patterns/pre-ticked boxes, real-time opt-out webhook compliance, and RBI Digital Lending Ch. IV mobile-permission bans.

---

## 3. Operational readiness actions for accountable teams

1. **Legal (`STK-03`):** Resolve `LQ-01`–`LQ-13` in `03-legal-and-regulatory-analysis/05-legal-review-and-unresolved-questions.md`; validate `REG-19` scope and approve any required contract, product-sale and customer-disclosure controls.
2. **Architecture & IT (`STK-05`, `STK-06`):** Validate the proposed consent / rights architecture, data-location assumptions, role permissions, retention enforcement and security logging against the actual target environment and legal scope.
3. **QA (`STK-09`):** Execute `TC-01`–`TC-32` in `07-uat-and-testing/03-uat-test-cases-and-traceability.csv` only after approved UAT entry criteria are met; retain run-level evidence and retest records.
4. **Student analytics workstream:** Phase A deliverables (synthetic dataset, SQL schema / KPI / data-quality queries, formula-driven Excel KPI workbook, query outputs and scripts) are in `06_Analytics_Workstream/` — see `06_Analytics_Workstream/README.md` and simulated results in `06_Analytics_Workstream/outputs/KPI_RESULTS.md`. The Power BI dashboard is not included (portfolio owner build); all analytics use 100% synthetic data and no production-data or real-lender KPI result is claimed.

**Readiness note:** This operating model is proposed for the fictional case. The listed roles have not accepted ownership and none of the actions is represented as completed.
