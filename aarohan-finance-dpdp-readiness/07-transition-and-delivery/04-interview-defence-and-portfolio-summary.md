# Interview Defence Guide and Executive Portfolio Summary

**Document ID:** DOC-07-04  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Portfolio Summary (STAR)

- **Situation:** With DPDP Phase II (Consent Managers) active since **13 Nov 2026** and **Phase III full compliance arriving 13 May 2027**, retail NBFC *Aarohan Finance Limited* (*Aarohan QuickLoan*) faced overlapping DPDP, RBI Digital Lending 2025, PMLA / NBFC KYC recordkeeping, CICRA, and CERT-In 6-hour mandates.
- **Task:** Deliver the full non-analytical BABOK® v3 lifecycle from verified regulatory research through BRD/FRD/NFR/Business Rules/RTM, TO-BE design, UAT planning, and May 2027 transition readiness.
- **Action:** Mapped 18 obligations (`REG-01`–`REG-18`), 12 legal questions (`LQ-01`–`LQ-12`), 12 gaps (`GAP-01`–`GAP-12`), 10 BRs, 22 FRs, 10 NFRs, 16 Business Rules, 14 User Stories, 8 Solution Components (`SOL-01`–`SOL-08`), 16 RoPA domains (`PDI-01`–`PDI-16`), and 24 UAT cases (`TC-01`–`TC-24`) with 100% two-way traceability.
- **Result:** Produced an audited, implementation-ready BA specification reconciling DPDP erasure with PMLA/KYC retention and credit-information reporting obligations, harmonizing 30d RBI vs. <=90d DPDP grievance SLAs, and recommending a low-risk Hybrid Privacy Layer (`DEC-02`).

---

## 2. Portfolio Interview Defence Q&A

1. **Q: How did you approach DPDP erasure versus statutory record retention?**  
   *A:* DPDP Act **Sec. 8(7)(a)** recognises retention required by a law in force. `BRL-09` and `SOL-04` use a record-by-record retention schedule: retain only the minimum data covered by a verified legal requirement, capture the correct trigger and expiry date, restrict secondary use, and erase/anonymize when the period ends. PMLA Sec. 12(3) has different retention triggers for identity and transaction records, so the portfolio does not assume one universal five-year timer.
2. **Q: Why set a 30-day grievance cap when DPDP Rule 14(3) permits up to 90 days?**  
   *A:* Under the **RBI Integrated Ombudsman Scheme, 2026**, customers may generally approach the Ombudsman if the regulated entity has not replied within 30 days or the complaint remains unresolved to their satisfaction, subject to Scheme coverage and conditions. Harmonizing on a 15-day target / 30-day hard cap (`DEC-03`, `BRL-12`) satisfies both RBI and DPDP simultaneously.
3. **Q: Why does RBI Digital Lending Ch. IV override DPDP Sec. 16 on cross-border transfers?**  
   *A:* DPDP Act Sec. 38 states that the Act is in addition to, and not in derogation of, other laws. The project therefore assesses DPDP Sec. 16 / Rule 15 alongside the RBI Digital Lending Directions 2025 India-storage requirements, and limits the proposed control to data within the scope of the relevant RBI paragraphs (`BRL-15`, `NFR-07`).
4. **Q: Why did you include FREE-AI hooks if it is non-binding?**  
   *A:* If AFL is later notified as an SDF under Sec. 10 / Rule 13, algorithmic fairness & risk assessments become mandatory. Adding lightweight model explainability logs (`RBI FREE-AI ID=1306`) upfront in `SOL-08` (`DEC-04`) prevents emergency rework.
5. **Q: How did you maintain BA portfolio integrity without fabricating data or executing analytics?**  
   *A:* All statutes are backed by verified Gazette/RBI citations (`02-04`), workshops are explicitly marked simulated (`03-02`), unresolved legal questions are escalated (`LQ-01`–`LQ-12`), UAT is documented as unexecuted (`06-02`), and analytics remain strictly separated (`analytics-handoff/`).
