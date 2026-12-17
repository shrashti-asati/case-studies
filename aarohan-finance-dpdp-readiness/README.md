# Aarohan Finance Limited — DPDP Readiness & Data Protection BA Case Study

> End-to-end Business Analyst portfolio case study for a fictional Indian retail NBFC (*Aarohan Finance Limited* / *Aarohan QuickLoan*): regulatory gap analysis, BRD, FRD, NFRs, business rules, user stories, AS-IS/TO-BE process flows, Requirements Traceability Matrix (RTM), UAT plan, and transition readiness ahead of DPDP Phase III (**13 May 2027**).

**Role:** Business Analyst | **Domain:** BFSI / Digital Lending & Privacy Compliance (India)  
**Baseline Date:** December 2026 | **Target DPDP Phase III Deadline:** 13 May 2027  
**Methodology:** IIBA Business Analysis Standard / BABOK® v3 (Hybrid) | **Licence:** [CC-BY-4.0](./LICENSE)

> [!IMPORTANT]
> **Portfolio & Scope Disclosure:**
> - **Fictional Scenario:** *Aarohan Finance Limited (AFL)* and *Aarohan QuickLoan* are fictional. Discovery findings, stakeholder personas, proposed designs, and unexecuted UAT specifications are simulated for portfolio demonstration and do **not** represent real client work, legal advice, regulatory certification, or a production implementation.
> - **Analytics Excluded:** SQL scripts, Excel workbooks, Power BI `.pbix` dashboards, and synthetic raw datasets are intentionally excluded from this non-analytical BA baseline (see [Analytics Scope Handoff Note](./analytics-handoff/01-analytics-scope-handoff-note.md)).

---

## Table of Contents
- [Case Study Scenario & Business Problem](#case-study-scenario--business-problem)
- [Project Objectives & My Role](#project-objectives--my-role)
- [AS-IS vs. Proposed TO-BE Overview](#as-is-vs-proposed-to-be-overview)
- [Key Deliverables](#key-deliverables)
- [Repository Structure](#repository-structure)
- [Suggested Reading Order](#suggested-reading-order)
- [Tools & BA Techniques](#tools--ba-techniques)
- [Project Status & Evidence Notes](#project-status--evidence-notes)
- [Author](#author)

---

## Case Study Scenario & Business Problem

Under MeitY's phased commencement (`G.S.R. 843(E)`, `G.S.R. 844(E)`, `G.S.R. 846(E)`), DPDP Phase I (13 Nov 2025 — DPBI establishment) and Phase II (13 Nov 2026 — Rule 4 Consent Managers) are active, while **Phase III substantive obligations take effect on 13 May 2027** alongside **RBI (Digital Lending) Directions, 2025**, **RBI (NBFC – KYC) Directions, 2025**, **PMLA 2002**, **CICRA 2005**, **RBI Integrated Ombudsman Scheme, 2026 (RB-IOS 2026)**, and **CERT-In Directions**.

In the simulated baseline state, AFL faces overlapping compliance and operational gaps:
- Bundled 14-page English T&C checkboxes instead of standalone, multilingual **Rule 3** notices.
- Immediate CRM PII persistence without an `<18` age gate or granular consent receipts.
- Manual email-based consent opt-outs and DSAR/grievance tracking risking the 30-day RBI Ombudsman escalation threshold.
- Unclear boundaries between DPDP erasure rights (`Sec. 8(7)`) and statutory PMLA/KYC/CICRA record retention.
- Emailed branch KYC scans, static-password recovery CSVs, 90-day SIEM log purges, and no 72-hour DPBI breach workflow.

---

## Project Objectives & My Role

In this self-initiated portfolio case study, I carried out the end-to-end non-analytical Business Analysis lifecycle:
- **Initiation & Governance:** Defined the charter, scope boundaries, RACI matrix, RAID log, glossary, and architecture decision log (`DEC-01`–`DEC-07`).
- **Regulatory & Domain Analysis:** Mapped 18 statutory obligations (`REG-01`–`REG-18`), built a 21-item source register, and separated 12 open legal review questions (`LQ-01`–`LQ-12`) for Counsel sign-off.
- **Discovery & Gap Analysis:** Documented simulated stakeholder interviews, 4 AS-IS Mermaid process flows, 10 pain points, and 12 gaps mapped to 8 business needs (`BN-01`–`BN-08`).
- **Requirements Engineering:** Authored the BRD (`BR-01`–`BR-10`), FRD (`FR-01`–`FR-22`), NFRs (`NFR-01`–`NFR-10`), Business Rules Catalogue (`BRL-01`–`BRL-16`), 14 User Stories with Gherkin acceptance criteria, and a 100% two-way **Requirements Traceability Matrix (RTM)**.
- **Solution Design & UAT Planning:** Designed TO-BE process flows (`SOL-01`–`SOL-08`, recommending a **Hybrid Decoupled Privacy Layer**), a 16-domain RoPA/data inventory (`PDI-01`–`PDI-16`), retention/vendor specs, and 24 UAT test cases (`TC-01`–`TC-24`).

---

## AS-IS vs. Proposed TO-BE Overview

| Area | Simulated AS-IS | Proposed TO-BE Design |
|---|---|---|
| **Privacy Notice & Consent** | Single bundled English T&C checkbox | Standalone multilingual Rule 3 notice (`EN/HI/MR/TA`) + granular `P01`–`P04` toggles (`SOL-01`) |
| **Underage Gate** | Unvalidated DOB stored directly in CRM | Pre-persistence `<18` gate (`HTTP 422`, zero PII written) + Rule 11 branch queue |
| **Consent Withdrawal & CM** | Manual email opt-out (5–10 days); LSPs unnotified | `<=2`-tap withdrawal + `<60s` LSP webhook + Rule 4 Consent Manager adapter (`SOL-02`) |
| **Rights & Grievances** | Shared Excel tracker (18–45 days) | Authenticated Rights & GRO Portal (`SOL-03`) with 15d target / 30d hard cap |
| **Erasure vs. Statutory Hold** | Indefinite storage; ad-hoc deletion stalls | Category-based retention engine (`SOL-04`) separating statutory holds from purgeable PII |
| **Security & Vendors** | Branch KYC emails; recovery CSVs; 90d logs | AES-256 + masking, branch DLP, `>=365d` SIEM (`SOL-05`), CIMS/DPA-gated APIs (`SOL-06`) |
| **Breach Response** | CERT-In-only manual playbook | Dual-clock SOAR (`SOL-07`) for CERT-In/RBI reporting and 72h DPBI + user notices |

---

## Key Deliverables

| # | Area | Core Deliverables | Location |
|---|---|---|---|
| 01 | **Initiation & Governance** | Project Charter, Scope, Stakeholder RACI, BA Approach, RAID Log, Glossary, Decision Log | [01-initiation-and-governance/](./01-initiation-and-governance/01-project-charter.md) |
| 02 | **Regulatory Research** | DPDP Act/Rules Assessment, Commencement Matrix, RBI/PMLA/CICRA Alignment, Source Register CSV, Legal Questions | [02-regulatory-and-domain-research/](./02-regulatory-and-domain-research/01-dpdp-act-and-rules-assessment.md) |
| 03 | **Business Discovery** | Discovery Plan, Simulated Findings, AS-IS Process Maps (Mermaid), Gap Analysis | [03-business-discovery/](./03-business-discovery/01-discovery-plan-and-interview-guide.md) |
| 04 | **Requirements Engineering** | BRD, FRD, NFRs, Business Rules Catalogue, User Stories (Gherkin ACs), RTM CSV | [04-requirements-engineering/](./04-requirements-engineering/01-business-requirements-document-brd.md) |
| 05 | **Solution & Process Design** | TO-BE Flows & Context, Personal Data Inventory (RoPA), Consent/Rights Spec, Retention Policy, Security/Vendor Controls, Solution Options | [05-solution-and-process-design/](./05-solution-and-process-design/01-to-be-workflows-and-diagrams.md) |
| 06 | **Validation & UAT** | Requirements Quality Checklist, UAT Strategy & Plan, 24 UAT Test Cases CSV, Defect Log & Sign-Off Template | [06-validation-and-uat/](./06-validation-and-uat/01-requirements-quality-checklist.md) |
| 07 | **Transition & Delivery** | Implementation Roadmap, Training/SOP Handover, Evaluation Plan, Interview Defence Summary, QA Report | [07-transition-and-delivery/](./07-transition-and-delivery/01-implementation-roadmap-and-readiness.md) |
| 08 | **Analytics Handoff** | Scope boundary & schema handoff for future SQL / Excel / Power BI work | [analytics-handoff/](./analytics-handoff/01-analytics-scope-handoff-note.md) |

---

## Repository Structure

```text
aarohan-finance-dpdp-readiness/
├── README.md
├── LICENSE                                        # CC-BY-4.0 licence & disclaimer
├── .gitignore
├── 01-initiation-and-governance/                  # Charter, scope, RACI, BA plan, RAID, glossary, decisions
├── 02-regulatory-and-domain-research/             # DPDP, RBI/PMLA/CICRA alignment, source CSV, legal Qs
├── 03-business-discovery/                         # Interview guide, simulated findings, AS-IS flows, gaps
├── 04-requirements-engineering/                   # BRD, FRD, NFRs, business rules, user stories, RTM CSV
├── 05-solution-and-process-design/                # TO-BE flows, RoPA, consent/retention/security specs, options
├── 06-validation-and-uat/                         # BABOK QA checklist, UAT plan, 24 test cases CSV, defect log
├── 07-transition-and-delivery/                    # Roadmap, SOPs, KPI plan, interview summary, QA report
└── analytics-handoff/                             # Non-analytical scope boundary for future SQL/BI track
```

---

## Suggested Reading Order

1. **Context & Scope:** [Project Charter](./01-initiation-and-governance/01-project-charter.md) · [Scope & Objectives](./01-initiation-and-governance/02-scope-and-objectives.md)
2. **Regulatory Baseline:** [DPDP Act & Rules Assessment](./02-regulatory-and-domain-research/01-dpdp-act-and-rules-assessment.md) · [Regulatory Source Register](./02-regulatory-and-domain-research/04-regulatory-source-register.csv) · [Legal Review Questions](./02-regulatory-and-domain-research/05-legal-review-and-unresolved-questions.md)
3. **Requirements & Traceability:** [BRD](./04-requirements-engineering/01-business-requirements-document-brd.md) · [FRD](./04-requirements-engineering/02-functional-requirements-document-frd.md) · [User Stories & ACs](./04-requirements-engineering/05-user-stories-and-acceptance-criteria.md) · [RTM](./04-requirements-engineering/06-requirements-traceability-matrix.csv)
4. **Solution & Validation:** [TO-BE Workflows](./05-solution-and-process-design/01-to-be-workflows-and-diagrams.md) · [Solution Options](./05-solution-and-process-design/06-solution-options-and-recommendation.md) · [UAT Test Cases](./06-validation-and-uat/03-uat-test-cases-and-traceability.csv)
5. **Delivery & Handoff:** [Implementation Roadmap](./07-transition-and-delivery/01-implementation-roadmap-and-readiness.md) · [Interview Defence Summary](./07-transition-and-delivery/04-interview-defence-and-portfolio-summary.md) · [Analytics Scope Handoff](./analytics-handoff/01-analytics-scope-handoff-note.md)

---

## Tools & BA Techniques

- **BA Practices:** Stakeholder analysis & RACI, regulatory gap analysis, AS-IS/TO-BE process modeling, BRD/FRD/NFR specification, business rules authoring, Gherkin user stories, MoSCoW prioritization, two-way RTM, UAT & defect planning, RAID & decision governance.
- **Formats & Tooling:** Markdown, Mermaid diagrams, structured CSV registers (`02-04`, `04-06`, `06-03`), Git/GitHub.

---

## Project Status & Evidence Notes

- **Status:** **Complete (Non-Analytical BA Documentation Baseline)** — 41 deliverables audited across links, CSV structure, and two-way ID traceability (see [Project QA & Completion Report](./07-transition-and-delivery/05-project-qa-and-completion-report.md)).
- **Simulation & Evidence Boundary:** Stakeholders, discovery findings, AS-IS baselines, and UAT specifications are simulated/unexecuted; no live system implementation or executed test sign-off is claimed.
- **Regulatory Caveat:** Statutory instruments (`DPDP Act 2023`, `DPDP Rules 2025` + `G.S.R. 892(E)`, `RBI Digital Lending Directions 2025`, `RBI NBFC KYC Directions 2025`, `RB-IOS 2026`, `RBI 2026 NBFC Cybersecurity Directions`, `PMLA 2002`, `CICRA 2005`, `CERT-In Directions`) are referenced for portfolio analysis as of **17 December 2026**. Entity layer classification, asset-size thresholds, and clause-level interpretations remain open for qualified legal/compliance review (`LQ-01`–`LQ-12`).
- **RoPA vs. Analytics Scope:** The master Personal Data Inventory covers `PDI-01`–`PDI-16`; `PDI-16` (HR data) is deferred to Phase 2, so the [Analytics Scope Handoff Note](./analytics-handoff/01-analytics-scope-handoff-note.md) covers `PDI-01`–`PDI-15`.

---

## Author

**Shrashti Asati** — Business Analyst Portfolio  
- GitHub: [github.com/shrashti-asati](https://github.com/shrashti-asati)
