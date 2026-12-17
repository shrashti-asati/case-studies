# Business Analysis Approach and Communication Plan

**Document ID:** DOC-01-04  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  
**Standard:** IIBA Business Analysis Standard & BABOK® Guide v3 (`SRC-15`, `SRC-16`)  

---

## 1. BABOK® v3-Informed Hybrid BA Approach

Given the hard statutory deadline (**13 May 2027**) and iterative digital delivery across *Aarohan QuickLoan* and backend services, this programme applies a **Hybrid BA Approach**:
- **Baselined Governance Spine:** Regulatory controls (`REG-*`), BRD, Business Rules, and the RTM are formally baselined and change-controlled for auditability.
- **Iterative Delivery Packaging:** Functional scope is packaged into prioritized User Stories (`US-*`) with Gherkin (`Given/When/Then`) acceptance criteria for sprint execution.

| BABOK® v3 Knowledge Area | Applied Practices | Key Repository Outputs |
|---|---|---|
| BA Planning & Monitoring | Hybrid approach, stakeholder RACI, RAID/decision logs, ID governance | `01-initiation-and-governance/*` |
| Elicitation & Collaboration | Regulatory/document review, structured interview guide, simulated findings | `03-business-discovery/01–02` |
| Requirements Life Cycle Management | MoSCoW prioritization, baseline rules, two-way RTM & impact analysis | `04-requirements-engineering/06-*` |
| Strategy Analysis | AS-IS mapping, root causes, gap analysis, solution options & recommendation | `03-business-discovery/03–04`, `05-06` |
| Requirements Analysis & Design Definition | BRD, FRD, NFRs, Business Rules, Stories, TO-BE BPMN, RoPA, Policy Specs | `04-*`, `05-*` |
| Solution Evaluation | RADD quality checklist, UAT test design, future KPI monitoring framework | `06-*`, `07-03`, `analytics-handoff/` |

---

## 2. Proposed Stakeholder Communication Plan

> [!NOTE]
> Cadence below represents a **proposed governance schedule** for live execution; no actual meetings were held.

| Stakeholder Group | Objective | Channel | Cadence | Owner |
|---|---|---|---|---|
| Steering (`STK-01`, `STK-12`) | Gate readiness, option sign-off (`DEC-02`), risk posture | Steering Memo / Deck | Monthly | BA Lead / `STK-02` |
| Legal & Privacy (`STK-02`, `STK-03`) | Close `LQ-01`–`LQ-13`, validate notices, retention schedule and CICRA reporting lawful basis | Legal-BA Clinic | Weekly | BA Lead |
| IT, CISO & Architect (`STK-04`–`06`) | API architecture, Rule 6 security, 1-yr logs, 6h/72h breach SOAR | Architecture Sync | Bi-weekly | Architect / BA Lead |
| Lending Ops & GRO (`STK-07`, `STK-08`) | Validate TO-BE SOPs, V-CIP flow, internal service target and applicable statutory / escalation clocks | Process Walkthrough | Bi-weekly | Business Analyst |
| External LSPs/Vendors (`STK-10`) | Consent-token API spec, RE DLA reporting-evidence check, DPA addenda | Vendor Circular & Q&A | Milestone | Vendor Mgmt / Legal |
| QA & UAT (`STK-09`) | RTM walkthrough, Gherkin clarity, UAT readiness | Test Readiness Sync | Weekly (Pre-UAT) | BA Lead / QA Lead |
