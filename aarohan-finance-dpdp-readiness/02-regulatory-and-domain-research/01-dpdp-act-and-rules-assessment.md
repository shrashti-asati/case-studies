# DPDP Act, 2023 and DPDP Rules, 2025 – Provision Assessment

**Document ID:** DOC-02-01  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  
**Assessment Date:** 2026-12-17

> [!IMPORTANT]
> Statutory citations below reflect verified primary sources (`SRC-01`–`SRC-05`). Organisational applicability for **Aarohan Finance Limited (AFL)** represents BA case-study assessment based on explicit assumptions (`ASS-01`–`ASS-10`), not legal advice.

---

## 1. Statutory Identifiers

- **Digital Personal Data Protection Act, 2023 (Act No. 22 of 2023):** Presidential assent on **11 August 2023**; Gazette of India publication on **12 August 2023** (`CG-DL-E-12082023-248045`).
- **Digital Personal Data Protection Rules, 2025 (`G.S.R. 846(E)`):** Notified by MeitY on **13 November 2025**, alongside commencement notification `G.S.R. 843(E)` and DPBI establishment notification `G.S.R. 844(E)` (headquartered in NCR).

---

## 2. Core Statutory Obligations & Penalty Ceilings

| Act / Rule Provision | Obligation Summary | Key Operational Impact on AFL (*Aarohan QuickLoan* & NBFC Ops) | Control ID |
|---|---|---|---|
| **Sec. 4 & 6** | Processing only via free, specific, informed, unconditional, unambiguous affirmative consent (or Sec. 7 legitimate uses); withdrawal must be as easy as giving consent (Sec. 6(4)) and halt Fiduciary & Processor activity (Sec. 6(6)). | Replaces bundled T&C checkboxes with purpose-granular consent toggles (`P01`–`P04`) and 2-tap withdrawal synced to CRM/LSPs. | `REG-02` |
| **Sec. 5 & Rule 3** | Standalone, plain-language itemized notice identifying personal data and specific purposes, with means to withdraw consent, exercise rights and complain to the Board; retrospective Sec. 5(2) notice for qualifying pre-commencement consent; English or any Eighth Schedule language (Sec. 5(3)). Rule 9 contact information is a separate disclosure requirement. | Mandatory standalone multilingual Rule 3 notice UI prior to PII capture + Sec. 5(2) notice campaign for active borrowers. | `REG-01`, `REG-03` |
| **Sec. 6(9), Rule 4 & 1st Sch.** | Registration & interoperability with DPBI-registered **Consent Managers** *(In force since 13 Nov 2026)*. | AFL acts as Data Fiduciary (`ASS-05`) requiring an API adapter (`SOL-02`) to ingest Consent Manager grant/revoke instructions. | `REG-04` |
| **Sec. 8(1)–(3)** | Fiduciary remains responsible for Processor compliance; valid Processor contracts required; data accuracy/completeness required for decisions or disclosures. | Binding DPAs with all LSPs, KYC/V-CIP agencies, recovery partners, and cloud/SMS vendors. | `REG-15` |
| **Sec. 8(5), Rule 6** | Reasonable security safeguards include appropriate measures such as encryption, masking/tokenization, RBAC, automated unauthorised-access detection and backups. Rule 6(1)(e) has a separate one-year retention scope for relevant logs/personal data used for the security purposes specified in that clause; Rule 8(3) is separately limited to its Seventh Schedule purposes. | Branch tablet direct V-CIP/DMS uploads, encryption/masking and a dataset-purpose retention map that distinguishes Rule 6(1)(e) from Rule 8(3). | `REG-11`, `REG-17` |
| **Sec. 8(6), Rule 7** | Notify the Board and affected Data Principals without delay upon a personal data breach; provide detailed information to the Board within **72 hours**, unless a longer period is permitted. Do not use a materiality threshold to suppress DPDP breach notification. CERT-In and RBI incident reporting must be assessed under their separate scope and triggers. | Synchronized breach workflow (`SOL-07`) with distinct DPDP, CERT-In and applicable RBI clocks. | `REG-12`, `REG-13` |
| **Sec. 8(7)–(8), Rule 8** | Erase personal data when consent is withdrawn or the specified purpose is no longer served, unless a retention exception applies. Section 8(7)(a) recognises retention required by a law in force. Rule 8(3) separately requires one-year retention for the personal data, related traffic data and other processing logs used for the purposes specified in the Seventh Schedule; Rule 6(1)(e) has its own scope and purpose. *(Third Schedule 3-year inactivity and 48-hour notice requirements are for the specified large e-commerce, online gaming and social-media Data Fiduciaries, not a generic NBFC rule.)* | A category-based `LEGAL_HOLD_ARCHIVE` retains only records with a verified legal basis, defined trigger and expiry; optional data is erased when no lawful purpose or retention basis remains. | `REG-09`, `REG-10`, `REG-17` |
| **Sec. 8(9), Rule 9** | Publish contact details of DPO where applicable (including where the entity is an SDF), or another person able to answer Data Principal questions for Data Principal queries. | Public Rule 9 business contact details for the DPO where applicable, or another designated person able to answer Data Principal questions, on the relevant public channels. Keep this contact requirement distinct from Rule 3 notice content. | `REG-08` |
| **Sec. 9, Rules 10–12** | Verifiable parental/lawful guardian consent for children (<18) and persons with disability (PwD); ban on tracking/behavioural monitoring/targeted ads for minors. | Pre-persistence `<18` age gate rejecting minor loan applications with zero DB write; Rule 11 branch guardian queue. | `REG-14` |
| **Sec. 10, Rule 13** | **Significant Data Fiduciary (SDF):** Triggered upon Central Govt notification; India DPO, DPIA, independent data auditor, algorithmic fairness checks. | Not yet notified (`ASS-03`), but proactive DPIA & RBI FREE-AI governance hooks built (`DEC-04`). | `REG-18` |
| **Ss. 11–14, Rule 14** | Rights of Access (summary + Processor identities), Correction/Completion/Updating/Erasure, Grievance Redressal (<=90-day published cap under Rule 14(3)), and Right to Nominate (Sec. 14). | Unified authenticated Rights & GRO Portal with a 15-business-day internal target, the DPDP Rule 14(3) outer limit where applicable, and separately evaluated conditional RB-IOS 2026 approach conditions (`DEC-03`). | `REG-05`, `REG-06`, `REG-07`, `REG-08` |
| **Sec. 16, Rule 15** | Cross-border transfers are subject to restrictions notified by the Central Government under Section 16 and Rule 15; assess any separate sector-specific storage requirements concurrently. | RBI Digital Lending Directions, 2025 impose India-location requirements on digital-lending data within the scope of the relevant paragraphs (`REG-16`); confirm scope and exceptions against the current text. | `REG-16` |
| **Sec. 33 & Schedule** | Civil penalties: **Up to ₹250 Cr** (Sec. 8(5) security), **₹200 Cr** (Sec. 8(6) breach notice; Sec. 9 children), **₹150 Cr** (Sec. 10 SDF), **₹50 Cr** (other provisions), **₹10,000** (Sec. 15 Data Principal duties). | Prioritizes security, breach clocks, minor gate, and notice/erasure controls as Must-Have before May 2027. | All `REG-*` |
