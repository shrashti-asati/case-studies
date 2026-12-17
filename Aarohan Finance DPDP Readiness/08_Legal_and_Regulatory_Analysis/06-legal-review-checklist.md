# Legal and Regulatory Review Checklist

**Document ID:** DOC-09-06  
**Version:** 1.0  
**Status:** Open checklist – no legal approval recorded  
**Reference date:** 17 December 2026  

> This checklist is a BA issue-management control, not legal advice. It lists the decisions that must be evidenced by qualified counsel and the actual regulated entity before a live solution is approved. No box is pre-marked as complete.

| # | Review checkpoint | Evidence / decision required | Responsible role (assumed) | Status | Related project artefacts |
|---:|---|---|---|---|---|
| 1 | Confirm entity identity and RBI status | Legal name, RBI registration, NBFC category, customer-interface status, group structure and regulated-entity role | General Counsel / Compliance | Open | `01-project-governance/01-project-charter.md`; `02-stakeholder-management/01-stakeholder-register.md` |
| 2 | Confirm DPDP role and SDF status | Identify Data Fiduciary / Processor roles by purpose; check whether any SDF notification applies and whether DPO appointment is required | Privacy / Legal | Open | `03-legal-and-regulatory-analysis/01-dpdp-act-and-rules-assessment.md` |
| 3 | Validate phased commencement | Check G.S.R. 843(E), G.S.R. 846(E), G.S.R. 892(E) and S.O. 5458(E); confirm the operative date for each control | Legal | Open | `02-commencement-and-applicability-matrix.md` |
| 4 | Determine lawful ground by purpose and field | Decide each purpose / field combination; document notice, consent or applicable statutory ground. Do not treat Section 7(a) or CICRA as a universal basis | Legal / Privacy | Open | `05-requirements-engineering/04-business-rules-catalogue.md`; `05-legal-review-and-unresolved-questions.md` |
| 5 | Approve child / guardian processing approach | Confirm age-related services policy, Section 9(1) application, corrected wording under S.O. 5458(E), and any applicable Rule 10–12 requirements | Legal / Product | Open | FR / user story / test case for age gate |
| 6 | Approve retention schedule | For each record category, identify law, provision, record type, purpose, trigger date, expiry, legal-hold basis, review date and authorised release role | Legal / AML Compliance | Open | `06-solution-and-process-design/04-retention-archival-and-deletion-policy-spec.md` |
| 7 | Validate NBFC KYC / PMLA record categories | Apply transaction-record and customer ID/address-record periods separately; validate Rule 3 reconstruction requirements and PML Rules as amended | AML Compliance / Legal | Open | `03-rbi-nbfc-regulatory-alignment.md`; data inventory |
| 8 | Validate RBI Digital Lending applicability | Confirm actual RE–LSP relationships, DLA ownership / operation, data collection / consent boundaries, location and storage of in-scope data, and CIMS reporting owner | Compliance / Legal | Open | `03-rbi-nbfc-regulatory-alignment.md`; vendor controls |
| 9 | Confirm NBFC cybersecurity regime | Determine NBFC layer, audited asset-size basis and corresponding 2026 Directions chapter; confirm incident, resilience and outsourcing requirements | CISO / Compliance | Open | `03-rbi-nbfc-regulatory-alignment.md`; `REG-11` |
| 10 | Confirm RB-IOS 2026 coverage | Determine whether AFL is a covered RE and confirm Scheme preconditions / applicable complaint path; do not equate approach threshold with universal resolution SLA | GRO / Compliance / Legal | Open | `BRL-12`; grievance workflow |
| 11 | Confirm Responsible Business Conduct Chapter IIIA scope | Check exclusions, additional entity categories, customer interface and whether own / third-party products and DSA / DMA activity are in scope from 1 Jan 2027 | Legal / Compliance | Open | `REG-19`; FR-23–FR-28; TC-27–TC-32 |
| 12 | Confirm incident notification matrix | Separate DPDP Rule 7, CERT-In specified-incident reporting and applicable RBI notification channels / clocks; assign incident decision owners | CISO / Legal / Compliance | Open | `REG-12`, `REG-13`; incident playbook |
| 13 | Approve cross-border / data residency scope | Map the actual data set, processor, system, location and paragraph-specific RBI / DPDP rule; document exceptions and legal basis | Legal / CISO | Open | `REG-16`; data inventory; vendor register |
| 14 | Approve processor / vendor contracts | Confirm controller/processor roles, instructions, security, sub-processors, deletion, audit, incident reporting and exit clauses | Legal / Procurement | Open | `06-solution-and-process-design/05-vendor-processor-and-security-controls.md` |
| 15 | Confirm evidence and accountable approvers | Identify authorised signatories, version control, evidence repository, retention and approval route | Sponsor / Legal / Compliance | Open | `02-stakeholder-management/06-raci-matrix.csv`; decision log |

## Closure rule

A checkpoint can move from **Open** only when the underlying evidence is attached or linked, the decision owner is identified, the decision date and version are recorded, and any assumptions / conditions are carried into the requirements, design and UAT artefacts. A BA-authored checklist or a completed portfolio document is not a substitute for counsel approval.
