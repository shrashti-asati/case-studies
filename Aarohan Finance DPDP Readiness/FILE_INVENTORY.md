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
- `README.md` — overview, minimal synthetic dataset summary, simulated KPI results, 6 KPI queries and 3-sheet Excel workbook description (dashboard not included)
- `student-analytics-scope-and-requirement-map.md` — analytics scope definition, requirement mapping and `CHG-05` simplification execution update
- `data/applications.csv` — 2600 onboarding journeys + `applicant_age` + `consent_compliant` (100% synthetic, fixed seed `20261217`)
- `data/consent_withdrawals.csv` — 180 withdrawals + `propagation_seconds` + `within_60s` (100% synthetic)
- `data/tickets.csv` — 1600 DSAR/grievance tickets + `within_sla` (100% synthetic)
- `data/retention_records.csv` — 2297 record classes + `premature_deletion_flag` (100% synthetic)
- `data/lsp_registry.csv` — 8 LSP snapshots + `gate_pass` + `gate_reason` (100% synthetic)
- `excel/Aarohan_DPDP_KPI_Summary.xlsx` — 3-sheet workbook: Raw_Data (5 tables), Summary (KPI-01..KPI-06 scorecard), Charts (2-3 simple charts with SUMIFS/COUNTIFS; dashboard not included)
- `sql/01_schema.sql` — 5-table SQLite 3 schema with indexes
- `sql/02_kpi_queries.sql` — 6 simple SELECT/JOIN/GROUP BY KPI queries only (no 24-check DQ file, no supplemental queries)
- `outputs/KPI_RESULTS.md` — readable simulated KPI results (verified against synthetic baseline: KPI-01 96.23% NOT MET; KPI-02 98.33% NOT MET; KPI-03 90.49% MET; KPI-04 0 premature deletions MET; KPI-05 0 minor PII persisted MET; KPI-06 62.50% LSP gate pass NOT MET)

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
