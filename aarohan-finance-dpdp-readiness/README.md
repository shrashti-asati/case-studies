# Aarohan Finance Limited – DPDP Readiness and Data Protection Requirements Case Study

**Project Type:** Student-created, scenario-based Business Analyst portfolio case study<br>
**Baseline Date:** December 2026 | **Regulatory Research Snapshot:** 17 December 2026 | **Target DPDP Phase III Date:** 13 May 2027<br>
**Methodology:** IIBA Business Analysis Standard / BABOK® v3 (Hybrid) | **Licence:** [CC-BY-4.0](./LICENSE)

> [!IMPORTANT]
> **Fictional Case Study & Analytics Exclusion Disclosure:**
> - **Aarohan Finance Limited (AFL)** (*Aarohan QuickLoan*) is a fictional Indian retail NBFC case study. Simulated workshops, assumed departments, proposed designs, and unexecuted UAT specifications are explicitly labelled and do **not** constitute legal advice, regulatory certification, or a real implementation.
> - **Strict Analytics Exclusion:** SQL queries, Excel analytical workbooks, Power BI dashboards, KPI calculations, and synthetic raw datasets are **excluded** and reserved for independent student execution later (see [Analytics Scope Handoff Note](./analytics-handoff/01-analytics-scope-handoff-note.md)).

---

## Table of Contents

- [Project Overview](#project-overview)
- [Business Context & Problem Statement](#business-context--problem-statement)
- [Business Objectives](#business-objectives)
- [Project Scope & Exclusions](#project-scope--exclusions)
- [BA Approach & Lifecycle](#ba-approach--lifecycle)
- [Stakeholders & Business Impact](#stakeholders--business-impact)
- [Key Deliverables](#key-deliverables)
- [Requirements & Traceability Approach](#requirements--traceability-approach)
- [UAT & Validation Approach](#uat--validation-approach)
- [Tools & Techniques](#tools--techniques)
- [Repository Navigation & Reading Order](#repository-navigation--reading-order)
- [Project Limitations & Pending Activities](#project-limitations--pending-activities)
- [Simulated Case Study Disclaimer](#simulated-case-study-disclaimer)

---

## Project Overview

This is an end-to-end, **non-analytical Business Analyst portfolio case study** for fictional Indian retail NBFC *Aarohan Finance Limited* (*Aarohan QuickLoan*). It demonstrates a full BA lifecycle: initiation and governance, regulatory research, simulated discovery, requirements engineering, target process and solution design, UAT planning, and transition readiness ahead of **DPDP Phase III (13 May 2027)**.

The repository contains **41 project files** across eight workstream folders. It is a documentation and requirements-design portfolio only; no production system, live customer data, executed testing, or analytics implementation is included.

### Executive Overview (STAR)

- **Situation:** Under MeitY's phased commencement (`G.S.R. 843(E)`, `G.S.R. 844(E)`, `G.S.R. 846(E)`), DPDP Phase I (13 Nov 2025 — DPBI) and Phase II (13 Nov 2026 — Rule 4 Consent Managers) are already in force, while **the main Data Fiduciary obligations and rights commence on 13 May 2027** alongside **RBI Digital Lending Directions 2025**, NBFC-specific KYC requirements, **PMLA 2002**, **CICRA 2005**, **RBI Integrated Ombudsman Scheme 2026**, and **CERT-In cyber incident reporting**. Applicability and clause-level interpretations are documented as review items rather than legal conclusions.
- **Task:** Apply a non-analytical BA lifecycle to analyse potentially overlapping regulations and produce requirements, TO-BE designs, UAT plans, and transition-readiness artefacts.
- **Action:** Mapped 19 regulatory controls (`REG-01`–`REG-19`), 13 legal questions (`LQ-01`–`LQ-13`), 13 AS-IS gaps (`GAP-01`–`GAP-13`), 11 BRs (`BR-01`–`BR-11`), 28 FRs (`FR-01`–`FR-28`), 10 NFRs (`NFR-01`–`NFR-10`), 20 Business Rules (`BRL-01`–`BRL-20`), 24 User Stories (`US-01`–`US-24`), 8 Solution Components (`SOL-01`–`SOL-08`), 16 RoPA domains (`PDI-01`–`PDI-16`), and 32 UAT cases (`TC-01`–`TC-32`) with traceability mappings pending stakeholder/legal review.
- **Result:** Produced a portfolio BA specification pack that identifies and documents proposed reconciliations for DPDP erasure, PMLA/KYC retention, credit-information reporting, grievance handling and incident response, and recommends a **Hybrid Decoupled Privacy Layer** (`DEC-02`). Legal interpretations and regulatory applicability remain subject to qualified review; see the Legal Review Questions and source register.

---

## Business Context & Problem Statement

*Aarohan Finance Limited (AFL)* is a fictional mid-sized, RBI-registered, non-deposit-taking retail NBFC offering personal loans, MSME working capital loans, and consumer durable financing through the *Aarohan QuickLoan* app, web portal, LSP digital lending apps (DLAs), and branch channels.

In the simulated baseline state, AFL:

- Uses a bundled English T&C checkbox instead of standalone, multilingual **Rule 3** notices.
- Captures optional marketing/cross-sell consent without a clean separation from mandatory loan processing.
- Tracks data-principal rights and grievances through manual email/spreadsheet processes.
- Retains personal data indefinitely without a category-based retention and legal-hold model.
- Shares data with LSPs, KYC/V-CIP agencies, CICs, and cloud/SMS vendors under non-standardized clauses and inconsistent controls.
- Lacks a coordinated workflow across **CERT-In**, applicable **RBI**, and **DPDP Rule 7** incident-reporting clocks.

With **DPDP Phase III substantive obligations effective 13 May 2027**, and applicable **RBI Digital Lending (2025)**, **PMLA / NBFC KYC**, **CICRA 2005**, **RB-IOS 2026**, and **CERT-In** obligations already active or overlapping, the simulated problem is:

> AFL lacks standalone Rule 3 notices, Consent Manager readiness, legally reviewed retention-aware erasure, and coordinated incident-notification workflows. Without structured BA requirements and solution design before May 2027, AFL risks statutory penalty exposure under the DPDP Schedule (up to ₹250 crore, depending on the contravention), RBI supervisory findings, and lending disruption.

This is a simulated problem statement for portfolio demonstration, not a real engagement or legal determination.

---

## Business Objectives

The project pursued five objectives (see [Scope, Objectives, and Exclusions](./01-initiation-and-governance/02-scope-and-objectives.md)):

1. **Regulatory Reconciliation:** Harmonize the DPDP Act 2023 / Rules 2025 with RBI Digital Lending Directions 2025, PMLA 2002, CICRA 2005, CERT-In reporting for specified incidents, and RBI Ombudsman escalation conditions under RB-IOS 2026 ahead of 13 May 2027.
2. **Current-State Discovery & Gap Diagnosis:** Document simulated AS-IS data flows across *Aarohan QuickLoan*, web portal, LOS/LMS, CRM, and LSPs; isolate root causes and compliance gaps (`GAP-01`–`GAP-13`).
3. **Requirements Engineering:** Specify testable, atomic, prioritized BRD, FRD, NFRs, Business Rules, User Stories, and a linked RTM.
4. **Target Process & Solution Design:** Architect TO-BE workflows, Personal Data Inventory (RoPA), consent and rights lifecycle, category-based statutory retention and legal-hold specifications, vendor/security controls, and build-vs-buy options.
5. **Validation & Transition Planning:** Deliver requirements quality checks, a UAT strategy and test register (plan only), a phased roadmap to May 2027, SOP/training handover material, and an analytics handoff.

**Portfolio success criteria** (`SC-01`–`SC-05`) are defined in the [Project Charter](./01-initiation-and-governance/01-project-charter.md): complete regulatory mapping, two-way traceability, explicit legal-hold precedence, transparent labelling of simulated/unexecuted work, and strict analytics exclusion.

---

## Project Scope & Exclusions

| Dimension | In Scope | Out of Scope / Excluded |
|---|---|---|
| **Products & Channels** | Personal loans, MSME working capital, consumer durable financing via *Aarohan QuickLoan* app, web portal, and LSP DLAs. | Corporate treasury, institutional wholesale lending, and non-Indian subsidiaries (none assumed). |
| **Data Principals** | Retail/MSME borrowers, loan applicants, co-applicants, guarantors, and DPDP nominees (`Sec. 14`). | Deep-dive HRMS/payroll redesign (employee data flagged in RoPA only; deferred to HR Phase 2). |
| **Ecosystem & Vendors** | LSPs, Digital Lending Apps (DLAs), KYC/V-CIP agencies, CICs, Account Aggregators, cloud and SMS vendors. | Unrelated corporate facilities/procurement vendors without borrower PII access. |
| **BA Lifecycle** | Initiation, regulatory research, simulated discovery, BRD/FRD/NFR/Rules/Stories/RTM, TO-BE design, UAT planning, transition readiness. | Software coding/deployment, formal legal opinions (`LQ-*` logged for counsel), and live UAT execution. |
| **Data & BI Analytics** | Future evaluation KPI criteria (`07-03`) and the [Analytics Scope Handoff Note](./analytics-handoff/01-analytics-scope-handoff-note.md). | **SQL queries, Excel analytical workbooks, Power BI `.pbix` dashboards, synthetic raw datasets, and KPI calculations (strictly excluded).** |

The master Personal Data Inventory covers `PDI-01`–`PDI-16`. The analytics handoff intentionally covers only `PDI-01`–`PDI-15`; `PDI-16` (HR data) is deferred to a separate Phase 2 workstream.

---

## BA Approach & Lifecycle

The project uses a **BABOK® v3-informed hybrid approach**: a baselined governance spine (regulatory controls, BRD, business rules, RTM) plus iterative delivery packaging (prioritized user stories with Gherkin acceptance criteria).

| BABOK® v3 Knowledge Area | Applied Practices | Key Repository Outputs |
|---|---|---|
| BA Planning & Monitoring | Hybrid approach, stakeholder RACI, RAID/decision logs, ID governance | `01-initiation-and-governance/*` |
| Elicitation & Collaboration | Regulatory/document review, structured interview guide, simulated findings | `03-business-discovery/01–02` |
| Requirements Life Cycle Management | MoSCoW prioritization, baseline rules, two-way RTM and impact analysis | `04-requirements-engineering/06-*` |
| Strategy Analysis | AS-IS mapping, root causes, gap analysis, solution options and recommendation | `03-business-discovery/03–04`, `05-06` |
| Requirements Analysis & Design Definition | BRD, FRD, NFRs, Business Rules, Stories, TO-BE BPMN, RoPA, policy specs | `04-*`, `05-*` |
| Solution Evaluation | Requirements quality checklist, UAT test design, future KPI monitoring framework | `06-*`, `07-03`, `analytics-handoff/` |

**Lifecycle order:** `01` Initiation & Governance → `02` Regulatory & Domain Research → `03` Business Discovery → `04` Requirements Engineering → `05` Solution & Process Design → `06` Validation & UAT → `07` Transition & Delivery → `analytics-handoff` (scope boundary only).

The approach and proposed communication cadence are documented in the [BA Approach and Communication Plan](./01-initiation-and-governance/04-ba-approach-and-communication-plan.md). No live workshops or approvals were held; the cadence is a proposed governance schedule.

---

## Stakeholders & Business Impact

All stakeholders are **assumed functional personas** in the fictional AFL operating model (see [Stakeholder Register and RACI](./01-initiation-and-governance/03-stakeholder-register-and-raci.md)).

| ID | Assumed Persona | Primary Interest |
|---|---|---|
| `STK-01` | Chief Risk Officer — Executive Sponsor | Regulatory readiness, risk posture, controlled budget |
| `STK-02` | Chief Compliance Officer & Privacy / Data Processing Contact | Rule 3 notices, Rule 7 breach orchestration, SDF readiness, SLA adherence |
| `STK-03` | General Counsel / External Privacy Counsel | Legal questions `LQ-01`–`LQ-13`, retention, CICRA, DPAs |
| `STK-04` | Chief Information Security Officer | Rule 6 safeguards, log retention, 6h/72h breach clocks |
| `STK-05` | Head of IT & Digital Channels | LOS/LMS integration, India residency, onboarding continuity |
| `STK-06` | Enterprise / Solution Architect | Decoupled consent and rights architecture, CM adapter |
| `STK-07` | Head of Lending Operations & Underwriting | KFS/KYC flow, minor `<18` gate, credit rules |
| `STK-08` | Customer Service & Grievance Redressal Officer | Unified DSAR/grievance portal, escalation timers |
| `STK-09` | QA & UAT Lead | Testable requirements, Gherkin criteria, RTM-to-UAT coverage |
| `STK-10` | LSPs, KYC Agencies, CICs, Cloud/SMS Vendors | Consent-token APIs, DLA reporting evidence, DPAs |
| `STK-11` | Retail & MSME Borrowers / Applicants | Multilingual notices, easy withdrawal, fast rights resolution |
| `STK-12` | Board Risk & IT Strategy Committee | Outsourcing, DPIA/FREE-AI governance, regulatory milestones |

**Business impact (proposed, not implemented):** the target design aims to reduce regulatory penalty and supervisory exposure, replace manual consent and grievance tracking with traceable digital workflows, separate statutory retention from purgeable personal data, strengthen vendor and branch data controls, and prepare dual-clock incident response. Benefits are proposed outcomes, not measured results.

---

## Key Deliverables

| # | Folder | Key Deliverables |
|---|---|---|
| 01 | **[01-initiation-and-governance/](./01-initiation-and-governance/01-project-charter.md)** | [Project Charter](./01-initiation-and-governance/01-project-charter.md) · [Scope & Objectives](./01-initiation-and-governance/02-scope-and-objectives.md) · [Stakeholder Register & RACI](./01-initiation-and-governance/03-stakeholder-register-and-raci.md) · [BA Approach & Comms](./01-initiation-and-governance/04-ba-approach-and-communication-plan.md) · [RAID Log](./01-initiation-and-governance/05-raid-log.md) · [Glossary](./01-initiation-and-governance/06-glossary.md) · [Decision & Change Log](./01-initiation-and-governance/07-decision-and-change-log.md) |
| 02 | **[02-regulatory-and-domain-research/](./02-regulatory-and-domain-research/01-dpdp-act-and-rules-assessment.md)** | [DPDP Act & Rules Assessment](./02-regulatory-and-domain-research/01-dpdp-act-and-rules-assessment.md) · [Commencement & Applicability Matrix](./02-regulatory-and-domain-research/02-commencement-and-applicability-matrix.md) · [RBI/PMLA/CICRA Alignment](./02-regulatory-and-domain-research/03-rbi-nbfc-regulatory-alignment.md) · [Regulatory Source Register CSV](./02-regulatory-and-domain-research/04-regulatory-source-register.csv) · [Legal Review Questions](./02-regulatory-and-domain-research/05-legal-review-and-unresolved-questions.md) |
| 03 | **[03-business-discovery/](./03-business-discovery/01-discovery-plan-and-interview-guide.md)** | [Discovery Plan & Interview Guide](./03-business-discovery/01-discovery-plan-and-interview-guide.md) · [Simulated Discovery Findings](./03-business-discovery/02-simulated-discovery-findings.md) · [AS-IS Processes & Pain Points](./03-business-discovery/03-as-is-process-and-pain-points.md) · [Gap Analysis & Business Needs](./03-business-discovery/04-gap-analysis-and-business-needs.md) |
| 04 | **[04-requirements-engineering/](./04-requirements-engineering/01-business-requirements-document-brd.md)** | [BRD](./04-requirements-engineering/01-business-requirements-document-brd.md) · [FRD](./04-requirements-engineering/02-functional-requirements-document-frd.md) · [NFRs](./04-requirements-engineering/03-non-functional-requirements.md) · [Business Rules Catalogue](./04-requirements-engineering/04-business-rules-catalogue.md) · [User Stories & Gherkin ACs](./04-requirements-engineering/05-user-stories-and-acceptance-criteria.md) · [Requirements Traceability Matrix CSV](./04-requirements-engineering/06-requirements-traceability-matrix.csv) |
| 05 | **[05-solution-and-process-design/](./05-solution-and-process-design/01-to-be-workflows-and-diagrams.md)** | [TO-BE Workflows & Context](./05-solution-and-process-design/01-to-be-workflows-and-diagrams.md) · [Personal Data Inventory & Flows](./05-solution-and-process-design/02-personal-data-inventory-and-flows.md) · [Consent & Rights Lifecycle](./05-solution-and-process-design/03-consent-and-rights-lifecycle-spec.md) · [Retention, Archival & Deletion Spec](./05-solution-and-process-design/04-retention-archival-and-deletion-policy-spec.md) · [Vendor & Security Controls](./05-solution-and-process-design/05-vendor-processor-and-security-controls.md) · [Solution Options & Recommendation](./05-solution-and-process-design/06-solution-options-and-recommendation.md) |
| 06 | **[06-validation-and-uat/](./06-validation-and-uat/01-requirements-quality-checklist.md)** | [Requirements Quality Checklist](./06-validation-and-uat/01-requirements-quality-checklist.md) · [UAT Strategy & Test Plan](./06-validation-and-uat/02-uat-strategy-and-test-plan.md) · [UAT Test Cases & Traceability CSV](./06-validation-and-uat/03-uat-test-cases-and-traceability.csv) · [Defect Log & Sign-Off Checklist](./06-validation-and-uat/04-defect-log-and-signoff-checklist.md) |
| 07 | **[07-transition-and-delivery/](./07-transition-and-delivery/01-implementation-roadmap-and-readiness.md)** | [Implementation Roadmap & Readiness](./07-transition-and-delivery/01-implementation-roadmap-and-readiness.md) · [Training, SOP & Handover Pack](./07-transition-and-delivery/02-training-sop-and-handover-pack.md) · [Post-Implementation Evaluation Plan](./07-transition-and-delivery/03-post-implementation-evaluation-plan.md) · [Interview Defence & Summary](./07-transition-and-delivery/04-interview-defence-and-portfolio-summary.md) · [Project QA & Completion Report](./07-transition-and-delivery/05-project-qa-and-completion-report.md) |
| 08 | **[analytics-handoff/](./analytics-handoff/01-analytics-scope-handoff-note.md)** | [Analytics Scope Handoff Note](./analytics-handoff/01-analytics-scope-handoff-note.md) |

---

## Requirements & Traceability Approach

The requirements are organized as a linked ID system managed in Markdown and CSV:

| Artifact Family | Defined Scope | Primary Location |
|---|---|---|
| Regulatory controls | `REG-01`–`REG-19` | [Regulatory Assessment](./02-regulatory-and-domain-research/01-dpdp-act-and-rules-assessment.md), [Applicability Matrix](./02-regulatory-and-domain-research/02-commencement-and-applicability-matrix.md) |
| Legal review questions | `LQ-01`–`LQ-13` | [Legal Review Questions](./02-regulatory-and-domain-research/05-legal-review-and-unresolved-questions.md) |
| Gaps and business needs | `GAP-01`–`GAP-13`, `BN-01`–`BN-09` | [Gap Analysis](./03-business-discovery/04-gap-analysis-and-business-needs.md) |
| Business requirements | `BR-01`–`BR-11` | [BRD](./04-requirements-engineering/01-business-requirements-document-brd.md) |
| Functional / non-functional requirements | `FR-01`–`FR-28`, `NFR-01`–`NFR-10` | [FRD](./04-requirements-engineering/02-functional-requirements-document-frd.md), [NFRs](./04-requirements-engineering/03-non-functional-requirements.md) |
| Business rules | `BRL-01`–`BRL-20` | [Business Rules Catalogue](./04-requirements-engineering/04-business-rules-catalogue.md) |
| User stories | `US-01`–`US-24` | [User Stories and Acceptance Criteria](./04-requirements-engineering/05-user-stories-and-acceptance-criteria.md) |
| Solution components and data inventory | `SOL-01`–`SOL-08`, `PDI-01`–`PDI-16` | [Solution Design](./05-solution-and-process-design/01-to-be-workflows-and-diagrams.md), [Personal Data Inventory](./05-solution-and-process-design/02-personal-data-inventory-and-flows.md) |
| UAT cases | `TC-01`–`TC-32` | [UAT Test Cases and Traceability CSV](./06-validation-and-uat/03-uat-test-cases-and-traceability.csv) |
| Traceability matrix | `RTM-01`–`RTM-32` | [Requirements Traceability Matrix CSV](./04-requirements-engineering/06-requirements-traceability-matrix.csv) |

**Traceability method:** each RTM row links a business need, regulatory control, gap, business requirement, functional/NFR requirement, business rule, user story, solution component, and UAT case. All defined IDs in the traceable families (`BN`, `REG`, `GAP`, `BR`, `FR`, `NFR`, `BRL`, `US`, `SOL`, `TC`) appear in the 32-row RTM, and RTM references resolve to defined IDs. The RTM status is **“Portfolio Baseline – Pending Stakeholder / Legal Review”**; it is not business approval or sign-off.

**Prioritization and acceptance:** requirements use MoSCoW (`Must Have`, `Should Have`); user stories use Gherkin `Given / When / Then` acceptance criteria. Open legal interpretations are tracked separately as `LQ-01`–`LQ-13` rather than being resolved by assertion.

---

## UAT & Validation Approach

- **Requirements quality:** the [Requirements Quality Checklist](./06-validation-and-uat/01-requirements-quality-checklist.md) records BABOK® v3 verification and cross-document validation checks (atomicity, completeness, consistency, unambiguity, testability, prioritization, legal-question separation, simulation labelling, analytics exclusion).
- **UAT design:** the [UAT Strategy and Test Plan](./06-validation-and-uat/02-uat-strategy-and-test-plan.md) defines scope, entry/exit criteria, environment assumptions, severity/retest protocol, and data-integrity controls for future execution.
- **Test register:** the [UAT Test Cases and Traceability CSV](./06-validation-and-uat/03-uat-test-cases-and-traceability.csv) contains 32 cases (`TC-01`–`TC-32`) linked to `BR`, `FR`/`NFR`, `BRL`, and `SOL` IDs, with `Execution_Status = Not Executed` for every case.
- **Defect and sign-off templates:** the [Defect Log and Sign-Off Checklist](./06-validation-and-uat/04-defect-log-and-signoff-checklist.md) is an execution-ready template. No defects have been logged and no sign-offs have been granted.

**Validation status:** UAT is **planned, not executed**. No staging test results, defect closure, business sign-off, legal sign-off, or production readiness is claimed.

---

## Tools & Techniques

| BA Area | Tools / Techniques Used | Where Evidenced |
|---|---|---|
| Governance and planning | RACI matrix, RAID log, decision/change log, glossary, ID conventions | [01-initiation-and-governance/](./01-initiation-and-governance/01-project-charter.md) |
| Regulatory research | Document review, source register, applicability matrix, legal-question log | [02-regulatory-and-domain-research/](./02-regulatory-and-domain-research/01-dpdp-act-and-rules-assessment.md) |
| Discovery and analysis | Interview guide, simulated discovery findings, AS-IS process mapping, pain-point and gap analysis | [03-business-discovery/](./03-business-discovery/01-discovery-plan-and-interview-guide.md) |
| Requirements engineering | BRD, FRD, NFRs, business rules catalogue, MoSCoW prioritization, Gherkin acceptance criteria, two-way RTM | [04-requirements-engineering/](./04-requirements-engineering/01-business-requirements-document-brd.md) |
| Solution and process design | TO-BE workflows (Mermaid), personal data inventory / RoPA, consent lifecycle, retention policy, vendor and security controls, options analysis | [05-solution-and-process-design/](./05-solution-and-process-design/01-to-be-workflows-and-diagrams.md) |
| Validation and UAT planning | Requirements quality checklist, UAT strategy, CSV test register, defect log template, sign-off checklist | [06-validation-and-uat/](./06-validation-and-uat/01-requirements-quality-checklist.md) |
| Transition and evaluation | Phased roadmap, SOP/training handover, KPI evaluation plan, interview defence guide, QA completion report | [07-transition-and-delivery/](./07-transition-and-delivery/01-implementation-roadmap-and-readiness.md) |
| Documentation and version control | Markdown, CSV registers, Mermaid diagrams, Git/GitHub repository presentation | This repository |

No SQL, Excel analytical workbooks, Power BI dashboards, or synthetic datasets were created or executed.

---

## Repository Navigation & Reading Order

```text
aarohan-finance-dpdp-readiness/
├── README.md
├── LICENSE                                        # CC-BY-4.0 licence
├── .gitignore
├── 01-initiation-and-governance/                  # Charter, scope, RACI, BA plan, RAID, glossary, decisions
├── 02-regulatory-and-domain-research/             # DPDP, RBI/PMLA/CICRA alignment, source CSV, legal Qs
├── 03-business-discovery/                         # Interview guide, simulated findings, AS-IS flows, gaps
├── 04-requirements-engineering/                   # BRD, FRD, NFRs, business rules, user stories, RTM CSV
├── 05-solution-and-process-design/                # TO-BE flows, RoPA, consent/retention/security specs, options
├── 06-validation-and-uat/                         # Quality checklist, UAT plan, test cases CSV, defect template
├── 07-transition-and-delivery/                    # Roadmap, SOP handover, evaluation plan, interview guide, QA report
└── analytics-handoff/                             # Non-analytical scope boundary for future SQL/BI track
```

**Suggested reading order:**

1. Start with the [Project Charter](./01-initiation-and-governance/01-project-charter.md) and [Scope, Objectives, and Exclusions](./01-initiation-and-governance/02-scope-and-objectives.md).
2. Review the [Regulatory Assessment](./02-regulatory-and-domain-research/01-dpdp-act-and-rules-assessment.md), [Commencement & Applicability Matrix](./02-regulatory-and-domain-research/02-commencement-and-applicability-matrix.md), and [Regulatory Source Register](./02-regulatory-and-domain-research/04-regulatory-source-register.csv).
3. Follow simulated discovery through the [Discovery Plan](./03-business-discovery/01-discovery-plan-and-interview-guide.md), [Discovery Findings](./03-business-discovery/02-simulated-discovery-findings.md), [AS-IS Processes](./03-business-discovery/03-as-is-process-and-pain-points.md), and [Gap Analysis](./03-business-discovery/04-gap-analysis-and-business-needs.md).
4. Read the [BRD](./04-requirements-engineering/01-business-requirements-document-brd.md), [FRD](./04-requirements-engineering/02-functional-requirements-document-frd.md), [NFRs](./04-requirements-engineering/03-non-functional-requirements.md), [Business Rules](./04-requirements-engineering/04-business-rules-catalogue.md), [User Stories](./04-requirements-engineering/05-user-stories-and-acceptance-criteria.md), and [RTM](./04-requirements-engineering/06-requirements-traceability-matrix.csv).
5. Review the [TO-BE Workflows](./05-solution-and-process-design/01-to-be-workflows-and-diagrams.md), [Personal Data Inventory](./05-solution-and-process-design/02-personal-data-inventory-and-flows.md), consent/retention/security specifications, and [Solution Recommendation](./05-solution-and-process-design/06-solution-options-and-recommendation.md).
6. Inspect the [Requirements Quality Checklist](./06-validation-and-uat/01-requirements-quality-checklist.md), [UAT Strategy](./06-validation-and-uat/02-uat-strategy-and-test-plan.md), [UAT Test Cases](./06-validation-and-uat/03-uat-test-cases-and-traceability.csv), and [Defect Log Template](./06-validation-and-uat/04-defect-log-and-signoff-checklist.md).
7. Finish with the [Implementation Roadmap](./07-transition-and-delivery/01-implementation-roadmap-and-readiness.md), [Training and SOP Handover](./07-transition-and-delivery/02-training-sop-and-handover-pack.md), [Post-Implementation Evaluation Plan](./07-transition-and-delivery/03-post-implementation-evaluation-plan.md), [Interview Defence Summary](./07-transition-and-delivery/04-interview-defence-and-portfolio-summary.md), [Project QA Report](./07-transition-and-delivery/05-project-qa-and-completion-report.md), and [Analytics Scope Handoff](./analytics-handoff/01-analytics-scope-handoff-note.md).

**Final project status:** non-analytical BA documentation portfolio baseline. SQL analysis, Excel analytical workbooks, Power BI dashboards, and synthetic datasets are intentionally outside this published scope and are not represented as completed deliverables.

---

## Project Limitations & Pending Activities

- **Simulated evidence:** discovery findings, stakeholders, operating assumptions, process states, and UAT scenarios are simulated for this portfolio case study. No real client engagement is claimed.
- **Regulatory research is a snapshot:** the source register was refreshed to direct official instruments where available (25 source rows, `SRC-01`–`SRC-25`), including RB-IOS 2026 and RBI NBFC cybersecurity Directions 2026. Applicability is conditional on the fictional NBFC's actual layer, asset size, products, and operating model; the entity's layer and asset size are not established.
- **Open legal questions:** `LQ-01`–`LQ-13` and clause-level interpretations require qualified legal/compliance review. This repository is not a legal opinion or compliance certification.
- **No approvals:** no real legal/compliance sign-off, business stakeholder approval, or regulator submission has been obtained.
- **UAT not executed:** all 32 test cases remain `Not Executed`; no defects have been logged; no defect closure, business sign-off, or production readiness is evidenced.
- **No implementation:** solution designs, roadmaps, SOPs, and controls are proposed and not implemented in a production environment.
- **Analytics excluded:** SQL queries, Excel analytical workbooks, Power BI dashboards, KPI calculations, and synthetic datasets are out of scope. The analytics handoff note defines a future scope boundary only.
- **Data inventory boundary:** `PDI-01`–`PDI-16` are documented in the personal data inventory; the analytics handoff covers `PDI-01`–`PDI-15`, with `PDI-16` (HR data) deferred to a separate Phase 2 workstream.
- **Pending activities for a real engagement:** qualified legal review of open questions and applicability, stakeholder review and approval of requirements, execution of UAT in an authorised staging environment, defect logging and retesting, and production implementation planning with the regulated entity's owners.

---

## Simulated Case Study Disclaimer

This is a **fictional, simulated student Business Analyst portfolio case study**. *Aarohan Finance Limited* and *Aarohan QuickLoan* are fictional. Its documents show portfolio-level analysis, requirements design, and test planning — not a legal opinion, regulatory certification, approved implementation, production-ready solution, or evidence of executed testing.

No real legal/compliance sign-off, business stakeholder approval, production implementation, regulator submission, or executed UAT is claimed. Entity-specific legal applicability (including NBFC layer, asset size, RB-IOS coverage, and 2027 RBI conduct requirements) must be confirmed by the regulated entity's authorised Compliance and Legal owners before implementation. Do not rely on this repository for compliance, legal, or production decisions.

The 32 UAT cases are defined but remain **Not Executed**. Publication of this repository is for portfolio presentation only and does not imply legal, compliance, stakeholder, or production approval.
