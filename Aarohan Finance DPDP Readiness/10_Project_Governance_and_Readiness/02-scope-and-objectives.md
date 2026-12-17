# Scope, Objectives, and Exclusions

**Document ID:** DOC-01-02  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Strategic Project Objectives

1. **Regulatory Reconciliation:** Harmonize DPDP Act 2023 / Rules 2025 with RBI Digital Lending Directions 2025, PMLA 2002, CICRA 2005, CERT-In six-hour reporting for specified incidents and RBI Ombudsman escalation conditions under RB-IOS 2026 ahead of **13 May 2027**.
2. **Current-State Discovery & Gap Diagnosis:** Document simulated AS-IS data flows across *Aarohan QuickLoan*, web portal, LOS/LMS, CRM, and LSPs to isolate root causes and compliance gaps (`GAP-01`–`GAP-13`).
3. **Requirements Engineering:** Specify testable, atomic, prioritized BRD, FRD, NFRs, Business Rules, User Stories, and a 100% linked RTM (`05-requirements-engineering/`).
4. **Target Process & Solution Design:** Architect TO-BE workflows, Personal Data Inventory (RoPA), Consent & Rights lifecycle, category-based statutory retention and legal-hold specifications, vendor/security controls, and build-vs-buy options (`06-solution-and-process-design/`).
5. **Validation & Transition Planning:** Deliver RADD quality checks, UAT strategy & test register (plan only), phased roadmap to May 2027, SOP/training operating readiness, and analytics scope definition (`06-*`, `07-*`, `analytics-scope definition/`).

---

## 2. In-Scope vs. Out-of-Scope Boundaries

| Dimension | In-Scope | Out-of-Scope / Excluded |
|---|---|---|
| **Products & Channels** | Personal loans, MSME working capital, consumer durable financing via *Aarohan QuickLoan* app, web portal, and LSP DLAs. | Corporate treasury, institutional wholesale lending, and non-Indian subsidiaries (none assumed). |
| **Data Principals** | Retail/MSME borrowers, loan applicants, co-applicants, guarantors, and DPDP nominees (`Sec. 14`). | Deep-dive HRMS/payroll redesign (employee data flagged in RoPA only; deferred to HR Phase 2). |
| **Ecosystem & Vendors** | LSPs, Digital Lending Apps (DLAs), KYC/V-CIP agencies, CICs, Account Aggregators, cloud & SMS vendors. | Unrelated corporate facilities/procurement vendors without borrower PII access. |
| **BA Lifecycle** | Initiation, regulatory research, simulated discovery, BRD/FRD/NFR/Rules/Stories/RTM, TO-BE design, UAT planning, transition readiness. | Software coding/deployment, formal legal opinions (`LQ-*` logged for counsel), and live UAT execution. |
| **Data & BI Analytics** | Future evaluation KPI criteria (`07-03`) and `09-student-analytics-workstream/01-student-analytics-scope-and-requirement-map.md`. | **SQL queries, Excel analytical workbooks, Power BI `.pbix` dashboards, synthetic raw datasets, and KPI calculations (Strictly Excluded).** |
