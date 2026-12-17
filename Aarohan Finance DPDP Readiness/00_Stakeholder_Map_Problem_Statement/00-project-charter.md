# Project Charter: Aarohan Finance Limited – DPDP Readiness Initiative

**Document ID:** DOC-01-01  
**Version:** 1.0  
**Baseline Date:** 2026-12-16  
**Target Phase III Readiness Date:** 2027-05-13 (commencement date for the specified Phase III provisions)  

> [!IMPORTANT]
> **Portfolio & Integrity Disclosure:** **Aarohan Finance Limited (AFL)** is a fictional mid-sized, RBI-registered non-deposit-taking retail NBFC in India. All departments, personas, workshops, and data flows are simulated/assumed for this self-initiated student Business Analysis portfolio case study. This repository is **not** client work, legal advice, regulatory certification, or a production implementation.

---

## 1. Organisational & Regulatory Context

**Aarohan Finance Limited (AFL)** *(assumed profile)* offers personal loans, MSME working capital loans, and consumer durable financing across India via its mobile Digital Lending App (*Aarohan QuickLoan*) and web portal, partnering with Lending Service Providers (LSPs), Credit Information Companies (CICs), KYC/V-CIP agencies, and cloud/SMS vendors.

- **Verified DPDP Phased Timeline (as of December 2026):**
  - **DPDP Act, 2023 (Act No. 22 of 2023):** Presidential assent **11 August 2023**; Gazette publication **12 August 2023** (`CG-DL-E-12082023-248045`).
  - **DPDP Rules, 2025 (`G.S.R. 846(E)`):** Notified **13 November 2025** alongside `G.S.R. 843(E)` (commencement) and `G.S.R. 844(E)` (Data Protection Board of India in NCR).
  - **Phase I (13 Nov 2025 – In Force):** DPBI establishment (`Rules 1, 2, 17–21`).
  - **Phase II (13 Nov 2026 – In Force):** Consent Manager registration & interoperability (`Rule 4`, `First Schedule`, `Sec. 6(9)`).
  - **Phase III (13 May 2027 – approximately five months from the 17 Dec 2026 baseline):** The specified Data Fiduciary obligations and rights provisions commence, including standalone notices (`Rule 3`), security safeguards and the distinct one-year retention scopes under `Rule 6(1)(e)` and `Rule 8(3)`, breach notifications (`Rule 7`), erasure/retention (`Rule 8`), children/PwD requirements (`Rules 10–12`), Rule 9 contact details, and Data Principal rights/grievance handling (`Rule 14`). SDF-only duties under `Rule 13` apply only if AFL is formally notified as an SDF. The Schedule contains penalty ceilings up to **₹250 crore**, depending on the contravention.
- **Sectoral NBFC Overlays:** **RBI (Digital Lending) Directions, 2025** (`Notification Id=12848`, issued **8 May 2025**; DLA directory **15 Jun 2025**; multi-lender LSP rules **1 Nov 2025**), **RBI (NBFC – KYC) Directions, 2025 and PMLA 2002 / applicable PML Rules** (record categories and retention triggers to be mapped clause by clause), **CICRA 2005**, **RBI FREE-AI Committee Report** (13 Aug 2025; non-binding governance benchmark), **RBI Integrated Ombudsman Scheme 2026** (30-day escalation threshold, subject to coverage), and **CERT-In** (six-hour reporting for specified incidents) plus separately assessed RBI incident reporting requirements.

---

## 2. Problem Statement

> **Problem Statement:**  
> Aarohan Finance Limited (AFL) currently collects, shares, and retains borrower and applicant personal data across *Aarohan QuickLoan*, its web portal, LOS/LMS, CRM, and external LSP/vendor ecosystems using bundled consent checkboxes, manual spreadsheet-based rights/grievance tracking, indefinite data retention, and non-standardized vendor clauses. With **DPDP Phase III substantive compliance taking effect on 13 May 2027**—and applicable **RBI Digital Lending (2025)** and **PMLA / NBFC KYC recordkeeping** obligations already active—AFL lacks standalone Rule 3 notices, Consent Manager readiness (already live since 13 Nov 2026), legally reviewed retention-aware erasure, and coordinated CERT-In, applicable RBI and DPDP Rule 7 incident-notification workflows. Without structured BA requirements and solution design before May 2027, AFL risks statutory penalties up to ₹250 crore, RBI supervisory findings, and lending disruption.

---

## 3. Business Drivers & Success Criteria

| Driver / Criterion ID | Description | Target Benchmark |
|---|---|---|
| `SC-01` | Provision-wise assessment of DPDP Act 2023, DPDP Rules 2025, and RBI/PMLA/CICRA overlaps with verified source register. | 100% mapped in `03-legal-and-regulatory-analysis/` |
| `SC-02` | Full two-way traceability (`BN` $\leftrightarrow$ `REG`/`GAP` $\leftrightarrow$ `BR` $\leftrightarrow$ `FR`/`NFR` $\leftrightarrow$ `BRL` $\leftrightarrow$ `US` $\leftrightarrow$ `SOL` $\leftrightarrow$ `TC`). | 100% coverage in `06-requirements-traceability-matrix.csv` |
| `SC-03` | Zero contradiction between DPDP erasure (`Sec. 8(7)`) and PMLA / NBFC KYC / CICRA and applicable statutory recordkeeping. | Explicit legal-hold precedence (`BRL-09`, `BRL-10`) |
| `SC-04` | Strict honesty: simulated workshops, fictional entities, unresolved legal questions, and unexecuted UAT plans clearly labelled. | 0 fabricated approvals or test results |
| `SC-05` | Analytics scope (amended by `DEC-09` / `CHG-04`): Phase A SQL + Excel deliverables included on 100% synthetic data; Power BI dashboard not included (portfolio owner build); zero real borrower data. | Simulated KPI baseline computed from synthetic dataset; 0 real-data artefacts |
