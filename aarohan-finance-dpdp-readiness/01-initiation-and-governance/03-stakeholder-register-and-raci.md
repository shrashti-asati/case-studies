# Stakeholder Register and RACI Governance Matrix

**Document ID:** DOC-01-03  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

> [!NOTE]
> All stakeholders below represent **assumed functional personas** within the fictional Aarohan Finance Limited (AFL) operating model.

---

## 1. Stakeholder Register (`STK-01` – `STK-12`)

| ID | Role / Persona | Category | Interest | Influence | Core Expectations | Strategy |
|---|---|---|---|---|---|---|
| `STK-01` | Chief Risk Officer (CRO) – Executive Sponsor | Executive | High | High | Prevent regulatory breaches; timely 13 May 2027 readiness; controlled budget | Manage Closely |
| `STK-02` | Chief Compliance Officer & Privacy / Data Processing Contact (DPO only if applicable) | Compliance / Privacy | High | High | Rule 3 notices, Rule 7 72h breach orchestration, SDF readiness, SLA adherence | Manage Closely |
| `STK-03` | General Counsel / External Privacy Counsel | Legal | High | High | Resolution of `LQ-01`–`LQ-13`, PMLA/KYC retention, CICRA reporting lawful-basis analysis, LSP DPA addenda | Manage Closely |
| `STK-04` | Chief Information Security Officer (CISO) | Security | High | High | Rule 6 safeguards, 1-yr log retention (`Rule 6(1)(e)`/`8(3)`), 6h + 72h breach clocks | Manage Closely |
| `STK-05` | Head of IT & Digital Channels (*Aarohan QuickLoan*) | Technology | High | High | Clean LOS/LMS integration, zero onboarding outage, India data residency | Manage Closely |
| `STK-06` | Enterprise / Solution Architect | Technology | High | Medium | Decoupled Consent & Rights architecture, Rule 4 CM adapter pattern | Keep Consulted |
| `STK-07` | Head of Lending Operations & Underwriting | Business Ops | Medium | High | Smooth KFS/KYC/V-CIP flow, zero minor `<18` ingestion, clear credit-model rules | Manage Closely |
| `STK-08` | Customer Service & Grievance Redressal Officer (GRO) | Support / GRO | High | Medium | Unified DSAR/grievance portal meeting conditional RB-IOS approach threshold and DPDP Rule 14 timeline | Keep Consulted |
| `STK-09` | QA & UAT Lead | Quality | Medium | Medium | Testable FRs/NFRs, Gherkin acceptance criteria, full RTM-to-UAT coverage | Keep Consulted |
| `STK-10` | LSPs, KYC Agencies, CICs & Cloud/SMS Vendors | External Processor | Medium | Medium | Clear consent-token API specs, RE DLA reporting-evidence alignment, contractual DPAs | Keep Informed |
| `STK-11` | Retail & MSME Borrowers / Applicants (Data Principals) | External Customer | High | Collective High | Plain-language multilingual notices, easy withdrawal, fast rights resolution | Represent in UX |
| `STK-12` | Board Risk & IT Strategy Committee | Board Governance | Medium | High | Oversight of outsourcing, DPIA/FREE-AI governance, regulatory milestones | Monitor / Brief |

---

## 2. RACI Governance Matrix

**R** = Responsible | **A** = Accountable | **C** = Consulted | **I** = Informed

| Deliverable | BA Lead | `STK-01` CRO | `STK-02` Privacy | `STK-03` Legal | `STK-04` CISO | `STK-05` IT | `STK-07` Ops | `STK-08` GRO | `STK-09` QA |
|---|---|---|---|---|---|---|---|---|---|
| Charter & Scope (`01-01/02`) | R | **A** | C | C | C | C | I | I | I |
| Regulatory Assessment (`02-*`) | R | I | **A** | C | C | I | I | I | I |
| Discovery & Gap Analysis (`03-*`) | R | I | **A** | C | C | C | C | C | I |
| BRD (`04-01`) | R | **A** | C | C | C | C | C | C | I |
| FRD & NFRs (`04-02/03`) | R | I | C | C | C | **A** | C | C | C |
| Business Rules (`04-04`) | R | I | **A** | C | C | C | C | C | C |
| Solution & RoPA Design (`05-*`) | R | I | C | C | C | **A** | C | I | I |
| UAT Plan & Cases (`06-*`) | C | I | C | I | C | C | C | C | **A**/R |
| Transition & Handover (`07-*`) | R | **A** | C | I | C | C | C | C | I |
