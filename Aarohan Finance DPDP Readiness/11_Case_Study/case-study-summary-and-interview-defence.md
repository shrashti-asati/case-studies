# Interview Defence Guide and Executive Portfolio Summary

**Document ID:** DOC-07-04  
**Version:** 1.1  
**Status:** Baselined (Portfolio Case Study) — amended 2026-12-17 (`CHG-04`)

---

## 1. Portfolio Summary (STAR)

- **Situation:** With DPDP Phase II (Consent Managers) active since **13 Nov 2026** and **the main Data Fiduciary obligations and rights commencing 13 May 2027**, retail NBFC *Aarohan Finance Limited* (*Aarohan QuickLoan*) faced overlapping DPDP, RBI Digital Lending 2025, PMLA / NBFC KYC recordkeeping, CICRA, and CERT-In 6-hour mandates.
- **Task:** Deliver the full BABOK-informed hybrid BA lifecycle from verified regulatory research through BRD/FRD/NFR/Business Rules/RTM, TO-BE design, UAT planning, and May 2027 transition readiness, plus a Phase A synthetic-data analytics baseline (SQL + Excel; Power BI dashboard not included).
- **Action:** Mapped 19 regulatory controls (`REG-01`–`REG-19`), 13 legal questions (`LQ-01`–`LQ-13`), 13 gaps (`GAP-01`–`GAP-13`), 11 BRs, 28 FRs, 10 NFRs, 20 Business Rules (`BRL-01`–`BRL-20`), 24 User Stories (`US-01`–`US-24`), 8 Solution Components (`SOL-01`–`SOL-08`), 16 RoPA domains (`PDI-01`–`PDI-16`), and 32 UAT cases (`TC-01`–`TC-32`). The 32-row RTM was structurally checked for defined-ID references; it remains a portfolio baseline pending stakeholder and legal review. Also built a 100% synthetic 14-table dataset, SQLite KPI / data-quality SQL (24/24 checks PASS) and a formula-driven Excel KPI workbook in `06_Analytics_Workstream/`.
- **Result:** Produced a portfolio-level BA specification with traceability and planned validation artefacts reconciling DPDP erasure with PMLA/KYC retention and credit-information reporting obligations, harmonizing conditional RB-IOS 30-day approach threshold vs. DPDP Rule 14 timelines, and recommending a low-risk Hybrid Privacy Layer (`DEC-02`). The Phase A **simulated** KPI baseline on synthetic data gave KPI-01 96.23% (NOT MET), KPI-02 98.33% (NOT MET), KPI-03 90.49% (MET), KPI-04 0 premature deletions (MET), KPI-05 0 minor PII persisted (MET), KPI-06 62.50% LSP gate pass (NOT MET; drills 2/2 PASS) — scenario outputs only, not real-lender performance.

---

## 2. Portfolio Interview Defence Q&A

1. **Q: How did you approach DPDP erasure versus statutory record retention?**  
   *A:* DPDP Act **Sec. 8(7)(a)** recognises retention required by a law in force. `BRL-09` and `SOL-04` use a record-by-record retention schedule: retain only the minimum data covered by a verified legal requirement, capture the correct trigger and expiry date, restrict secondary use, and erase/anonymize when the period ends. PMLA Sec. 12(3) has different retention triggers for identity and transaction records, so the portfolio does not assume one universal five-year timer.
2. **Q: How did you reconcile DPDP Rule 14 timelines with the conditional RBI Ombudsman approach threshold?**  
   *A:* Under the **RBI Integrated Ombudsman Scheme, 2026**, customers may generally approach the Ombudsman if the regulated entity has not replied within 30 days or the complaint remains unresolved to their satisfaction, subject to Scheme coverage and conditions. The 15-business-day target is an internal service objective. The 30-day RBI Ombudsman approach threshold applies only where RB-IOS 2026 coverage and preconditions are met; DPDP Rule 14 timelines are configured separately. This is not a universal 30-day resolution deadline.
3. **Q: Why does RBI Digital Lending Ch. IV override DPDP Sec. 16 on cross-border transfers?**  
   *A:* DPDP Act Sec. 38 states that the Act is in addition to, and not in derogation of, other laws. The project therefore assesses DPDP Sec. 16 / Rule 15 alongside the RBI Digital Lending Directions 2025 India-storage requirements, and limits the proposed control to data within the scope of the relevant RBI paragraphs (`BRL-15`, `NFR-07`).
4. **Q: Why did you include FREE-AI hooks if it is non-binding?**  
   *A:* If AFL is later notified as an SDF under Sec. 10 / Rule 13, SDF-specific statutory duties apply only if formally notified. The portfolio treats RBI FREE-AI Committee Report recommendations as a governance benchmark, not as a standalone binding requirement.
5. **Q: How did you maintain BA portfolio integrity while adding analytics?**  
   *A:* All statutes are backed by verified Gazette/RBI citations (`08_Legal_and_Regulatory_Analysis/04-regulatory-source-register.csv`), workshops are explicitly marked simulated (`00_Stakeholder_Map_Problem_Statement/02-simulated-discovery-findings.md`), unresolved legal questions are escalated (`LQ-01`–`LQ-13`), and UAT is documented as unexecuted (`07_UAT_and_Testing/02-uat-strategy-and-test-plan.md`). Phase A analytics are isolated in `06_Analytics_Workstream/` and run on a fixed-seed, **100% synthetic dataset** with explicit simulated-results disclaimers; no real borrower data is used, the Power BI dashboard is left unbuilt for a separate build, and no result is presented as a real lender's compliance or performance.
