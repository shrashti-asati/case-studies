# Shrashti Asati | Business Analyst Portfolio

<div align="center">

**FinTech Business Analyst · Digital Lending · Credit Risk**

![Business Analysis](https://img.shields.io/badge/Business_Analysis-Portfolio-1F4E79?style=for-the-badge)
![Domain Focus](https://img.shields.io/badge/Domain-FinTech_%7C_Digital_Lending_%7C_Credit_Risk-0F766E?style=for-the-badge)
![Evidence Type](https://img.shields.io/badge/Evidence-Simulated_Case_Study-F59E0B?style=for-the-badge)
![UAT Status](https://img.shields.io/badge/UAT-32_Planned_%7C_0_Executed-6B7280?style=for-the-badge)

[![GitHub](https://img.shields.io/badge/GitHub-shrashti--asati-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/shrashti-asati)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Shrashti_Asati-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/shrshti-asati123)

</div>

> **Portfolio scope and evidence:** This repository currently contains **one published, simulated Business Analyst case study** on DPDP readiness for a fictional Indian NBFC, including a **Phase A analytics workstream (SQL + Excel) computed only on 100% synthetic data**. It is a documentation and planning portfolio: no production implementation, executed UAT, Power BI dashboard, real borrower data, legal opinion, stakeholder approval or regulatory certification is claimed. Planned work is labelled as planned; simulated KPI results are not real-lender performance.

---

## Table of Contents

- [Professional Introduction](#professional-introduction)
- [Career Direction](#career-direction)
- [Executive Portfolio Overview](#executive-portfolio-overview)
- [Featured Project: Aarohan Finance DPDP Readiness](#featured-project-aarohan-finance-dpdp-readiness)
- [BA Competencies Demonstrated](#ba-competencies-demonstrated)
- [Requirements Engineering & Traceability](#requirements-engineering--traceability)
- [Process Analysis & Solution Design](#process-analysis--solution-design)
- [UAT & Validation Documentation](#uat--validation-documentation)
- [Technical & Analytical Skills](#technical--analytical-skills)
- [Tools & Technologies](#tools--technologies)
- [Project Gallery](#project-gallery)
- [Future Portfolio Development Roadmap](#future-portfolio-development-roadmap)
- [Education & Professional Links](#education--professional-links)
- [Evidence, Transparency & Project Status](#evidence-transparency--project-status)
- [Repository Structure](#repository-structure)

---

## Professional Introduction

I am **Shrashti Asati**, an early-career Business Analyst focused on **FinTech, digital lending and credit risk**. I am currently pursuing an MBA in Business Analytics and hold a Bachelor of Commerce in Computer Applications.

My approach is to turn ambiguous business and regulatory problems into structured, reviewable artefacts: clear problem statements, stakeholder assumptions, traceable requirements, target-state processes, and validation plans. This repository is my evidence log. Each published deliverable is linked directly, and the limits of the evidence are stated alongside it rather than implied away.

I am building this portfolio for **entry-level and internship Business Analyst opportunities**. It demonstrates how I structure analysis and documentation; it does not claim formal BA employment, client delivery, production implementation, or measured business results.

## Career Direction

| Focus Area | Direction |
|---|---|
| **Target roles** | FinTech Business Analyst · Digital Lending Business Analyst · Credit Risk Business Analyst · Junior Business Analyst / BA Intern |
| **Primary domain interests** | Retail and digital lending, NBFC operations, KYC and consent, data protection, credit-risk monitoring, lending process improvement |
| **Current BA strengths** | Requirements engineering, regulatory and gap analysis, process and solution design, traceability, UAT planning, governance documentation |
| **Developing areas** | Power BI dashboarding for the Phase A synthetic dataset; advanced SQL / Python analytics; additional BFSI case studies |

## Executive Portfolio Overview

This repository is structured as a recruiter-friendly **Business Analyst portfolio**. The published case study follows a BA lifecycle from initiation and regulatory research through requirements, target-state design, UAT planning and transition readiness, plus a **Phase A synthetic-data analytics workstream** (SQL + Excel KPI baseline; Power BI dashboard not included).

### Portfolio at a Glance

| Portfolio Component | Current Status |
|---|---|
| **Published case studies** | **1** — Aarohan Finance DPDP Readiness (simulated student case study) |
| **Project files** | **105 files** (including `.gitignore`) across **13 workstream folders** plus project-level README, file inventory and licence — 47 Markdown, 46 CSV, 2 Excel workbooks, 3 SQL scripts, 4 Python scripts, 1 JSON manifest, licence; 54 files are Phase A analytics on synthetic data |
| **Requirements** | 11 business requirements · 28 functional requirements · 10 non-functional requirements · 20 business rules · 24 user stories |
| **Traceability** | 32-row requirements traceability matrix with linked requirement and UAT identifiers |
| **Validation** | 32 UAT test cases defined; **0 executed** |
| **Analytics in the published case study** | **Phase A included on 100% synthetic data** — 14-table synthetic dataset (+ CSV extracts), SQLite schema / KPI / data-quality SQL (24/24 DQ checks PASS), formula-driven Excel KPI workbook, query outputs and scripts. The **Power BI dashboard is not included** (portfolio owner build). Simulated KPI baseline: KPI-01 96.23% NOT MET · KPI-02 98.33% NOT MET · KPI-03 90.49% MET · KPI-04 0 premature deletions MET · KPI-05 0 minor PII persisted MET · KPI-06 62.50% LSP gate pass NOT MET (drills 2/2 PASS) |
| **Legal, stakeholder and production status** | Open legal questions logged for review; no stakeholder or legal sign-off; no production implementation |

> [!IMPORTANT]
> **Evidence standard:** Simulated evidence, proposed designs, planned tests and completed documentation are distinguished throughout. Reading a document as a "deliverable" does not mean it was implemented, approved, or executed.

### Five-Minute Review Route

1. Read the [Aarohan project README](./Aarohan%20Finance%20DPDP%20Readiness/README.md) for the problem, scope and evidence summary.
2. Review the [BRD](./Aarohan%20Finance%20DPDP%20Readiness/01_BRD/01-business-requirements-document.md) and [user stories with Gherkin acceptance criteria](./Aarohan%20Finance%20DPDP%20Readiness/05_User_Stories/user-stories-and-acceptance-criteria.md).
3. Inspect the [TO-BE workflows and context](./Aarohan%20Finance%20DPDP%20Readiness/02_Process_Maps/02-to-be-workflows-and-process-design.md).
4. Check the [RTM](./Aarohan%20Finance%20DPDP%20Readiness/04_RTM/requirements-traceability-matrix.csv) and [UAT test register](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/03-uat-test-cases-and-traceability.csv).
5. Close with the [Project QA and Completion Report](./Aarohan%20Finance%20DPDP%20Readiness/11_Case_Study/project-quality-review.md) and the [transparency disclosures](#evidence-transparency--project-status).

---

## Featured Project: Aarohan Finance DPDP Readiness

- **Project README:** [Open the full case study](./Aarohan%20Finance%20DPDP%20Readiness/README.md)
- **Project type:** Independent, simulated student Business Analyst case study
- **Domain:** Indian retail NBFC / FinTech — data protection, digital lending and regulatory readiness
- **Target regulatory milestone:** DPDP Phase III — **13 May 2027**
- **Current status:** Portfolio baseline only — proposed design, UAT not executed, legal and stakeholder review pending

**Quick links:** [Project README](./Aarohan%20Finance%20DPDP%20Readiness/README.md) · [Business Problem](./Aarohan%20Finance%20DPDP%20Readiness/README.md#business-problem) · [Regulatory Research](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/01-dpdp-act-and-rules-assessment.md) · [BRD](./Aarohan%20Finance%20DPDP%20Readiness/01_BRD/01-business-requirements-document.md) · [FRD](./Aarohan%20Finance%20DPDP%20Readiness/03_FRD/01-functional-requirements-document.md) · [User Stories](./Aarohan%20Finance%20DPDP%20Readiness/05_User_Stories/user-stories-and-acceptance-criteria.md) · [RTM](./Aarohan%20Finance%20DPDP%20Readiness/04_RTM/requirements-traceability-matrix.csv) · [Process & Solution Design](./Aarohan%20Finance%20DPDP%20Readiness/02_Process_Maps/02-to-be-workflows-and-process-design.md) · [UAT Plan](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/02-uat-strategy-and-test-plan.md) · [Delivery Roadmap](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/01-implementation-roadmap-and-readiness.md) · [Analytics Workstream (synthetic Phase A)](./Aarohan%20Finance%20DPDP%20Readiness/06_Analytics_Workstream/README.md) · [Simulated KPI Results](./Aarohan%20Finance%20DPDP%20Readiness/06_Analytics_Workstream/outputs/KPI_RESULTS.md)

### Project Snapshot

| Dimension | Evidence |
|---|---|
| **Scenario** | *Aarohan Finance Limited (AFL)*, a fictional Indian retail NBFC operating through the *Aarohan QuickLoan* app, web portal, LSP channels and branches |
| **Regulatory lens** | DPDP Act 2023 / DPDP Rules 2025, RBI Digital Lending Directions 2025, PMLA 2002, CICRA 2005, RBI Integrated Ombudsman Scheme 2026, CERT-In incident reporting |
| **Regulatory research** | 19 mapped regulatory controls (`REG-01`–`REG-19`), 25-source register (`SRC-01`–`SRC-25`), 13 open legal review questions (`LQ-01`–`LQ-13`) |
| **Discovery and gaps** | 13 documented gaps (`GAP-01`–`GAP-13`) and 9 business needs (`BN-01`–`BN-09`) based on simulated discovery |
| **Requirements** | 11 BRs, 28 FRs, 10 NFRs, 20 business rules, 24 user stories with Gherkin acceptance criteria |
| **Design** | 8 solution components (`SOL-01`–`SOL-08`), 16 personal-data inventory domains (`PDI-01`–`PDI-16`), consent/rights, retention, vendor and security specifications |
| **Traceability and UAT** | 32-row RTM (`RTM-01`–`RTM-32`); 32 UAT cases (`TC-01`–`TC-32`), all `Not Executed` |
| **Scope boundary** | BA documentation and planning baseline plus Phase A synthetic-data analytics (SQL + Excel); Power BI dashboard not included; no production implementation, real borrower data or real-lender results |

### Business Problem

*Aarohan Finance Limited* is a fictional retail NBFC preparing for **DPDP Phase III substantive obligations on 13 May 2027**, alongside overlapping RBI Digital Lending, PMLA/NBFC KYC, CICRA, RBI Ombudsman and CERT-In requirements.

In the simulated baseline, AFL:

- Uses bundled terms-and-conditions consent instead of standalone, multilingual Rule 3 notices.
- Bundles optional marketing consent with mandatory loan-processing consent.
- Tracks data-principal rights and grievances manually through email and spreadsheets.
- Retains personal data indefinitely without a category-based retention and legal-hold model.
- Exchanges borrower data with LSPs, KYC agencies, credit bureaus, cloud and SMS vendors under inconsistent contractual and security controls.
- Lacks a coordinated incident-notification workflow across CERT-In, RBI and DPDP Rule 7 timelines.

The case study analyses this gap and produces **proposed** requirements, processes, controls and transition plans. It is a portfolio exercise for a fictional entity, not legal advice or a compliance certification.

### Project Objectives

1. **Regulatory reconciliation** — Map DPDP Act/Rules obligations against overlapping RBI, PMLA, CICRA, RB-IOS 2026 and CERT-In requirements.
2. **Current-state discovery and gap diagnosis** — Document simulated AS-IS data flows, pain points, root causes and business needs.
3. **Requirements engineering** — Define testable, prioritized BRD, FRD, NFRs, business rules, user stories and a linked RTM.
4. **Target process and solution design** — Specify TO-BE workflows, personal data inventory/RoPA, consent and rights lifecycle, retention rules, vendor/security controls and solution options.
5. **Validation and transition planning** — Prepare requirements quality checks, a UAT plan and test register, a phased roadmap, SOP/handover material and a Phase A synthetic-data analytics baseline (SQL + Excel; Power BI dashboard not included).

### Project Deliverables and Documentation Links

| Workstream | Direct Document Links |
|---|---|
| **Start here and governance** | [Project README](./Aarohan%20Finance%20DPDP%20Readiness/README.md) · [Project Charter](./Aarohan%20Finance%20DPDP%20Readiness/00_Stakeholder_Map_Problem_Statement/00-project-charter.md) · [Scope and Objectives](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/02-scope-and-objectives.md) · [Stakeholder Register and RACI](./Aarohan%20Finance%20DPDP%20Readiness/00_Stakeholder_Map_Problem_Statement/01-stakeholder-register.md) · [BA Approach and Communication Plan](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/03-business-analysis-approach.md) · [RAID Log](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/04-raid-log.md) · [Glossary](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/05-glossary.md) · [Decision and Change Log](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/06-decision-and-change-log.md) |
| **Business problem and discovery** | [Business Context and Problem Statement](./Aarohan%20Finance%20DPDP%20Readiness/README.md#business-problem) · [Business Objectives](./Aarohan%20Finance%20DPDP%20Readiness/README.md#business-objectives) · [Discovery Plan and Interview Guide](./Aarohan%20Finance%20DPDP%20Readiness/00_Stakeholder_Map_Problem_Statement/01-discovery-plan-and-interview-guide.md) · [Simulated Discovery Findings](./Aarohan%20Finance%20DPDP%20Readiness/00_Stakeholder_Map_Problem_Statement/02-simulated-discovery-findings.md) · [AS-IS Processes and Pain Points](./Aarohan%20Finance%20DPDP%20Readiness/02_Process_Maps/01-as-is-process-and-pain-points.md) · [Gap Analysis and Business Needs](./Aarohan%20Finance%20DPDP%20Readiness/00_Stakeholder_Map_Problem_Statement/04-gap-analysis-and-business-needs.md) |
| **Regulatory research** | [DPDP Act and Rules Assessment](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/01-dpdp-act-and-rules-assessment.md) · [Commencement and Applicability Matrix](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/02-commencement-and-applicability-matrix.md) · [RBI/PMLA/CICRA Alignment](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/03-rbi-nbfc-regulatory-alignment.md) · [Regulatory Source Register (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/04-regulatory-source-register.csv) · [Legal Review Questions](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/05-legal-review-and-unresolved-questions.md) |
| **Requirements engineering** | [Business Requirements Document (BRD)](./Aarohan%20Finance%20DPDP%20Readiness/01_BRD/01-business-requirements-document.md) · [Functional Requirements Document (FRD)](./Aarohan%20Finance%20DPDP%20Readiness/03_FRD/01-functional-requirements-document.md) · [Non-Functional Requirements](./Aarohan%20Finance%20DPDP%20Readiness/03_FRD/02-non-functional-requirements.md) · [Business Rules Catalogue](./Aarohan%20Finance%20DPDP%20Readiness/03_FRD/03-business-rules-catalogue.md) · [User Stories and Acceptance Criteria](./Aarohan%20Finance%20DPDP%20Readiness/05_User_Stories/user-stories-and-acceptance-criteria.md) · [Requirements Traceability Matrix (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/04_RTM/requirements-traceability-matrix.csv) |
| **Process and solution design** | [TO-BE Workflows and Context](./Aarohan%20Finance%20DPDP%20Readiness/02_Process_Maps/02-to-be-workflows-and-process-design.md) · [Personal Data Inventory and Flows](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/02-personal-data-inventory-and-flows.md) · [Consent and Rights Lifecycle](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/03-consent-and-rights-lifecycle-spec.md) · [Retention, Archival and Deletion](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/04-retention-archival-and-deletion-policy-spec.md) · [Vendor, Processor and Security Controls](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/05-vendor-processor-and-security-controls.md) · [Solution Options and Recommendation](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/06-solution-options-and-recommendation.md) |
| **Validation and UAT** | [Requirements Quality Checklist](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/01-requirements-quality-checklist.md) · [UAT Strategy and Test Plan](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/02-uat-strategy-and-test-plan.md) · [UAT Test Cases and Traceability (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/03-uat-test-cases-and-traceability.csv) · [Defect Log and Sign-Off Checklist](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/04-defect-log-and-signoff-checklist.md) |
| **Transition and delivery** | [Implementation Roadmap and Readiness](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/01-implementation-roadmap-and-readiness.md) · [Training, SOP and Handover Pack](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/02-training-sop-and-operating-model.md) · [Post-Implementation Evaluation Plan](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/03-post-implementation-evaluation-plan.md) · [Interview Defence and Portfolio Summary](./Aarohan%20Finance%20DPDP%20Readiness/11_Case_Study/case-study-summary-and-interview-defence.md) · [Project QA and Completion Report](./Aarohan%20Finance%20DPDP%20Readiness/11_Case_Study/project-quality-review.md) |
| **Analytics — Phase A (100% synthetic data)** | [Analytics Workstream README & dashboard handoff](./Aarohan%20Finance%20DPDP%20Readiness/06_Analytics_Workstream/README.md) · [Simulated KPI Results](./Aarohan%20Finance%20DPDP%20Readiness/06_Analytics_Workstream/outputs/KPI_RESULTS.md) · [Excel KPI Analysis Workbook](./Aarohan%20Finance%20DPDP%20Readiness/06_Analytics_Workstream/excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx) · [Synthetic Dataset Workbook](./Aarohan%20Finance%20DPDP%20Readiness/06_Analytics_Workstream/data/Aarohan_DPDP_Synthetic_Dataset.xlsx) · [Scope Definition & Requirement Map](./Aarohan%20Finance%20DPDP%20Readiness/06_Analytics_Workstream/student-analytics-scope-and-requirement-map.md) |

---

## BA Competencies Demonstrated

The evidence below comes from a **simulated portfolio case study**. It demonstrates method and documentation quality, not client delivery or approved production outcomes.

| Competency | Evidence in This Portfolio |
|---|---|
| **Business problem framing and gap analysis** | Simulated discovery findings, AS-IS pain points, 13 gaps, 9 business needs and root-cause analysis — [Discovery and Gap Analysis](./Aarohan%20Finance%20DPDP%20Readiness/00_Stakeholder_Map_Problem_Statement/04-gap-analysis-and-business-needs.md) |
| **Regulatory and policy analysis** | Mapping DPDP Act/Rules with RBI, PMLA, CICRA, RB-IOS 2026 and CERT-In controls, plus 13 open legal questions for qualified review — [Regulatory Research](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/01-dpdp-act-and-rules-assessment.md) |
| **Stakeholder analysis and engagement planning** | Assumed stakeholder personas, RACI, communication cadence and structured interview guide; no live workshops or approvals are claimed — [Stakeholder Register and RACI](./Aarohan%20Finance%20DPDP%20Readiness/00_Stakeholder_Map_Problem_Statement/01-stakeholder-register.md) |
| **Requirements engineering** | BRD, FRD, NFRs, business rules catalogue, 24 user stories with Gherkin acceptance criteria and MoSCoW prioritization — [Requirements Engineering](#requirements-engineering--traceability) |
| **Process analysis and solution design** | TO-BE workflows, context and data-flow diagrams, personal data inventory/RoPA, consent/rights, retention, vendor and security specifications, and solution options analysis — [Process and Solution Design](#process-analysis--solution-design) |
| **Traceability and change governance** | Linked RTM, RAID log, decision and change log, glossary and requirements quality checklist — [RTM (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/04_RTM/requirements-traceability-matrix.csv) |
| **UAT and validation planning** | UAT strategy, 32 traceable test cases, defect log template and sign-off checklist; all test cases remain unexecuted — [UAT and Validation](#uat--validation-documentation) |
| **Transition and communication** | Phased roadmap, training/SOP handover pack, evaluation criteria, interview defence guide and project QA report — [Transition and Delivery](./Aarohan%20Finance%20DPDP%20Readiness/10_Project_Governance_and_Readiness/01-implementation-roadmap-and-readiness.md) |

## Requirements Engineering & Traceability

The requirements are organized as a linked identifier system across Markdown specifications and CSV registers.

```mermaid
flowchart LR
    A[Regulatory research] --> B[Discovery and gap analysis]
    B --> C[Business and functional requirements]
    C --> D[Traceability matrix]
    C --> E[Process and solution design]
    E --> F[UAT planning]
    F --> G[Transition and handover]
```

| Artifact | Defined Scope | Direct Link |
|---|---|---|
| **Business Requirements Document** | 11 business requirements (`BR-01`–`BR-11`) with objectives, scope, assumptions and priorities | [BRD](./Aarohan%20Finance%20DPDP%20Readiness/01_BRD/01-business-requirements-document.md) |
| **Functional Requirements Document** | 28 functional requirements (`FR-01`–`FR-28`) covering consent, rights, retention, vendor controls and incident workflows | [FRD](./Aarohan%20Finance%20DPDP%20Readiness/03_FRD/01-functional-requirements-document.md) |
| **Non-Functional Requirements** | 10 NFRs (`NFR-01`–`NFR-10`) covering security, privacy, auditability, availability and performance considerations | [NFRs](./Aarohan%20Finance%20DPDP%20Readiness/03_FRD/02-non-functional-requirements.md) |
| **Business Rules Catalogue** | 20 business rules (`BRL-01`–`BRL-20`) defining consent, retention, legal-hold and rights-handling constraints | [Business Rules](./Aarohan%20Finance%20DPDP%20Readiness/03_FRD/03-business-rules-catalogue.md) |
| **User Stories and Acceptance Criteria** | 24 user stories (`US-01`–`US-24`) with Gherkin Given/When/Then acceptance criteria and MoSCoW prioritization | [User Stories](./Aarohan%20Finance%20DPDP%20Readiness/05_User_Stories/user-stories-and-acceptance-criteria.md) |
| **Requirements Traceability Matrix** | 32 RTM rows (`RTM-01`–`RTM-32`) linking business needs, regulatory controls, gaps, requirements, rules, stories, solution components and UAT cases | [RTM (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/04_RTM/requirements-traceability-matrix.csv) |

**Traceability status:** `Portfolio Baseline – Pending Stakeholder / Legal Review`. This is not business, legal or compliance approval. A [requirements quality checklist](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/01-requirements-quality-checklist.md) records the self-review criteria applied.

## Process Analysis & Solution Design

The target-state design translates the requirements into proposed workflows, data flows, policy rules and control expectations. **None of these designs is implemented in a production environment.**

| Design Area | What the Documentation Defines | Direct Link |
|---|---|---|
| **TO-BE workflows and context** | As-is-to-to-be process changes, Mermaid workflow and context diagrams, and proposed operating model | [TO-BE Workflows](./Aarohan%20Finance%20DPDP%20Readiness/02_Process_Maps/02-to-be-workflows-and-process-design.md) |
| **Personal Data Inventory / RoPA** | 16 personal-data domains (`PDI-01`–`PDI-16`) with purposes, data items, systems, retention and processor flows | [Personal Data Inventory](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/02-personal-data-inventory-and-flows.md) |
| **Consent and rights lifecycle** | Standalone Rule 3 notice content, consent capture and withdrawal, grievance and data-principal rights workflows | [Consent and Rights Lifecycle](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/03-consent-and-rights-lifecycle-spec.md) |
| **Retention, archival and deletion** | Category-based retention periods, statutory/legal-hold precedence and erasure decision rules | [Retention and Deletion](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/04-retention-archival-and-deletion-policy-spec.md) |
| **Vendor, processor and security controls** | Proposed processor obligations, DPA expectations, access controls, logging and incident-response coordination | [Vendor and Security Controls](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/05-vendor-processor-and-security-controls.md) |
| **Solution options and recommendation** | Build/buy/partner evaluation criteria and the proposed **Hybrid Decoupled Privacy Layer** recommendation (`DEC-02`) | [Solution Options and Recommendation](./Aarohan%20Finance%20DPDP%20Readiness/09_Solution_Design/06-solution-options-and-recommendation.md) |

## UAT & Validation Documentation

Validation is documented as a **plan**, not as executed testing. No test results, defect closures, business sign-offs or production-readiness conclusions are claimed.

| Validation Artefact | Purpose | Current Status |
|---|---|---|
| [Requirements Quality Checklist](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/01-requirements-quality-checklist.md) | Self-review of atomicity, completeness, consistency, testability, prioritization, legal-question separation and analytics boundary (Phase A synthetic-only analytics isolated) | Portfolio baseline checklist |
| [UAT Strategy and Test Plan](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/02-uat-strategy-and-test-plan.md) | Scope, entry/exit criteria, environment assumptions, severity/retest protocol and data-integrity controls | Plan prepared — **not executed** |
| [UAT Test Cases and Traceability (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/03-uat-test-cases-and-traceability.csv) | 32 traceable cases (`TC-01`–`TC-32`) linked to requirements and solution components | **32 Not Executed** |
| [Defect Log and Sign-Off Checklist](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/04-defect-log-and-signoff-checklist.md) | Execution-ready defect, retest and sign-off templates | Template only — no defects logged, no sign-offs granted |

> [!NOTE]
> No staging test results, defect closure, business sign-off, legal sign-off or production readiness is evidenced anywhere in this repository.

## Technical & Analytical Skills

The table separates evidence delivered in this repository from foundational practice and learning areas.

| Skill Area | Evidence / Context | Honest Status |
|---|---|---|
| **BA documentation and registers** | 47 Markdown documents and 46 CSV files (RTM, RACI, UAT test cases, regulatory source register, synthetic data extracts, query outputs) in the Aarohan case study | **Demonstrated** in the published simulated case study |
| **Process and solution modelling** | Mermaid TO-BE workflows, context and data-flow diagrams, RoPA and solution options analysis | **Demonstrated** in the published simulated case study |
| **Traceability and validation design** | Linked IDs across BRD/FRD/rules/stories/RTM/UAT, quality checklist and test cases | **Demonstrated** in the published simulated case study |
| **Version control and repository presentation** | Git commits, feature branch, pull-request workflow and reviewer-oriented README structure | **Demonstrated** in this repository |
| **SQL** | SQLite schema, KPI queries and 24 data-quality checks on the synthetic Aarohan dataset (`06_Analytics_Workstream/sql/`); additional practice in the separate OLA repository | **Demonstrated on synthetic data** — simulated results; separate OLA repo for independent practice |
| **Microsoft Excel** | Formula-driven KPI analysis workbook (live COUNTIFS/SUMIFS/SUMPRODUCT/NETWORKDAYS formulas) + synthetic dataset workbook (`06_Analytics_Workstream/`) | **Demonstrated on synthetic data** — simulated results, not real-lender performance |
| **Power BI** | Dashboard-ready synthetic dataset / CSV extracts, KPI measures and page handoff provided (`06_Analytics_Workstream/README.md`); dashboard not included in Phase A; OLA repository practice | **In progress / planned** — dashboard to be built; separate OLA practice |
| **Python and analytics support scripts** | Stdlib scripts generating the synthetic dataset, running SQLite analytics and exporting CSV outputs (`06_Analytics_Workstream/scripts/`); workbook builder uses `openpyxl` | **Foundational practice** — build/support scripts, not advanced analytics |

**Important boundary:** The published Aarohan case study includes **Phase A analytics on 100% synthetic / fictional data only** — a synthetic dataset, SQLite schema / KPI / data-quality SQL, a formula-driven Excel KPI workbook and CSV query outputs. The **Power BI dashboard is not included**. Simulated KPI results are not real borrower data and not evidence of any real lender's compliance or performance. The separate [OLA Ride Booking practice repository](https://github.com/shrashti-asati/OLA-Ride-Booking-Project) is shared for transparency about foundational analytics practice, not as part of the BA case-study evidence.

## Tools & Technologies

![Markdown](https://img.shields.io/badge/Markdown-000000?style=flat-square&logo=markdown&logoColor=white)
![CSV Registers](https://img.shields.io/badge/CSV-Registers-0F766E?style=flat-square)
![Mermaid](https://img.shields.io/badge/Mermaid-Diagrams-FF3670?style=flat-square)
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)

| Category | Tools / Formats | Use in This Portfolio |
|---|---|---|
| **Business analysis documentation** | Markdown, structured tables, Mermaid code blocks | Requirements, design, UAT and transition documents |
| **Registers and traceability** | CSV | Regulatory source register, requirements traceability matrix, UAT test register |
| **Diagramming** | Mermaid | TO-BE workflows, context and data-flow diagrams embedded in project documents |
| **Version control** | Git, GitHub | Repository history, issue/PR review workflow and portfolio presentation |
| **Analytics (Aarohan Phase A, synthetic data)** | SQLite / SQL, Microsoft Excel formulas, Python build scripts, CSV | Synthetic-data KPI baseline, 24 data-quality checks and dashboard handoff; **Power BI dashboard not included** |
| **Analytics practice (separate repository)** | SQL, Microsoft Excel, Power BI | Foundational practice via the separate [OLA Ride Booking repository](https://github.com/shrashti-asati/OLA-Ride-Booking-Project) |
| **Learning / roadmap** | Power BI / DAX modelling, advanced SQL and Python for analytics | Planned development only; not claimed as completed in this portfolio |

## Project Gallery

### Published Case Study

| # | Project | Domain | Type / Status | Evidence Focus | Entry Point |
|---|---|---|---|---|---|
| 01 | **Aarohan Finance DPDP Readiness** | FinTech / NBFC / Data Protection | Simulated student BA case study — portfolio baseline; unapproved and not implemented | Regulatory mapping, requirements engineering, process design, traceability, UAT planning, transition documentation, Phase A synthetic-data SQL + Excel analytics | [Open project](./Aarohan%20Finance%20DPDP%20Readiness/README.md) |

### Related Public Practice

| Project | Type | Tools | Scope Note |
|---|---|---|---|
| [OLA Ride Booking Analysis](https://github.com/shrashti-asati/OLA-Ride-Booking-Project) | Separate public analytics practice repository | SQL, Excel, Power BI | Foundational analytics practice; not a BA case study in this repository and not counted toward the Aarohan evidence pack. See the [GitHub profile](https://github.com/shrashti-asati) for all public repositories. |

## Future Portfolio Development Roadmap

The items below are **planned or pending**, not completed deliverables. They are included to show direction without implying results.

| Planned / Pending Item | Status |
|---|---|
| Formalize a digital lending case study on loan-application drop-off and KYC friction, including requirements, process maps and KPI definitions | **Planned** — not yet published |
| Develop a credit-risk monitoring case study covering portfolio indicators, delinquency/DPD and vintage concepts with properly sourced or synthetic data | **Planned** — not yet published |
| Build the Power BI dashboard for the Aarohan Phase A synthetic dataset (handoff, measures and suggested pages in `06_Analytics_Workstream/README.md`) | **Planned** — not yet built |
| Add independent SQL, Excel and Power BI analysis for suitable BA case studies using synthetic or properly licensed data | **Planned** — not started |
| Execute UAT in an authorized staging environment and record defects, retests and approvals for Aarohan only after legal/stakeholder review | **Pending** — not executed; requires authorization |
| Add further reviewed BFSI, payments and credit-risk case studies using the same evidence labels and limitations | **Planned** |

> [!NOTE]
> Roadmap items are intentions for portfolio development. No completion dates, business outcomes, approvals or analytics results are claimed.

## Education & Professional Links

### Education

| Degree | Institution | Location | Dates | Status |
|---|---|---|---|---|
| **Master of Business Administration (MBA) — Business Analytics** | Gyan Ganga Institute of Technology and Science (GGITS) | Jabalpur, Madhya Pradesh, India | 2025–2027 (expected) | Currently pursuing |
| **Bachelor of Commerce (Computer Applications)** | Mata Gujri Mahila Mahavidyalaya | Jabalpur, Madhya Pradesh, India | August 2021 – May 2024 | Completed — CGPA 6.87/10 |

**Certifications:** None are claimed in this portfolio until a completed credential can be verified and linked.

### Professional Links

| Platform | Link |
|---|---|
| **GitHub** | [github.com/shrashti-asati](https://github.com/shrashti-asati) |
| **LinkedIn** | [linkedin.com/in/shrshti-asati123](https://www.linkedin.com/in/shrshti-asati123) |
| **Location** | Jabalpur, Madhya Pradesh, India |
| **Open to** | Entry-level and internship Business Analyst opportunities in FinTech, digital lending and credit risk |

## Evidence, Transparency & Project Status

| Disclosure Area | Status in This Repository |
|---|---|
| **Fictional entity and simulated evidence** | *Aarohan Finance Limited* and *Aarohan QuickLoan* are fictional. Stakeholders, workshops, discovery findings, process states and UAT scenarios are simulated for portfolio demonstration; no real client engagement is claimed. |
| **Project baseline** | The case study contains 105 files (including `.gitignore`) across 13 workstream folders, including 54 Phase A synthetic-data analytics files. Legal and stakeholder review is pending; the RTM status is `Portfolio Baseline – Pending Stakeholder / Legal Review`. |
| **Legal and regulatory status** | The regulatory snapshot is dated 17 December 2026. Thirteen legal questions (`LQ-01`–`LQ-13`) remain open for qualified review. Nothing here is a legal opinion, compliance certification or regulator submission. |
| **UAT status** | 32 UAT cases are defined and **all 32 are `Not Executed`**. No defects are logged; no defect closure, business sign-off, legal sign-off or production readiness is evidenced. |
| **Implementation status** | Workflows, controls, roadmaps, SOPs and architecture options are proposed and not implemented in a production environment. |
| **Analytics scope** | Phase A analytics are included in `06_Analytics_Workstream/` on **100% synthetic / fictional data only** (dataset, SQL, Excel KPI workbook, outputs, scripts). The **Power BI dashboard is not included**. Simulated KPI results (e.g., 96.23% notice/consent coverage; 62.50% LSP gate pass) are scenario outputs, not evidence of any real lender's compliance or performance. |
| **Approvals** | No real legal/compliance approval, business stakeholder sign-off, UAT approval, regulator submission or production authorization has been obtained. |
| **Data, privacy and secrets** | No live customer data, real personal data, credentials or confidential material is included in the project files. |
| **Licensing** | The case-study folder includes its own [CC-BY-4.0 LICENSE](./Aarohan%20Finance%20DPDP%20Readiness/LICENSE). No separate portfolio-level licence is asserted here. |

**Verification entry points:** [Requirements Traceability Matrix (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/04_RTM/requirements-traceability-matrix.csv) · [UAT Test Register (CSV)](./Aarohan%20Finance%20DPDP%20Readiness/07_UAT_and_Testing/03-uat-test-cases-and-traceability.csv) · [Legal Review Questions](./Aarohan%20Finance%20DPDP%20Readiness/08_Legal_and_Regulatory_Analysis/05-legal-review-and-unresolved-questions.md) · [Project QA and Completion Report](./Aarohan%20Finance%20DPDP%20Readiness/11_Case_Study/project-quality-review.md)

## Repository Structure

```text
case-studies/
├── README.md                                      # Portfolio landing page (this file)
└── Aarohan Finance DPDP Readiness/                # Featured BA case study (13 workstream folders; 105 files incl. .gitignore)
    ├── README.md                                  # Project overview, structure and analytics status
    ├── FILE_INVENTORY.md                          # Complete file inventory
    ├── LICENSE                                    # CC-BY-4.0 project licence
    ├── .gitignore                                 # Excludes .pbix / databases; tracks Phase A synthetic SQL + Excel only
    ├── 00_Stakeholder_Map_Problem_Statement/      # 10 files — charter, stakeholders, discovery, gap analysis, RACI CSV
    ├── 01_BRD/                                    # 1 file — business requirements document
    ├── 02_Process_Maps/                           # 2 files — AS-IS pain points and TO-BE process design
    ├── 03_FRD/                                    # 3 files — FRD, NFRs, business rules catalogue
    ├── 04_RTM/                                    # 1 file — requirements traceability matrix (CSV)
    ├── 05_User_Stories/                           # 1 file — user stories and Gherkin acceptance criteria
    ├── 06_Analytics_Workstream/                   # 54 files — Phase A synthetic dataset, SQL, Excel KPI workbook, outputs, scripts (Power BI dashboard not included)
    ├── 07_UAT_and_Testing/                        # 6 files — quality checklist, UAT strategy, 32 test cases CSV, templates, coverage report
    ├── 08_Legal_and_Regulatory_Analysis/          # 6 files — DPDP assessment, applicability, RBI alignment, source register CSV, legal questions
    ├── 09_Solution_Design/                        # 5 files — RoPA, consent/rights, retention, vendor controls, solution options
    ├── 10_Project_Governance_and_Readiness/       # 8 files — roadmap, scope, SOP model, BA approach, evaluation plan, RAID, glossary, decision log
    ├── 11_Case_Study/                             # 3 files — overview, interview defence, project quality review
    └── 12_Evidence/                               # 1 file — evidence README
```

**Navigation note:** This root `README.md` is the portfolio landing page. The [project-level README](./Aarohan%20Finance%20DPDP%20Readiness/README.md) contains the case study's detailed sections and full reading order.
