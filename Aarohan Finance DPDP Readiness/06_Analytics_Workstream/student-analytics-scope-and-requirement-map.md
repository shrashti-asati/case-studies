# Analytics Scope Definition and Requirement Map (Minimal Fresher)

**Document ID:** DOC-AH-01 | **Version:** 1.2 | **Status:** Minimal fresher executed on 100% synthetic data

> **Execution boundary (CHG-05):** Phase A analytical deliverables are included under this folder on 100% synthetic/fictional data only — 5 CSV tables, 6 simple KPI SELECT/JOIN/GROUP BY queries, 3-sheet Excel workbook (Raw_Data, Summary, Charts). The Power BI dashboard is not included and remains the portfolio owner's separate build initiative. No real borrower or customer data is used, and simulated KPI results are not evidence of any real lender's compliance, control effectiveness or performance.

> **PDI scope clarification:** This scope definition covers PDI-01 through PDI-15; PDI-16 (HR data) is deferred to a separate Phase 2 workstream and is not part of the current analytics scope.

---

## 1. Minimal Fresher Execution Summary (2026-12-17)

| Area | Deliverable | Location |
|---|---|---|
| Synthetic dataset | 5 CSV tables (applications + applicant_age, consent_withdrawals, tickets, retention_records, lsp_registry), fixed seed 20261217, snapshot 2026-12-15, 100% fictional | data/ |
| SQL | 6 simple named queries using SELECT/FROM/JOIN/GROUP BY/CASE/ROUND only | sql/02_kpi_queries.sql |
| Excel | Formula-driven workbook (3 sheets: Raw_Data, Summary, Charts with SUMIFS/COUNTIFS + simple charts) | excel/Aarohan_DPDP_KPI_Summary.xlsx |
| Dashboard | Power BI report not included in this package; build separately by portfolio owner | — |

**Simulated KPI baseline (verified against synthetic data):**

| KPI | Simulated Result | Target | Status |
|---|---|---|---|
| KPI-01 Rule 3 Notice & Consent Receipt Coverage | 96.23% (2,502 / 2,600 adult onboarding flows) | 100% | NOT MET |
| KPI-02 Opt-Out Propagation Latency | 98.33% (177 / 180 withdrawals ≤60s) | 99% | NOT MET |
| KPI-03 DSAR & Grievance SLA Adherence | 90.49% (1,303 / 1,440 closed tickets ≤15 business days) | ≥90% | MET |
| KPI-04 Statutory Retention Integrity | 0 premature deletions | 0 | MET |
| KPI-05 Adult-Only Eligibility Gate Effectiveness | 0 minor PII persisted (aggregates only) | 0 | MET |
| KPI-06 LSP Gate & Breach Drill Readiness | 62.50% (5 / 8 active LSPs pass compliance gate) | 100% | NOT MET |

**Reading notes:** KPI-03 meets overall while DPDP_RULE14 segment is 89.02% (just below target); KPI-06 misses because 3 of 8 active LSPs fail one or more gate conditions. All data is synthetic and all results are scenario outputs, not real-lender performance.

---

## 2. KPI Query Reference

See `sql/02_kpi_queries.sql` for the 6 simple queries. No 24-check DQ file, no supplemental queries, no monthly trends, no incident clocks, no backlog aging — the minimal fresher package includes only the 6 headline KPI queries.

---

## 3. Honest Labelling (condensed)

- All data is synthetic/fictional for `Aarohan Finance Limited`; IDs are pseudonymous synthetic keys.
- The 15-business-day DSAR target is an internal service objective (`BRL-12`); DPDP Rule 14 and conditional RB-IOS 2026 regimes require legal validation.
- Retention months are illustrative for the scenario and are not legal advice; `LQ-03` remains open. `P01`/`P02` lawful-ground status remains pending (`LQ-01`); only consent-backed optional purposes `P03`/`P04` generate consent receipt/opt-in metrics.
- Snapshot date 2026-12-15; facts use a Jan–Nov 2026 onboarding window.
- This analytics workstream is separate from UAT and does not claim production implementation, legal advice or compliance certification.

---

## 4. Change Control

- **CHG-05** (2026-12-17): Simplified Phase A analytics from 14-table package to **Minimal fresher** level — 5 tables, 6 KPI queries, 3-sheet Excel workbook. Removed: 14-table dataset, 24-check DQ file, Python scripts, 28 outputs, supplemental CSVs, 25-sheet workbook. KPI baseline numbers preserved (96.23, 98.33, 90.49, 0, 0, 62.50). Documentation rewritten: `CHG-05` supersedes `DEC-09`/`CHG-04` scope; `DEC-10` optionally records the scope simplification.
- **DEC-09** / **CHG-04** (earlier): Added Phase A analytics under strict exclusion framework; Power BI dashboard handoff notes.
- **DEC-10** (optional): Scope simplification to minimal fresher level (this change).
