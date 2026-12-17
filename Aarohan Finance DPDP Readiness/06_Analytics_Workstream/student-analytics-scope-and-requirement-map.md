# Analytics Scope Definition and Requirement Map (Independent Student Execution)

**Document ID:** DOC-AH-01  
**Version:** 1.1  
**Status:** Phase A executed on 100% synthetic data (SQL + Excel); Power BI dashboard pending (portfolio owner build)

> [!IMPORTANT]
> **Execution boundary (amended by `DEC-09` / `CHG-04`):** The earlier "strict analytics exclusion" (v1.0, `DEC-08`) is superseded. Phase A analytical deliverables are now included under `06_Analytics_Workstream/` on **100% synthetic / fictional data only** — synthetic dataset, SQLite schema / KPI / data-quality SQL, formula-driven Excel KPI workbook, CSV query outputs and reproducible scripts. The **Power BI dashboard is not included** in Phase A and remains to be built separately by the portfolio owner from the provided dataset and KPI definitions. No real borrower or customer data is used, and simulated KPI results are not evidence of any real lender's compliance, control effectiveness or performance.

> **PDI scope clarification:** The master Personal Data Inventory contains `PDI-01`–`PDI-16`. This scope definition intentionally covers only `PDI-01`–`PDI-15`; `PDI-16` (HR data) is deferred to a separate Phase 2 workstream and is not part of the current analytics scope.

---

## 1. How Independent SQL, Excel & Power BI Work Connects to These BA Requirements

The separate **Data & BI Analytics Track** traces directly back to the baselined BA specifications as follows:

1. **Entity & Schema Alignment (`09_Solution_Design/02-personal-data-inventory-and-flows.md`):**
   - Model relational SQL tables representing `PDI-01`–`PDI-15` (Consent Receipts `SOL-01`, Loan Accounts/Legal Holds `SOL-04`, DSAR & Grievance Tickets `SOL-03`, and LSP Compliance Registry `SOL-06`) using anonymized/synthetic IDs only. **Phase A status:** `sql/01_schema.sql` defines 14 tables (`dim_*` + `fact_*`) and indexes; `data/Aarohan_DPDP_Synthetic_Dataset.xlsx` and `data/csv/` hold the synthetic tables.
2. **Business Rules Translated to SQL Logic (`03_FRD/03-business-rules-catalogue.md`):**
   - Apply `BRL-12` (15-business-day internal target and conditional RB-IOS 2026 escalation-risk threshold) to measure DSAR turnaround compliance. **Phase A status:** `kpi_03_*` / `KPI-03_DSAR_SLA` sheet; regime-level segmentation (`DPDP_RULE14`, `RB_IOS_2026`, `INTERNAL_GRIEVANCE`).
   - Apply `BRL-09` & `BRL-11` (category-specific statutory retention periods and trigger dates, plus the proposed 180-day lead inactivity rule) to classify retention eligibility. **Phase A status:** `kpi_04_*` / `KPI-04_Retention_Integrity` sheet; retention months are illustrative configuration only (`LQ-03`).
   - Apply `BRL-02` & `BRL-04` (purpose-level `P01`–`P04` grant vs. withdrawal events) to measure consent opt-in/withdrawal rates. **Phase A status:** `supplemental_consent_optin_*` / `Consent_OptIn_Rates` sheet; only consent-backed optional purposes `P03`/`P04` are counted (`P01`/`P02` lawful ground pending, `LQ-01`).
3. **Executive Power BI / Excel Dashboard Alignment (`10_Project_Governance_and_Readiness/03-post-implementation-evaluation-plan.md`):**
   - Build visuals tracking `KPI-01` through `KPI-06` for `STK-01` (CRO), `STK-02` (Privacy Lead), and `STK-08` (GRO). **Phase A status:** formula-driven Excel workbook delivered (`excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx`); **Power BI dashboard not built in Phase A** — handoff notes (data, relationships, KPI formulas, suggested pages) are in `README.md` Section 6.

---

## 2. Phase A Execution Update (2026-12-17)

| Area | Deliverable | Location |
|---|---|---|
| Synthetic dataset | 14 tables (4 dimensions + 10 facts), fixed seed `20261217`, snapshot 2026-12-15, 100% fictional | `data/Aarohan_DPDP_Synthetic_Dataset.xlsx`, `data/csv/`, `data/generation_manifest.json` |
| SQL | SQLite 3 schema, named KPI + supplemental queries, 24 data-quality checks (24/24 PASS) | `sql/01_schema.sql`, `sql/02_kpi_queries.sql`, `sql/03_data_quality_checks.sql` |
| Excel | Formula-driven KPI workbook (`KPI_Summary`, `KPI-01`–`KPI-06`, opt-in rates, monthly trends, dictionary, raw sheets) | `excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx` |
| Outputs | 28 exported files including `KPI_RESULTS.md`, `kpi_summary.csv`, `data_quality_report.csv` | `outputs/` |
| Reproducibility | Generator, SQL runner/exporter, workbook builder, metadata | `scripts/` |
| Dashboard (pending) | Power BI report **not included**; build handoff (import settings, relationships, measures, 6 suggested pages, acceptance checks) | `README.md` Section 6 |

**Simulated KPI baseline (`outputs/KPI_RESULTS.md`; SQL and Excel formulas reconciled):**

| KPI | Simulated Result | Target | Status |
|---|---|---|---|
| `KPI-01` Rule 3 Notice & Consent Receipt Coverage | 96.23% (2,502 / 2,600) | 100% | NOT MET |
| `KPI-02` Opt-Out Propagation Latency | 98.33% (177 / 180 ≤60s) | 99% | NOT MET |
| `KPI-03` DSAR & Grievance SLA Adherence | 90.49% (1,303 / 1,440 ≤15 business days) | ≥90% | MET |
| `KPI-04` Statutory Retention Integrity | 0 premature deletions | 0 | MET |
| `KPI-05` Adult-Only Eligibility Gate Effectiveness | 0 minor PII persisted | 0 | MET |
| `KPI-06` LSP Gate & Breach Drill Readiness | 62.50% LSP gate pass (5 / 8); drills 2 / 2 PASS | 100% | NOT MET |

**Reading notes (simulated):** `KPI-03` meets overall while `DPDP_RULE14` is 89.02% (just below target); `KPI-06` misses because `LSP-05` (published details stale), `LSP-06` (DPA expired) and `LSP-07` (DLA evidence pending) are blocked. All data is synthetic and all results are scenario outputs, not real-lender performance.

---

## 3. What Remains Pending / Out of Scope

- **Power BI dashboard:** not included in Phase A; to be built by the portfolio owner from `data/csv/` or `data/Aarohan_DPDP_Synthetic_Dataset.xlsx` using the handoff in `README.md` (Section 6) and KPI definitions in `sql/02_kpi_queries.sql`.
- **Real lender / production data:** never in scope for this portfolio exercise; any future use of real data requires lawful basis, privacy controls and organisational authorisation.
- **Legal validation:** `LQ-01`–`LQ-13` remain open for qualified counsel; retention periods in the synthetic dataset are illustrative configuration (`LQ-03`); `P01`/`P02` lawful-ground positions remain pending (`LQ-01`).
- **UAT execution:** the 32 UAT scenarios remain planned and `Not Executed`; analytics outputs are separate from UAT and do not represent implementation, compliance certification or business sign-off.
- **`PDI-16` (HR data):** deferred to Phase 2 and outside the analytics scope.
