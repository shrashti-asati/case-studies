# Project File Inventory

This inventory lists the packaged project files by folder.

## 00_Stakeholder_Map_Problem_Statement
- `00-project-charter.md`
- `01-discovery-plan-and-interview-guide.md`
- `01-stakeholder-register.md`
- `02-simulated-discovery-findings.md`
- `02-stakeholder-analysis.md`
- `03-power-interest-matrix.md`
- `04-gap-analysis-and-business-needs.md`
- `04-stakeholder-engagement-plan.md`
- `05-stakeholder-communication-plan.md`
- `06-raci-matrix.csv`

## 01_BRD
- `01-business-requirements-document.md`

## 02_Process_Maps
- `01-as-is-process-and-pain-points.md`
- `02-to-be-workflows-and-process-design.md`

## 03_FRD
- `01-functional-requirements-document.md`
- `02-non-functional-requirements.md`
- `03-business-rules-catalogue.md`

## 04_RTM
- `requirements-traceability-matrix.csv`

## 05_User_Stories
- `user-stories-and-acceptance-criteria.md`

## 06_Analytics_Workstream
- `README.md` — overview, synthetic dataset summary, simulated KPI results, run instructions and Power BI dashboard handoff (dashboard not included)
- `student-analytics-scope-and-requirement-map.md` — analytics scope definition, requirement mapping and Phase A execution update (`DEC-09` / `CHG-04`)
- `data/Aarohan_DPDP_Synthetic_Dataset.xlsx` — 14-table synthetic dataset workbook (100% fictional, fixed seed `20261217`)
- `data/generation_manifest.json` — seed, snapshot date and row-count manifest
- `data/csv/` — 14 CSV extracts: `dim_channel.csv`, `dim_date.csv`, `dim_lsp.csv`, `dim_purpose.csv`, `fact_age_gate_events.csv`, `fact_applications.csv`, `fact_breach_drills.csv`, `fact_consent_events.csv`, `fact_consent_withdrawals.csv`, `fact_incidents.csv`, `fact_leads.csv`, `fact_lsp_registry.csv`, `fact_retention_records.csv`, `fact_tickets.csv`
- `excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx` — formula-driven Excel KPI workbook (`KPI_Summary`, `KPI-01`–`KPI-06` sheets, opt-in rates, monthly trends, data dictionary, raw sheets)
- `outputs/KPI_RESULTS.md` — readable simulated KPI results (SQL-generated)
- `outputs/kpi_summary.csv` — KPI-01 to KPI-06 scorecard
- `outputs/data_quality_report.csv` — consolidated 24 data-quality checks (24/24 PASS on synthetic data)
- `outputs/` KPI detail CSVs — `kpi_01_by_channel.csv`, `kpi_01_gap_reasons.csv`, `kpi_02_by_purpose.csv`, `kpi_02_latency_buckets.csv`, `kpi_02_overall.csv`, `kpi_03_by_regime.csv`, `kpi_03_by_type.csv`, `kpi_03_open_backlog.csv`, `kpi_03_overall.csv`, `kpi_04_by_record_class.csv`, `kpi_04_overall.csv`, `kpi_05_by_channel.csv`, `kpi_05_overall.csv`, `kpi_06_drills.csv`, `kpi_06_lsp_detail.csv`, `kpi_06_lsp_gate.csv`
- `outputs/` DQ and supplemental CSVs — `dq_row_counts.csv`, `dq_uniqueness_checks.csv`, `dq_referential_integrity.csv`, `dq_validation_checks.csv`, `supplemental_consent_optin_by_channel.csv`, `supplemental_consent_optin_by_purpose.csv`, `supplemental_incidents_breach_clocks.csv`, `supplemental_monthly_trends.csv`, `supplemental_ticket_aging.csv`
- `scripts/generate_synthetic_data.py`, `scripts/run_sql_analytics.py`, `scripts/build_excel_workbooks.py`, `scripts/metadata.py`
- `sql/01_schema.sql`, `sql/02_kpi_queries.sql`, `sql/03_data_quality_checks.sql`

## 07_UAT_and_Testing
- `01-requirements-quality-checklist.md`
- `02-uat-strategy-and-test-plan.md`
- `03-uat-test-cases-and-traceability.csv`
- `04-defect-log-and-signoff-checklist.md`
- `05-uat-execution-log-template.csv`
- `06-uat-summary-and-coverage-report.md`

## 08_Legal_and_Regulatory_Analysis
- `01-dpdp-act-and-rules-assessment.md`
- `02-commencement-and-applicability-matrix.md`
- `03-rbi-nbfc-regulatory-alignment.md`
- `04-regulatory-source-register.csv`
- `05-legal-review-and-unresolved-questions.md`
- `06-legal-review-checklist.md`

## 09_Solution_Design
- `02-personal-data-inventory-and-flows.md`
- `03-consent-and-rights-lifecycle-spec.md`
- `04-retention-archival-and-deletion-policy-spec.md`
- `05-vendor-processor-and-security-controls.md`
- `06-solution-options-and-recommendation.md`

## 10_Project_Governance_and_Readiness
- `01-implementation-roadmap-and-readiness.md`
- `02-scope-and-objectives.md`
- `02-training-sop-and-operating-model.md`
- `03-business-analysis-approach.md`
- `03-post-implementation-evaluation-plan.md`
- `04-raid-log.md`
- `05-glossary.md`
- `06-decision-and-change-log.md`

## 11_Case_Study
- `case-study-overview.md`
- `case-study-summary-and-interview-defence.md`
- `project-quality-review.md`

## 12_Evidence
- `README.md`
