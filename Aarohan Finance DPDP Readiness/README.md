# Aarohan Finance DPDP Readiness

> **Business Analyst Portfolio Case Study | BFSI / Digital Lending | Privacy Readiness**
>
> A self-initiated case study focused on translating privacy and digital-lending obligations into business requirements, stakeholder artefacts, process designs, traceable requirements and UAT scenarios for a fictional Indian digital-lending NBFC scenario.

---

## Executive Summary

This project demonstrates an end-to-end Business Analysis approach to a fictional lender's readiness for the phased Digital Personal Data Protection (DPDP) framework. It examines consent management, data-principal rights, retention and deletion, grievance handling, vendor / processor controls and the relationship between regulatory obligations and operational requirements.

The repository is organized by BA workstream so a reviewer can follow the project from stakeholder and problem discovery through requirements, solution design, regulatory analysis and UAT planning.

> **Portfolio disclosure:** This is a simulated BA work sample using public regulatory sources, fictional process assumptions and role-based stakeholder personas. It is not a real client engagement, legal advice, a compliance certification, an implemented system or an executed UAT result. Actual stakeholder interviews and approvals have not been completed.

## Business Problem

The fictional scenario considers common control and process challenges in a digital-lending environment:

- Consent records and purposes may be fragmented across customer journeys and systems.
- Data-principal requests may lack consistent ownership, tracking and resolution evidence.
- Retention, archival and deletion decisions need clear triggers and defensible exceptions.
- Third-party / processor data flows require defined accountability and security controls.
- Regulatory obligations must be translated into testable business and system requirements.

These are case-study assumptions for analysis, not verified findings about an operating lender.

## Business Objectives

- Map stakeholders, roles, decision rights and communication needs.
- Separate statutory applicability questions from proposed product and process controls.
- Define business, functional and non-functional requirements.
- Design traceability from business needs to user stories, acceptance criteria and UAT scenarios.
- Specify target-state consent, rights-request, retention and vendor-control processes.
- Establish an evidence-led UAT and implementation-readiness approach.

## Business Analysis Methodology

1. Project framing, scope, assumptions and governance.
2. Stakeholder mapping and simulated discovery planning.
3. Current-state process and gap analysis.
4. DPDP / RBI regulatory research and applicability assessment.
5. BRD, FRD, NFRs, business rules and user stories.
6. Requirements traceability and solution / process design.
7. UAT scenario design, coverage review and execution planning.
8. Implementation-readiness and post-implementation measurement planning.

## Repository Structure

```text
Aarohan Finance DPDP Readiness/
│
├── 00_Stakeholder_Map_Problem_Statement/
├── 01_BRD/
├── 02_Process_Maps/
├── 03_FRD/
├── 04_RTM/
├── 05_User_Stories/
├── 06_Analytics_Workstream/          # Phase A synthetic-data SQL + Excel analytics (dashboard not included)
├── 07_UAT_and_Testing/
├── 08_Legal_and_Regulatory_Analysis/
├── 09_Solution_Design/
├── 10_Project_Governance_and_Readiness/
├── 11_Case_Study/
├── 12_Evidence/
└── README.md
```

Each folder contains separate, reviewable files for its workstream. The sequence is inspired by project-specific BA portfolio repositories, with additional folders for the regulatory and UAT scope relevant to this case study.

## Key Deliverables

| Workstream | Deliverables |
|---|---|
| Stakeholders & discovery | Stakeholder register, stakeholder analysis, power–interest matrix, engagement plan, communication plan, RACI, discovery guide and simulated findings |
| Business requirements | BRD, FRD, NFRs, business rules, user stories and acceptance criteria |
| Process & solution design | AS-IS / TO-BE process descriptions, gap analysis, data inventory, consent / rights lifecycle, retention and vendor-control specifications |
| Traceability | Requirements Traceability Matrix (RTM) in CSV format |
| Legal & regulatory | DPDP Act / Rules assessment, commencement and applicability matrix, RBI alignment, regulatory source register and open legal questions |
| UAT | UAT strategy, 32 test scenarios, test-to-requirement traceability, defect / sign-off checklist, execution-log template and coverage report |
| Readiness | Implementation roadmap, operating-model / SOP outline and post-implementation evaluation plan |
| Analytics (Phase A, synthetic data) | 14-table synthetic dataset + CSV extracts, SQLite schema / KPI / data-quality SQL, formula-driven Excel KPI workbook, query outputs and reproducibility scripts; Power BI dashboard not included (portfolio owner build) — see `06_Analytics_Workstream/README.md` |

## UAT Status

The package contains **32 designed UAT scenarios** with requirement traceability. All scenarios are currently **Not Executed**. The execution log is a blank template and the evidence folder contains no execution evidence. No pass rate, defect rate, business acceptance or UAT sign-off is claimed.

## Legal & Regulatory Status

The project includes a public-source register and a structured applicability assessment. Applicability to the fictional scenario remains conditional where it depends on the entity's actual regulatory category, role, product activity, customer interface, SDF designation or RE–LSP arrangement. Open legal questions remain for qualified Legal / Compliance review. The documents are a BA research exercise, not legal advice.

## Stakeholder Status

Stakeholders are fictional role-based personas used to demonstrate analysis. The engagement and communication plans are proposed plans. No real stakeholder interviews, workshops, meetings or approvals are represented as completed.

## Analytics Workstream Status

Phase A analytical deliverables are included under `06_Analytics_Workstream/` and computed **only on 100% synthetic / fictional data** (fixed seed; no real borrower data): a 14-table synthetic dataset + CSV extracts, SQLite schema / KPI / data-quality SQL, a formula-driven Excel KPI workbook, query outputs and reproducible scripts. A **Power BI dashboard is not included** and is to be built separately by the portfolio owner from the provided dataset and KPI definitions. Added under `DEC-09` / `CHG-04`; simulated results are not evidence of any real lender's compliance or performance.

**Simulated KPI baseline (synthetic data, snapshot 2026-12-15):** KPI-01 96.23% (target 100%, NOT MET) · KPI-02 98.33% (target 99%, NOT MET) · KPI-03 90.49% (target ≥90%, MET) · KPI-04 0 premature deletions (MET) · KPI-05 0 minor PII persisted (MET) · KPI-06 62.50% active LSPs pass gate, 2/2 drills PASS (target 100%, NOT MET). Detail: `06_Analytics_Workstream/outputs/KPI_RESULTS.md`; overview and dashboard handoff: `06_Analytics_Workstream/README.md`.

> **Synthetic data disclaimer:** All analytics data, identifiers, amounts and timestamps are generated programmatically for the fictional scenario. Retention periods are illustrative configuration only (`LQ-03`); `P01`/`P02` lawful-ground decisions remain pending (`LQ-01`) and are not counted as consent receipts.

## Tools & BA Techniques Demonstrated

- Stakeholder analysis, power–interest mapping, engagement planning and RACI
- Regulatory source register and applicability analysis
- AS-IS / TO-BE process analysis and gap assessment
- BRD, FRD, NFRs, business rules and user stories
- Requirements traceability and change control
- UAT planning, test design, coverage and defect-management structure
- Implementation-readiness and outcome-measurement planning
- Synthetic dataset design, SQL (SQLite) KPI and data-quality queries, formula-driven Excel KPI workbook and Power BI dashboard handoff (simulated data only)

## How to Review

1. Start with `00_Stakeholder_Map_Problem_Statement/` to understand the scenario and assumed stakeholders.
2. Review `08_Legal_and_Regulatory_Analysis/` before interpreting the proposed requirements.
3. Follow `01_BRD/`, `03_FRD/`, `05_User_Stories/` and `04_RTM/` to understand the requirements chain.
4. Review `02_Process_Maps/` and `09_Solution_Design/` for the target-state process and controls.
5. Finish with `07_UAT_and_Testing/` and `11_Case_Study/` for validation status and project boundaries.
6. Review `06_Analytics_Workstream/README.md` for the Phase A synthetic-data SQL + Excel analytics, KPI results and dashboard handoff (Power BI dashboard not included).

---

**Safe portfolio description:** *Self-initiated BA case study using public regulatory sources, fictional process assumptions, role-based stakeholder personas and traceable requirements.*
