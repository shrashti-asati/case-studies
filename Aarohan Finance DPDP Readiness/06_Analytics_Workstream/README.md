# Aarohan Finance DPDP Readiness — Minimal Fresher Analytics

**Status:** Minimal fresher package completed | **Snapshot:** 2026-12-15 | **Data:** 100% synthetic, no real PII

## 1. Package Overview

This package provides the analytical foundation for the Aarohan Finance DPDP Readiness case study at minimal fresher level. Deliverables include 5 CSV data tables, 6 simple KPI SQL queries, and a 3-sheet Excel workbook with embedded synthetic baseline results. The Power BI dashboard is excluded from this package and remains the portfolio owner's separate build initiative.

**Synthetic data disclaimer:** All tables, identifiers, amounts, timestamps and KPI results are 100% synthetic/fictional, generated programmatically with a fixed seed for a fictional Indian NBFC scenario. No real borrower or customer data is used. Retention periods (`retention_months`) are illustrative configuration only and are not legal advice — exact periods remain subject to Legal review (`LQ-03`). `P01`/`P02` lawful-ground decisions remain pending the purpose-wise matrix (`LQ-01`) and are not marked as consent receipts.

## 2. Data Files (data/)

| File | Rows | Key Fields |
|---|---|---|
| `applications.csv` | 2,664 | `application_id`, `channel`, `applicant_age`, `consent_id`, `notice_version_id`, `decision`, `consent_compliant` |
| `consent_withdrawals.csv` | 180 | `withdrawal_id`, `withdrawal_timestamp`, `crm_suppressed_at`, `within_60s` |
| `tickets.csv` | 1,600 | `ticket_id`, `opened_at`, `closed_at`, `regime`, `within_sla` |
| `retention_records.csv` | 2,297 | `record_id`, `record_class`, `retention_months`, `expiry_date`, `premature_deletion_flag` |
| `lsp_registry.csv` | 8 | `lsp_id`, `active_flag`, `dpa_status`, `gate_pass`, `gate_reason` |

## 3. KPI SQL Queries (sql/)

- `01_schema.sql` — 5-table SQLite 3 schema with indexes
- `02_kpi_queries.sql` — 6 simple `SELECT/FROM/JOIN/GROUP BY/CASE/ROUND` queries only. No CTEs, no window functions, no deep subqueries. Results verified against synthetic baseline.

**KPI Results (synthetic, verified):**

| KPI | Metric | Target | Status |
|---|---|---|---|
| KPI-01 | 96.23% Rule 3 + Consent Coverage | 100% | NOT MET |
| KPI-02 | 98.33% Opt-Out Propagation ≤60s | 99% | NOT MET |
| KPI-03 | 90.49% DSAR SLA Adherence | ≥90% | MET |
| KPI-04 | 0 Premature Deletions | 0 | MET |
| KPI-05 | 0 Minor PII Persisted | 0 | MET |
| KPI-06 | 62.50% LSP Compliance Gate | 100% | NOT MET |

## 4. Excel Workbook (excel/)

- `Aarohan_DPDP_KPI_Summary.xlsx` — 3 sheets: `Raw_Data` (5 tables), `Summary` (KPI scorecard with embedded baseline values 96.23/98.33/90.49/0/0/62.50), `Charts` (3 simple charts via SUMIFS/COUNTIFS). No VBA, no macros. Press F9 to recalculate.

## 5. Honest Labelling

- All data is synthetic/fictional for `Aarohan Finance Limited`; IDs are pseudonymous synthetic keys.
- The 15-business-day DSAR target is an internal service objective (`BRL-12`); DPDP Rule 14 and conditional RB-IOS 2026 regimes require legal validation.
- Retention months are illustrative (`LQ-03`); `P01`/`P02` lawful-ground status remains pending (`LQ-01`); only `P03`/`P04` generate consent receipts.
- Snapshot date 2026-12-15; facts use a Jan–Nov 2026 onboarding window.

## 6. Change Control

- **CHG-05** (2026-12-17): Simplified Phase A analytics from 14-table package to Minimal fresher level — 5 tables, 6 KPI queries, 3-sheet Excel workbook. Removed: 14-table dataset, 24-check DQ file, Python scripts, 28 outputs, 25-sheet workbook. KPI baseline numbers preserved (96.23, 98.33, 90.49, 0, 0, 62.50).
- **DEC-09** / **CHG-04** (earlier): Added Phase A analytics under strict exclusion framework; Power BI dashboard handoff notes.
- **DEC-10** (optional): Scope simplification to minimal fresher level (this change).

---
<small>This package is part of the Aarohan Finance DPDP Readiness case study portfolio. All evidence is simulated on synthetic data and does not claim real-lender performance, compliance certification, or production implementation.</small>