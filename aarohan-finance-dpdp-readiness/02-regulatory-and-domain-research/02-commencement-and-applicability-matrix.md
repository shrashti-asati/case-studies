# Phased Commencement and Applicability Matrix

**Document ID:** DOC-02-02  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  
**Reference Date:** 2026-12-16  

---

## 1. Verified Three-Phase Commencement Schedule (`G.S.R. 843(E)` & `G.S.R. 846(E)`)

| Phase | Effective Date | Act Sections Commenced | Rules Commenced | Status (Dec 2026) | AFL Readiness Implication |
|---|---|---|---|---|---|
| **Phase I** | **13 Nov 2025** | Sec. 1(2), 2, 18–26, 35, 38–43, 44(1), 44(3) | Rules 1, 2, 17–21 (`G.S.R. 844(E)` DPBI in NCR) | **IN FORCE** | DPBI institutional framework active; definitions & statutory supremacy (`Sec. 38`) govern planning. |
| **Phase II** | **13 Nov 2026** | Sec. 6(9), 27(1)(d) | Rule 4 & First Schedule | **IN FORCE** | Consent Manager registration & interoperability live; AFL must implement `SOL-02` CM Adapter before May 2027. |
| **Phase III** | **13 May 2027** | Sec. 3, 4–10, 11–17, 27 (rem.), 28–34, 36–37, 44(2) | Rules 3, 5–16, 22–23 | **5 MONTHS AWAY** | Hard compliance cutoff for Rule 3 notices, Rule 6 security & 1-yr logs, Rule 7 72h breach reporting, Rule 8 erasure, Rule 14 rights/grievances, and ₹250 Cr penalty exposure. |

---

## 2. Provision Applicability Assessment for Aarohan Finance Limited

| Control ID | Provision | Applies to AFL? | Applicability Rationale (Assumptions Clearly Marked) | Priority |
|---|---|---|---|---|
| `REG-01` | Sec. 5(1), Rule 3 | **Yes (Direct)** | *Aarohan QuickLoan*, web portal, and branch digitization collect digital personal data. | Must Have |
| `REG-02` | Sec. 4, Sec. 6(1)–(6) | **Yes (Direct)** | Loan origination & optional marketing require granular affirmative consent + easy withdrawal. | Must Have |
| `REG-03` | Sec. 5(2)–(3) | **Yes (Direct)** | Pre-May 2027 active borrowers require retrospective notice; multilingual 8th Schedule support (`ASS-06`). | Must Have |
| `REG-04` | Sec. 6(9), Rule 4 | **Yes (Interface)** | Interoperable Data Fiduciary (`ASS-05`), not a registered Consent Manager itself. | Should Have |
| `REG-05` | Sec. 11, Rule 14 | **Yes (Direct)** | Borrowers entitled to summary of processed data and identities of LSPs/Processors. | Must Have |
| `REG-06` | Sec. 12(1)–(2), Rule 14 | **Yes (Direct)** | Correction/updating of KYC & profile data (coordinated with CKYCR/CICRA). | Must Have |
| `REG-07` | Sec. 12(3), Sec. 14, Rule 14 | **Yes (Direct)** | Erasure subject only to a specific applicable legal retention requirement or statutory exception; Right to Nominate in profile. | Must Have |
| `REG-08` | Sec. 8(9), Sec. 13, Rule 9, Rule 14 | **Yes (Direct)** | Public DPO/contact visibility + grievance redressal harmonized to <=30 days (`DEC-03`). | Must Have |
| `REG-09` | Sec. 8(7)(a), Rule 8 + PMLA | **Yes (Reconciled)** | Retain only record categories for which an applicable law requires retention; document the provision, purpose, trigger date and expiry per category before placing a legal hold. | Must Have |
| `REG-10` | Sec. 17(1), Sec. 8(7) + CICRA | **Yes (Exception)** | Assess each claimed exception separately: active servicing and credit-information furnishing require a documented lawful basis; fraud/NPA holds require a specific legal basis, defined record scope and release criteria. An active loan or risk label alone is not a blanket deletion exemption. | Must Have |
| `REG-11` | Sec. 8(5), Rule 6 + RBI NBFC Cybersecurity Directions 2026 | **Yes (Critical)** | Risk-based safeguards, access control, encryption and auditability; detailed RBI control applicability depends on NBFC layer and asset size. | Must Have |
| `REG-12` | Sec. 8(6), Rule 7 | **Yes (Critical)** | Zero materiality threshold: immediate + 72h DPBI + prompt Data Principal notice (up to ₹200 Cr). | Must Have |
| `REG-13` | CERT-In and applicable RBI incident reporting | **Yes (Active)** | **6-hour CERT-In reporting** for specified reportable incidents; RBI reporting timelines and channel require separate applicability confirmation. | Must Have |
| `REG-14` | Sec. 9, Rules 10–12 | **Preventive** | AFL serves 18+ adults (`ASS-04`): strict `<18` block-at-gate + Rule 11 branch guardian queue. | Must Have |
| `REG-15` | Sec. 8(1)–(2) + RBI Digital Lending | **Yes (Critical)** | Binding Processor DPAs, RBI CIMS DLA listing, no mobile resource scraping (`SRC-06`). | Must Have |
| `REG-16` | DPDP Sec. 16, Rule 15; RBI Digital Lending Directions, 2025 | **Conditional by data and activity scope** | Apply RBI India-storage requirements to the data and entities within the relevant paragraphs, alongside DPDP Section 16 and Rule 15; validate scope, exceptions and vendor flows. | Must Have |
| `REG-17` | Rule 6(1)(e), Rule 8(3) | **Yes (Direct)** | Minimum **1-year** security, traffic & consent log retention across all systems. | Must Have |
| `REG-18` | Sec. 10, Rule 13 + FREE-AI | **Contingent / Ready** | Not yet notified as SDF (`ASS-03`), but proactive DPIA & FREE-AI credit explainability hooks built (`DEC-04`). | Should Have |
