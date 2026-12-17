# Business Requirements Document (BRD)

**Document ID:** DOC-04-01  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  
**Target Enforcement Date:** 2027-05-13 (DPDP Phase III)  

---

## 1. Business Requirements (`BR-01` – `BR-11`)

| ID | Title | Business Requirement Statement | Linked `BN-*` | Linked `REG-*` | Linked `GAP-*` | MoSCoW | Owner (`STK-*`) |
|---|---|---|---|---|---|---|---|
| `BR-01` | Standalone Multilingual Rule 3 Notices | AFL must replace bundled T&Cs with standalone, itemized, plain-language Rule 3 notices (plus Sec. 5(2) retrospective notices) in English & key 8th Schedule languages prior to consent capture on *Aarohan QuickLoan*, web, and branch channels. | `BN-01` | `REG-01`, `REG-03` | `GAP-01` | **Must Have** | `STK-02` |
| `BR-02` | Granular Consent & Consent Manager Readiness | AFL must capture purpose-granular affirmative consent, enable withdrawal as easily as grant, propagate opt-outs to LSPs/Processors, and support DPBI-registered Rule 4 Consent Managers. | `BN-01`, `BN-02` | `REG-02`, `REG-04` | `GAP-02`, `GAP-03` | **Must Have** | `STK-02`, `STK-05` |
| `BR-03` | Adult-Only Eligibility & Separate PwD Guardian Control | For its assumed adult-only lending products, AFL must reject applicants below 18 before creating an application record across supported channels. If child personal data is otherwise processed, the applicable Section 9 / Rules 10–12 controls must be assessed separately; Rule 11 guardian-verification steps apply where personal data of a person with disability with a lawful guardian is processed. | `BN-05` | `REG-14` | `GAP-07` | **Must Have** | `STK-07` |
| `BR-04` | Data Principal Rights (Access, Correction, Nomination) | AFL must provide authenticated mechanisms for borrowers to access processed data & Processor lists, request KYC/profile corrections, and designate Sec. 14 nominees. | `BN-03` | `REG-05`–`REG-07` | `GAP-04` | **Must Have** | `STK-08` |
| `BR-05` | Unified Grievance Redressal (15-Business-Day Internal Target) | AFL must run a unified grievance & DSAR workflow with a 15-business-day internal service target and escalation monitoring for applicable external timelines. RBI Ombudsman eligibility/approach after 30 days is conditional on Scheme coverage and is not a universal resolution SLA; DPDP Rule 14 timelines must be configured separately. | `BN-03` | `REG-08` | `GAP-05` | **Must Have** | `STK-08` |
| `BR-06` | PMLA / NBFC KYC / Credit Information Record Retention & Erasure | AFL must automate erasure/anonymization of optional & expired PII while applying category-specific statutory retention periods and legal holds only to records with a verified basis. | `BN-04` | `REG-09`, `REG-10` | `GAP-06` | **Must Have** | `STK-02`, `STK-03` |
| `BR-07` | Rule 6 Security Safeguards & Purpose-Specific Log Retention | AFL must enforce encryption, masking, RBAC and branch paperless hardening. Retention must separately map Rule 6(1)(e) security logs and Rule 8(3) personal data, traffic data and processing logs to their respective purposes and scope; no blanket all-log rule. | `BN-06` | `REG-11`, `REG-17` | `GAP-08`, `GAP-09` | **Must Have** | `STK-04` |
| `BR-08` | Unified 6h CERT-In (RBI reporting per applicable direction) & 72h DPBI Breach Clocks | AFL must orchestrate breach triage and notifications meeting CERT-In deadlines where reportable, applicable RBI incident reporting timelines, and DPDP Rule 7 communications including the 72-hour detailed-information deadline. | `BN-07` | `REG-12`, `REG-13` | `GAP-10` | **Must Have** | `STK-04` |
| `BR-09` | LSP/Processor DPA, DLA Reporting & India Residency | AFL must confine LSP/DLA/recovery sharing to DPA-bound APIs, check the RE-submitted DLA reporting record/current published details without implying RBI registration or endorsement, and enforce applicable RBI India-storage and mobile-permission controls. | `BN-08` | `REG-15`, `REG-16` | `GAP-11` | **Must Have** | `STK-03`, `STK-10` |
| `BR-10` | SDF, DPIA & FREE-AI Readiness Hooks | AFL must embed reusable DPIA and model-governance templates, a Rule 9 privacy contact, and conditional SDF audit-readiness; activate SDF-only statutory duties only if AFL is formally notified. | `BN-08` | `REG-18` | `GAP-12` | **Should Have** | `STK-02` |
| `BR-11` | Responsible Product Sales & Promotional Consent | Where Chapter IIIA of RBI's 2026 NBFC Responsible Business Conduct Amendment applies, AFL must govern own/third-party product sales with product-specific explicit consent, clear product disclosures, no dark patterns or compulsory bundling, easy promotional opt-out and auditable consent records. | `BN-09` | `REG-19` | `GAP-13` | **Must Have** | `STK-02`, `STK-05`, `STK-10` |

---

## 2. Stakeholder Requirements (`SR-01` – `SR-08`)

`SR-01` / `SR-02` also cover the optional cross-sell journey; the product-sale control in `BR-11` is a separate RBI conduct requirement, not a DPDP lawful-ground assumption.

| ID | Stakeholder (`STK-*`) | Requirement | Linked `BR-*` |
|---|---|---|---|
| `SR-01` | `STK-11`, `STK-07` | Progressive layered Rule 3 UI separating mandatory loan/KYC terms from optional marketing to avoid onboarding abandonment. | `BR-01`, `BR-02` |
| `SR-02` | `STK-11` | Opt-out / consent withdrawal requires <= steps/clicks than granting consent with instant confirmation. | `BR-02` |
| `SR-03` | `STK-08` | Single GRO dashboard separating DSAR vs. RBI complaint queues with an internal service target and regime-specific escalation timers. | `BR-04`, `BR-05` |
| `SR-04` | `STK-03`, `STK-07` | Automated Partial-Hold Certificate explaining to borrowers *why* PMLA / NBFC KYC data remains retained while optional data is erased. | `BR-06` |
| `SR-05` | `STK-04` | Technical DLP blocks preventing branch staff from saving Aadhaar/PAN PDFs locally or emailing PII externally. | `BR-07` |
| `SR-06` | `STK-04`, `STK-02` | Pre-approved DPBI/DAKSH/CERT-In and borrower breach templates with instant affected-ID scoping inside 6h/72h windows. | `BR-08` |
| `SR-07` | `STK-10`, `STK-05` | Unambiguous REST API specs for LSP consent tokens, RE DLA reporting-evidence validation, and real-time withdrawal webhooks. | `BR-02`, `BR-09` |
| `SR-08` | `STK-01`, `STK-12` | Exportable audit pack (RoPA, DPIA, DPA registry, consent ledger) for Board Risk & IT Strategy Committee. | `BR-07`, `BR-10` |

---

## 3. Transition Requirements (`TR-01` – `TR-06`)

| ID | Transition Requirement | Rationale | Target Window |
|---|---|---|---|
| `TR-01` | Prioritize Must-Have Phase III statutory controls before 2027-05-13; defer optional UX polish if schedule tightens. | Mitigates `RSK-02`. | Pre-May 2027 |
| `TR-02` | Audit ~180k historical CRM leads (`ISS-01`); purge >3-yr unconsented inactive leads and run opt-in refresh on active leads. | Eliminates pre-Act unconsented pool. | Q1 2027 |
| `TR-03` | Execute staggered Sec. 5(2) retrospective Rule 3 notice campaign to ~350k active borrowers. | Satisfies Sec. 5(2) notice duty. | Q1–Q2 2027 |
| `TR-04` | Retire emailed recovery overdue CSVs (`ISS-02`, `ASS-08`); cut over all recovery agencies to `SOL-06` API/portal. | Closes Rule 6 & RBI outsourcing gap. | Q1 2027 |
| `TR-05` | Execute DPDP + RBI Digital Lending DPA addenda with all 8 LSPs and critical KYC/cloud/SMS processors. | Mandatory under Sec. 8(2). | Q1 2027 |
| `TR-06` | Deliver role-based SOP training (branch, GRO, SecOps, marketing) + >=2 breach tabletop drills prior to cutover. | Ensures operational readiness. | Apr 2027 |
