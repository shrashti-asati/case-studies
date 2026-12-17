# Discovery Plan, Document Review Checklist, and Interview Guide

**Document ID:** DOC-03-01  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

> [!IMPORTANT]
> **Integrity Notice:** No real interviews or field observations were conducted. This document provides reusable discovery instruments; simulated outputs appear in [02-simulated-discovery-findings.md](./02-simulated-discovery-findings.md).

---

## 1. Discovery Strategy (3-Week Elicitation Cadence)

1. **Document & Artefact Analysis (Week 1):** Audit *Aarohan QuickLoan* privacy screens, T&C PDFs, KFS templates, LSP contracts, IT security policies, SIEM log settings, and grievance SOPs.
2. **Structured Stakeholder Interviews (Week 1–2):** Elicit processing nuances, shadow spreadsheets, and SLA bottlenecks across Legal/Compliance, IT/CISO, Lending Ops, GRO, and Vendor Management.
3. **System Walkthroughs (Week 2):** Trace PII lifecycle from mobile app / LSP DLA intake through LOS, LMS, V-CIP, CKYCR, CICs, and recovery portals.
4. **Gap & Rule Reconciliation Workshops (Week 3):** Align business, legal, and IT owners on PMLA vs. erasure holds, RB-IOS approach threshold and DPDP Rule 14 timelines, and 6h/72h breach clocks.

---

## 2. Document Analysis Checklist

| Review Area | Target Artefacts | Key Questions | Owner |
|---|---|---|---|
| Public UI & Disclosures | *Aarohan QuickLoan* onboarding UI, website privacy policy, KFS | Is Rule 3 notice standalone, itemized, multilingual, and unbundled from T&Cs/KFS? | `STK-02`, `STK-05` |
| Onboarding & Branch KYC | Loan forms, V-CIP scripts, branch scanning SOP, CKYCR guide | Are `<18` applicants blocked pre-persistence? Are branch KYC PDFs saved locally? | `STK-07` |
| LSP & Vendor Contracts | 8 LSP MSAs, KYC/V-CIP contracts, recovery agreements, cloud/SMS | Do contracts include DPDP Processor clauses, evidence of RE-submitted DLA reporting, and applicable incident-notification timelines? | `STK-03`, `STK-10` |
| Security & Logs | SIEM retention policy, DB encryption specs, offshore SaaS register | Which categories and purposes fall within Rule 6(1)(e) and Rule 8(3), and are those retained for one year as required? Is lending data within RBI Digital Lending Directions stored in India? | `STK-04`, `STK-05` |
| DSAR & Incident SOPs | Grievance register, GRO escalation SOP, Cyber IR playbook | How are Access/Correction/Erasure tracked? Does IR cover CERT-In six-hour (where reportable) and separately applicable RBI incident reporting + 72h DPBI? | `STK-04`, `STK-08` |

---

## 3. Stakeholder Interview Guide (Role-Specific Questions)

- **Legal & Compliance (`STK-02`, `STK-03`):** Which lending purposes sit under Section 6 consent vs. Section 7 specified legitimate uses (including the narrow Section 7(a) voluntary-provision condition) (`LQ-01`)? Which tables fall outside PMLA / NBFC KYC recordkeeping (`LQ-03`)? What is Sec. 5(2) notice scope for closed loans (`LQ-04`)?
- **IT, CISO & Architect (`STK-04`, `STK-05`, `STK-06`):** Does LOS/LMS store purpose-level consent receipts (`ASS-07`)? Which logs/data categories and purposes fall within Rule 6(1)(e) and Rule 8(3), and what is the current SIEM retention by category? Do any global SaaS tools mirror PII outside India (`LQ-08`)?
- **Lending Ops (`STK-07`):** How are branch paper KYC scans handled? What happens when a `<18` applicant submits details? How are overdue lists shared with recovery partners?
- **GRO / Support (`STK-08`):** What channels receive opt-out/deletion requests today? How many days does cross-database fulfilment take against the internal target and any applicable RB-IOS approach threshold?
- **Vendor Liaison (`STK-10`):** Can the RE evidence its DLA reporting submissions/current details through CIMS? Can LSPs consume real-time consent withdrawal webhooks?
