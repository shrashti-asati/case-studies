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
4. **Gap & Rule Reconciliation Workshops (Week 3):** Align business, legal, and IT owners on PMLA vs. erasure holds, 30d/90d SLAs, and 6h/72h breach clocks.

---

## 2. Document Analysis Checklist

| Review Area | Target Artefacts | Key Questions | Owner |
|---|---|---|---|
| Public UI & Disclosures | *Aarohan QuickLoan* onboarding UI, website privacy policy, KFS | Is Rule 3 notice standalone, itemized, multilingual, and unbundled from T&Cs/KFS? | `STK-02`, `STK-05` |
| Onboarding & Branch KYC | Loan forms, V-CIP scripts, branch scanning SOP, CKYCR guide | Are `<18` applicants blocked pre-persistence? Are branch KYC PDFs saved locally? | `STK-07` |
| LSP & Vendor Contracts | 8 LSP MSAs, KYC/V-CIP contracts, recovery agreements, cloud/SMS | Do contracts include DPDP Processor clauses, CIMS DLA IDs, and 2h/6h/72h breach SLAs? | `STK-03`, `STK-10` |
| Security & Logs | SIEM retention policy, DB encryption specs, offshore SaaS register | Are logs retained >=1 year (`Rule 6(1)(e)` / `8(3)`)? Is all lending data in India? | `STK-04`, `STK-05` |
| DSAR & Incident SOPs | Grievance register, GRO escalation SOP, Cyber IR playbook | How are Access/Correction/Erasure tracked? Does IR cover CERT-In six-hour (where reportable) and separately applicable RBI incident reporting + 72h DPBI? | `STK-04`, `STK-08` |

---

## 3. Stakeholder Interview Guide (Role-Specific Questions)

- **Legal & Compliance (`STK-02`, `STK-03`):** Which lending purposes sit under Sec. 6 Consent vs. Sec. 7 Legal Compliance (`LQ-01`)? Which tables fall outside PMLA / NBFC KYC recordkeeping (`LQ-03`)? What is Sec. 5(2) notice scope for closed loans (`LQ-04`)?
- **IT, CISO & Architect (`STK-04`, `STK-05`, `STK-06`):** Does LOS/LMS store purpose-level consent receipts (`ASS-07`)? What is current SIEM retention vs. 1-year Rule 8(3) floor? Do any global SaaS tools mirror PII outside India (`LQ-08`)?
- **Lending Ops (`STK-07`):** How are branch paper KYC scans handled? What happens when a `<18` applicant submits details? How are overdue lists shared with recovery partners?
- **GRO / Support (`STK-08`):** What channels receive opt-out/deletion requests today? How many days does cross-database fulfilment take vs. the 30-day RBI Ombudsman window?
- **Vendor Liaison (`STK-10`):** Are all LSP DLAs listed on RBI CIMS? Can LSPs consume real-time consent withdrawal webhooks?
