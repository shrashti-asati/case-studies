# Scope, Objectives, and Exclusions

**Document ID:** DOC-01-02  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Strategic Project Objectives

1. **Regulatory Reconciliation:** Harmonize DPDP Act 2023 / Rules 2025 with RBI Digital Lending Directions 2025, PMLA 2002, CICRA 2005, CERT-In six-hour reporting for specified incidents and RBI Ombudsman escalation conditions under RB-IOS 2026 ahead of **13 May 2027**.
2. **Current-State Discovery & Gap Diagnosis:** Document simulated AS-IS data flows across *Aarohan QuickLoan*, web portal, LOS/LMS, CRM, and LSPs to isolate root causes and compliance gaps (`GAP-01`–`GAP-13`).
3. **Requirements Engineering:** Specify testable, atomic, prioritized BRD, FRD, NFRs, Business Rules, User Stories, and a 100% linked RTM (`01_BRD/`, `03_FRD/`, `04_RTM/`, `05_User_Stories/`).
4. **Target Process & Solution Design:** Architect TO-BE workflows, Personal Data Inventory (RoPA), Consent & Rights lifecycle, category-based statutory retention and legal-hold specifications, vendor/security controls, and build-vs-buy options (`02_Process_Maps/`, `09_Solution_Design/`).
5. **Validation & Transition Planning:** Deliver RADD quality checks, UAT strategy & test register (plan only), phased roadmap to May 2027, SOP/training operating readiness, and Phase A synthetic-data analytics (SQL + Excel; Power BI dashboard not included) (`07_UAT_and_Testing/`, `10_Project_Governance_and_Readiness/`, `06_Analytics_Workstream/`).

---

## 2. In-Scope vs. Out-of-Scope Boundaries

| Dimension | In-Scope | Out-of-Scope / Excluded |
|---|---|---|
| **Products & Channels** | Personal loans, MSME working capital, consumer durable financing via *Aarohan QuickLoan* app, web portal, and LSP DLAs. | Corporate treasury, institutional wholesale lending, and non-Indian subsidiaries (none assumed). |
| **Data Principals** | Retail/MSME borrowers, loan applicants, co-applicants, guarantors, and DPDP nominees (`Sec. 14`). | Deep-dive HRMS/payroll redesign (employee data flagged in RoPA only; deferred to HR Phase 2). |
| **Ecosystem & Vendors** | LSPs, Digital Lending Apps (DLAs), KYC/V-CIP agencies, CICs, Account Aggregators, cloud & SMS vendors. | Unrelated corporate facilities/procurement vendors without borrower PII access. |
| **BA Lifecycle** | Initiation, regulatory research, simulated discovery, BRD/FRD/NFR/Rules/Stories/RTM, TO-BE design, UAT planning, transition readiness. | Software coding/deployment, formal legal opinions (`LQ-*` logged for counsel), and live UAT execution. |
| **Data & BI Analytics** | Phase A deliverables in `06_Analytics_Workstream/` (100% synthetic dataset, SQLite schema / KPI / data-quality SQL, formula-driven Excel KPI workbook, query outputs and scripts) and evaluation KPI criteria (`10_Project_Governance_and_Readiness/03-post-implementation-evaluation-plan.md`); simulated baseline on synthetic data only (`DEC-09` / `CHG-04`). | **Power BI dashboard** (portfolio owner build — not included in Phase A); analytics on real borrower / production data; software coding, deployment, formal legal opinions and live UAT execution. |
