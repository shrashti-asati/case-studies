# Analytics Workstream — Phase A (SQL + Excel) | Synthetic Data Only

**Status:** Phase A analytical deliverables complete (v1.1, 2026-12-17) — synthetic dataset, SQL schema / KPI / data-quality scripts, formula-driven Excel KPI workbook, CSV query outputs and reproducibility scripts.
**Not included / pending:** the **Power BI dashboard** is outside Phase A and is to be built separately by the portfolio owner from the dataset and KPI definitions provided here.
**Change control:** Added under `DEC-09` / `CHG-04` in `10_Project_Governance_and_Readiness/06-decision-and-change-log.md` (amends the earlier strict analytics exclusion).

> **Synthetic data disclaimer:** Every table, identifier, amount, timestamp and KPI result in this folder is **100% synthetic / fictional**, generated programmatically with a fixed seed for a fictional Indian NBFC scenario. It contains **no real borrower or customer data** and is **not evidence of any real lender's compliance, control effectiveness or business performance**. Retention periods (`retention_months`) are **illustrative configuration only** and are not legal advice — exact periods remain subject to Legal review (`LQ-03`). `P01`/`P02` lawful-ground decisions remain pending the purpose-wise matrix (`LQ-01`) and are **not** marked as consent receipts.

---

## 1. Folder Map

```text
06_Analytics_Workstream/
├── README.md                                  # this file (overview, results, dashboard handoff)
├── student-analytics-scope-and-requirement-map.md   # scope mapping + Phase A execution update
├── data/
│   ├── Aarohan_DPDP_Synthetic_Dataset.xlsx    # 14-table synthetic dataset workbook + Data_Dictionary sheet
│   ├── generation_manifest.json               # seed, snapshot, row-count manifest
│   └── csv/                                   # CSV extracts (dim_* and fact_*; 14 files) for SQL / Power BI import
├── excel/
│   └── Aarohan_DPDP_KPI_Analysis_Workbook.xlsx # formula-driven Excel KPI workbook (live formulas over raw sheets)
├── outputs/
│   ├── KPI_RESULTS.md                         # readable simulated KPI results (generated from SQL)
│   ├── kpi_summary.csv                        # KPI-01 to KPI-06 headline scorecard
│   ├── data_quality_report.csv                # 24 consolidated DQ checks (24/24 PASS)
│   ├── kpi_*.csv                              # KPI detail query outputs
│   └── supplemental_*.csv                     # opt-in rates, monthly trends, incident clocks, backlog aging
├── scripts/
│   ├── generate_synthetic_data.py             # deterministic generator (stdlib only)
│   ├── run_sql_analytics.py                   # loads CSVs into SQLite, runs SQL, exports outputs/
│   ├── build_excel_workbooks.py               # rebuilds the two Excel workbooks (requires openpyxl)
│   └── metadata.py                            # table/column metadata used by the Excel builder
└── sql/
    ├── 01_schema.sql                          # SQLite 3 schema (14 tables, indexes)
    ├── 02_kpi_queries.sql                     # named KPI-01..KPI-06 + supplemental queries
    └── 03_data_quality_checks.sql             # 24 uniqueness / referential / control checks
```

---

## 2. Synthetic Dataset Overview

- **Snapshot / as-of date:** 2026-12-15 18:00
- **Measurement window (onboarding facts):** 2026-01-01 to 2026-11-30
- **Generation:** fixed seed `20261217`, Python 3.12 standard library only (`random`, `csv`, `datetime`)
- **Tables:** 4 dimensions + 10 facts (14 tables)

| Table | Rows | Grain | Purpose |
|---|---:|---|---|
| `dim_date` | 577 | one row per date (2025-12-01 to 2027-06-30) | Calendar + business-day index (Mon–Fri) for 15-business-day SLA and aging |
| `dim_channel` | 6 | one row per channel code | Channel lookup (`APP`, `WEB`, `BRANCH`, `LSP_DLA`, `CONTACT_CENTRE`, `CONSENT_MANAGER`) |
| `dim_purpose` | 4 | one row per purpose code | `P01`–`P04` purposes; only `P03`/`P04` are consent-backed (optional, default OFF) |
| `dim_lsp` | 8 | one row per LSP | Fictional LSP/DLA partner master |
| `fact_applications` | 2,600 | one row per onboarding journey | Rule 3 notice shown timestamp, notice version, consent receipt ID, channel, decision |
| `fact_consent_events` | 1,559 | one row per GRANT / WITHDRAW event | Consent ledger for consent-backed optional purposes `P03` / `P04` (1,379 grants + 180 withdrawals) |
| `fact_consent_withdrawals` | 180 | one row per withdrawal event | CRM suppression timestamp, LSP webhook required flag, LSP ack timestamp (KPI-02) |
| `fact_age_gate_events` | 1,039 | one row per date × channel | **Anonymised daily aggregates only** — checks, adult passed, minor rejected, minor PII persisted |
| `fact_leads` | 1,600 | one row per CRM lead | 180-day inactivity purge policy fields (due date, purged date, outcome) |
| `fact_retention_records` | 2,297 | one row per archived record class | Record class, trigger date, illustrative retention months, expiry, legal hold, purge date |
| `fact_tickets` | 1,600 | one row per DSAR / grievance ticket | Ticket type, regime (`DPDP_RULE14` / `RB_IOS_2026` / `INTERNAL_GRIEVANCE`), opened/closed, status |
| `fact_lsp_registry` | 8 | one row per LSP (snapshot) | DPA status/expiry, DLA reporting evidence, published-details currency, storage attestation, banned permissions |
| `fact_breach_drills` | 2 | one row per tabletop drill | CERT-In 6h / DPDP 72h detailed-info clocks and pass result |
| `fact_incidents` | 6 | one row per simulated incident | Supplemental breach notification clock timestamps (incl. one open 72h clock `INC-2026-006`) |

**PDI scope:** mirrors `PDI-01`–`PDI-15`; `PDI-16` (HR data) remains deferred to Phase 2, consistent with `student-analytics-scope-and-requirement-map.md`.

---

## 3. Simulated KPI Results (Synthetic Data Only)

Targets are from `10_Project_Governance_and_Readiness/03-post-implementation-evaluation-plan.md`. SQL and Excel formulas produce matching results on this dataset (both were executed and reconciled).

| KPI | KPI Name | Simulated Result | Target | Status | Key Diagnostics (synthetic) |
|---|---|---|---:|---|---|
| **KPI-01** | Rule 3 Notice & Consent Receipt Coverage | **96.23%** (2,502 / 2,600) | 100% | **NOT MET** | 98 non-compliant: 32 missing `consent_id`, 22 missing `notice_version_id`, 18 notice not shown, 26 notice after persistence. Lowest channel: `LSP_DLA` 93.33%. |
| **KPI-02** | Opt-Out Propagation Latency | **98.33%** (177 / 180) | 99% | **NOT MET** | 3 breaches: 1 CRM suppression >60s, 1 LSP ack >60s, 1 LSP ack pending. Avg 12.7s; max 134.0s. `P04` 100.00%, `P03` 97.56%. |
| **KPI-03** | DSAR & Grievance SLA Adherence | **90.49%** (1,303 / 1,440 closed) | ≥90% | **MET** | Avg 8.9 business days; max 34. By regime: `DPDP_RULE14` **89.02%** (below target — segment insight), `RB_IOS_2026` 93.81%, `INTERNAL_GRIEVANCE` 91.89%. Open + escalated backlog 160; 92 older than 15 business days; 32 escalated. |
| **KPI-04** | Statutory Retention Integrity | **0 premature deletions** | 0 | **MET** | 543 expired non-hold records due; 513 purged timely (94.48%); 30 overdue backlog. 149 legal-hold records retained (0 purged on hold). Leads: 606 due, 587 on time (96.86%), 19 overdue, 0 premature. |
| **KPI-05** | Adult-Only Eligibility Gate Effectiveness | **0 minor PII records persisted** | 0 | **MET** | 2,903 checks; 2,832 adult passed; 71 minor attempts rejected pre-persistence (2.45% of checks). Aggregates only — no minor identifiers. |
| **KPI-06** | LSP Gate & Breach Drill Readiness | **62.50%** active LSPs pass (5 / 8) | 100% | **NOT MET** | Blocked: `LSP-05` published details stale, `LSP-06` DPA expired 2026-10-31, `LSP-07` DLA reporting evidence pending. Tabletop drills: **2 / 2 PASS** (CERT-In 3.5h / 4.8h; DPDP detailed info 41h / 64.5h). |

**Read-through for the dashboard story (simulated):** four KPIs meet targets, two miss (notice/consent coverage and opt-out propagation latency), and the LSP compliance gate is the largest readiness gap (5/8 active partners pass) even though the two tabletop breach drills pass. `DPDP_RULE14` adherence is just under the 90% internal target at 89.02% even though overall KPI-03 passes — a useful regime-level drill-down.

Full detail: `outputs/KPI_RESULTS.md`, `outputs/kpi_summary.csv`, and the KPI sheets in `excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx`.

---

## 4. Excel Analytical Workbook (`excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx`)

Formula-driven workbook (live `COUNTIF/COUNTIFS`, `SUMIF/SUMIFS`, `SUMPRODUCT`, `AVERAGEIF/AVERAGEIFS`, `NETWORKDAYS`, `IF` formulas over the raw data sheets):

| Sheet | Contents |
|---|---|
| `README` | Purpose, formula approach, caveats, sheet index |
| `KPI_Summary` | Headline KPI-01..KPI-06 scorecard (result, target, status, variance, linked BR, owner) + supporting diagnostics |
| `KPI-01_Notice_Consent` | Coverage summary, by channel, gap reasons |
| `KPI-02_Withdrawal_Latency` | SLA summary, by purpose, latency buckets, row-level latency calculation |
| `KPI-03_DSAR_SLA` | Adherence summary, by regime, by ticket type, backlog aging, row-level business-day calculation |
| `KPI-04_Retention_Integrity` | Premature deletions / timely purge / legal holds, by record class, lead purge, row-level helper flags |
| `KPI-05_Age_Gate` | Overall and by-channel age-gate effectiveness |
| `KPI-06_LSP_Breach` | LSP gate summary, drill detail/readiness, per-LSP gate calculation |
| `Consent_OptIn_Rates` | Opt-in and withdrawal rates for `P03` / `P04` by purpose and channel |
| `Monthly_Volume_Trends` | Jan–Nov 2026 monthly applications, approvals, grants, withdrawals, tickets opened/closed |
| `Data_Dictionary` | Table / column / type / description dictionary |
| `dim_*` & `fact_*` | Raw synthetic sheets used by the formulas |

Open in Excel/WPS/LibreOffice — formulas are set to recalculate on load (`fullCalcOnLoad`); press `F9` if needed. Green/red conditional formatting shows `MET` / `NOT MET` (and `PASS` / `BLOCKED`).

**Dataset workbook (`data/Aarohan_DPDP_Synthetic_Dataset.xlsx`):** same 14 tables as separate sheets (with typed dates/timestamps, filters, frozen headers), a `README` sheet and a `Data_Dictionary` sheet — intended for quick inspection and for building visuals in Power BI.

---

## 5. SQL Workstream (SQLite 3)

- `sql/01_schema.sql` — 14-table schema, keys, indexes.
- `sql/02_kpi_queries.sql` — named query blocks (`-- @query: name`): `kpi_summary`, per-KPI detail queries, `supplemental_*` (opt-in rates, monthly trends, ticket aging, incident clocks).
- `sql/03_data_quality_checks.sql` — 24 checks (uniqueness `DQ-01..07`, referential integrity `DQ-10..17`, validation/control `DQ-20..28`). Dataset result: **24/24 PASS**.

### Run it

```powershell
# from 06_Analytics_Workstream/
python scripts/generate_synthetic_data.py      # optional: regenerate data/csv + manifest (fixed seed)
python scripts/run_sql_analytics.py            # loads SQLite, runs all queries, refreshes outputs/
# optional: also write a reusable .sqlite file
python scripts/run_sql_analytics.py --db outputs/aarohan_dpdp_analytics.sqlite3
# optional: rebuild the Excel workbooks (needs `pip install openpyxl`)
python scripts/build_excel_workbooks.py
```

- **Requirements:** Python 3.12+; `run_sql_analytics.py` and `generate_synthetic_data.py` use the standard library only. `build_excel_workbooks.py` needs `openpyxl`.
- **No-Python path:** open `sql/01_schema.sql` in DB Browser for SQLite (or any SQLite client), import the CSVs from `data/csv/` into the matching tables, then run queries from `sql/02_kpi_queries.sql` and `sql/03_data_quality_checks.sql`. `outputs/` already contains the exported results if you do not want to run anything.

---

## 6. What Is NOT Included / Power BI Dashboard Handoff (Portfolio Owner Build)

The **Power BI dashboard is intentionally not built in Phase A** — the portfolio owner will build it separately. Recommended handoff:

- **Data source:** `data/csv/` (preferred for Power BI) or `data/Aarohan_DPDP_Synthetic_Dataset.xlsx`.
- **Import settings:** mark date columns as *Date* and timestamp columns as *Date/Time*; set `fact_*` tables using `dim_date[full_date]` as a date dimension (relationships on date-only columns or a calculated date column for timestamp fields).
- **Suggested model relationships:**
  - `fact_applications[channel]` → `dim_channel[channel_code]`; `fact_applications[lsp_id]` → `dim_lsp[lsp_id]`
  - `fact_consent_events[application_id]` → `fact_applications[application_id]`; `fact_consent_events[purpose_code]` → `dim_purpose[purpose_code]`; `fact_consent_events[channel]` → `dim_channel[channel_code]`
  - `fact_consent_withdrawals[withdrawal_event_id]` → `fact_consent_events[consent_event_id]`; `fact_consent_withdrawals[purpose_code]` → `dim_purpose[purpose_code]`
  - `fact_age_gate_events[channel]` → `dim_channel[channel_code]`; `fact_age_gate_events[event_date]` → `dim_date[full_date]`
  - `fact_leads[channel]` → `dim_channel[channel_code]`; `fact_leads[lsp_id]` → `dim_lsp[lsp_id]`
  - `fact_tickets[channel]` → `dim_channel[channel_code]`; `fact_lsp_registry[lsp_id]` → `dim_lsp[lsp_id]`
  - Date relationships: `fact_tickets[opened_at]` / `closed_at`, `fact_consent_events[event_timestamp]`, `fact_consent_withdrawals[withdrawal_timestamp]`, `fact_applications[application_created_at]` → `dim_date[full_date]` (derive a date column in Power Query if needed). `fact_lsp_registry` and `fact_breach_drills` are point-in-time snapshots.
- **KPI measures to recreate** (match the Excel/SQL definitions — the workbook is the formula reference):
  - KPI-01 = compliant applications ÷ total applications, where compliant = non-blank `consent_id` AND non-blank `notice_version_id` AND `rule3_notice_shown_at` not blank AND `rule3_notice_shown_at <= application_created_at`
  - KPI-02 = withdrawals meeting ≤60s on `crm_suppressed_at` AND (if `lsp_webhook_required = 0` OR `lsp_webhook_ack_at` ≤60s) ÷ total withdrawals
  - KPI-03 = closed tickets with (`business_day_index(closed)` − `business_day_index(opened)`) ≤15 ÷ closed tickets (use `dim_date` business-day index, Mon–Fri; note this is an internal service target, not a universal statutory deadline)
  - KPI-04 = count of retention records with `purged_date < expiry_date` OR (`legal_hold_flag = 1` AND `purged_date` populated); diagnostics: timely purge and overdue backlog; separate lead purge diagnostic
  - KPI-05 = sum of `minor_pii_persisted_to_crm_los` in `fact_age_gate_events` (target 0)
  - KPI-06 = active LSPs passing `dpa_status = VALID` AND `dla_reporting_evidence = VERIFIED` AND `published_details_current = YES` ÷ active LSPs, plus drill pass indicator (CERT-In 6h where reportable and DPDP 72h detailed info)
- **Suggested report pages (6):**
  1. **Executive KPI Scorecard** — six KPI cards with simulated result vs target and status colour, snapshot date, prominent "Synthetic / simulated data" banner; drill-through to each page.
  2. **Notice & Consent Coverage (KPI-01)** — coverage by channel, gap-reason breakdown, monthly applications/approvals trend, optional consent opt-in by purpose × channel.
  3. **Opt-Out Propagation (KPI-02)** — SLA % gauge/card, latency distribution buckets, breaches by purpose/breach driver, pending LSP acknowledgements, monthly withdrawals trend.
  4. **DSAR & Grievance SLA (KPI-03)** — adherence by regime and ticket type, open/escalated backlog aging buckets, closed vs opened trend.
  5. **Retention & Legal Hold (KPI-04)** — timely purge % and overdue backlog by record class, legal-hold retained count, lead purge funnel; footnote that retention months are illustrative (`LQ-03`).
  6. **LSP Gate & Breach Readiness (KPI-06)** — LSP gate table with pass/blocked reason, gate pass %, drill results, incident breach clock status.
- **Dashboard acceptance checks:** KPI card values should equal `outputs/kpi_summary.csv` (96.23, 98.33, 90.49, 0, 0, 62.50) on the same snapshot; include a persistent "Synthetic data — not real lender performance" label and the snapshot date; avoid showing real-looking borrower identifiers.

---

## 7. Assumptions, Limitations & Honest Labelling

- All data is synthetic/fictional for a fictional lender (`Aarohan Finance Limited`); IDs such as `BRW-*`, `APP-*`, `TKT-*` are pseudonymous synthetic keys.
- The 15-business-day DSAR target is an **internal service objective** (`BRL-12`); DPDP Rule 14 and conditional RB-IOS 2026 regimes are tracked separately and require legal validation.
- Retention months are illustrative configuration for the scenario and are not legal advice; `LQ-03` remains open. `P01`/`P02` lawful-ground status remains pending (`LQ-01`); only consent-backed optional purposes `P03`/`P04` generate consent receipts/opt-in metrics.
- Snapshot date 2026-12-15; facts use a Jan–Nov 2026 onboarding window (46 tickets opened in Dec 2026 appear in the KPI-03 as-of backlog but not in the Jan–Nov monthly trend sheet).
- UAT scenarios remain unexecuted (BA documentation baseline). This analytics workstream is separate from UAT and does not claim production implementation, legal advice or compliance certification.
