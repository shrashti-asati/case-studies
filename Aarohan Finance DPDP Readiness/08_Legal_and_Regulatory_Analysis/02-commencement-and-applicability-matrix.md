# Phased Commencement and Applicability Matrix

**Document ID:** DOC-09-02  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  
**Reference Date:** 2026-12-16  

---

## 1. Verified Three-Phase Commencement Schedule (`G.S.R. 843(E)` & `G.S.R. 846(E)`)

| Phase | Effective Date | Act Sections Commenced | Rules Commenced | Status (Dec 2026) | AFL Readiness Implication |
|---|---|---|---|---|---|
| **Phase I** | **13 Nov 2025** | Sec. 1(2), 2, 18–26, 35, 38–43, 44(1), 44(3) | Rules 1, 2, 17–21 (`G.S.R. 844(E)` DPBI in NCR) | **IN FORCE** | DPBI institutional framework active; definitions & statutory supremacy (`Sec. 38`) govern planning. |
| **Phase II** | **13 Nov 2026** | Sec. 6(9), 27(1)(d) | Rule 4 & First Schedule | **IN FORCE** | Consent Manager registration & interoperability live; AFL must implement `SOL-02` CM Adapter before May 2027. |
| **Phase III** | **13 May 2027** | Sec. 3, 4–10, 11–17, 27 (rem.), 28–34, 36–37, 44(2) | Rules 3, 5–16, 22–23 | **SCHEDULED – FUTURE COMMENCEMENT** | Hard compliance cutoff for Rule 3 notices, Rule 6 security & 1-yr logs, Rule 7 72h breach reporting, Rule 8 erasure, Rule 14 rights/grievances, and ₹250 Cr penalty exposure. |

---

## 2. Provision Applicability Assessment for Aarohan Finance Limited

| Control ID | Provision | Applies to AFL? | Applicability Rationale (Assumptions Clearly Marked) | Priority |
|---|---|---|---|---|
| `REG-01` | Sec. 5(1), Rule 3 | **Yes (Direct)** | *Aarohan QuickLoan*, web portal, and branch digitization collect digital personal data. | Must Have |
| `REG-02` | Sec. 4, Sec. 6(1)–(6) | **Yes (Direct)** | Loan origination & optional marketing require granular affirmative consent + easy withdrawal. | Must Have |
| `REG-03` | Sec. 5(2)–(3) | **Yes (Direct)** | Pre-May 2027 active borrowers require retrospective notice; multilingual 8th Schedule support (`ASS-06`). | Must Have |
| `REG-04` | Sec. 6(9), Rule 4 | **Yes (Interface)** | Interoperable Data Fiduciary (`ASS-05`), not a registered Consent Manager itself. | Should Have |
| `REG-05` | Sec. 11, Rule 14 | **Yes (Direct)** | Borrowers entitled to summary of processed data and identities of LSPs/Processors. | Must Have |
| `REG-06` | Sec. 12(1)–(2), Rule 14 | **Yes (Direct)** | Correction/updating of KYC & profile data (coordinated with CKYCR and applicable Credit Information Company reporting). | Must Have |
| `REG-07` | Sec. 12(3), Sec. 14, Rule 14 | **Yes (Direct)** | Erasure subject only to a specific applicable legal retention requirement or statutory exception; Right to Nominate in profile. | Must Have |
| `REG-08` | Sec. 8(9), Sec. 13, Rule 9, Rule 14 | **Yes (Direct)** | Rule 9 business contact (DPO where applicable, otherwise designated person) and grievance workflow applying Rule 14 and conditional RB-IOS 2026 timelines. | Must Have |
| `REG-09` | Sec. 8(7)(a), Rule 8 + PMLA | **Yes (Reconciled)** | Retain only record categories for which an applicable law requires retention; document the provision, purpose, trigger date and expiry per category before placing a legal hold. | Must Have |
| `REG-10` | Sec. 17(1), Sec. 8(7) + CICRA | **Yes (Exception)** | Assess each claimed exception separately: active servicing and credit-information furnishing require a documented lawful basis; fraud/NPA holds require a specific legal basis, defined record scope and release criteria. An active loan or risk label alone is not a blanket deletion exemption. | Must Have |
| `REG-11` | Sec. 8(5), Rule 6 + RBI NBFC Cybersecurity Directions 2026 | **Yes (Critical)** | Risk-based safeguards, access control, encryption and auditability. Under the 2026 Directions, Chapter III applies to Base Layer NBFCs with assets below ₹500 crore and CICs; Chapter IV applies to Base Layer NBFCs with assets of ₹500 crore or above; Chapter V applies to Middle, Upper and Top Layer NBFCs (excluding CICs). Determine AFL's layer and audited asset-size basis using the current Scale Based Regulation Directions (`SRC-25`) before selecting the applicable chapter; confirm with Compliance. | Must Have |
| `REG-12` | Sec. 8(6), Rule 7 | **Yes (Critical)** | For DPDP, notify the Board and affected Data Principals without delay and provide detailed information to the Board within 72 hours (or a longer period permitted by the Board); do not apply a materiality screen to suppress a personal-data-breach notification. CERT-In reportability is assessed separately by incident category. | Must Have |
| `REG-13` | CERT-In and applicable RBI incident reporting | **Yes (Active)** | **6-hour CERT-In reporting** for specified reportable incidents; RBI reporting timelines and channel require separate applicability confirmation. | Must Have |
| `REG-14` | Sec. 9, Rules 10–12 | **Preventive** | AFL serves 18+ adults (`ASS-04`): strict adult-only product eligibility gate; separately assess Section 9, Rule 10 and any applicable Rule 12 exemption if child data is processed; apply Rule 11 guardian-verification steps only where personal data of a person with disability with a lawful guardian is processed. | Must Have |
| `REG-15` | Sec. 8(1)–(2) + RBI Digital Lending | **Yes (Critical)** | Binding Processor DPAs, RE-submitted DLA reporting through CIMS; listing is not RBI registration, authorisation or endorsement, no mobile resource scraping (`SRC-06`). | Must Have |
| `REG-16` | DPDP Sec. 16, Rule 15; RBI Digital Lending Directions, 2025 | **Conditional by data and activity scope** | Apply RBI India-storage requirements to the data and entities within the relevant paragraphs, alongside DPDP Section 16 and Rule 15; validate scope, exceptions and vendor flows. | Must Have |
| `REG-17` | Rule 6(1)(e), Rule 8(3) | **Yes (Direct)** | One year for (i) relevant logs and personal data for the security purposes in Rule 6(1)(e), and separately (ii) personal data, related traffic data and other processing logs for the Seventh Schedule purposes in Rule 8(3). Classify categories and purposes; this is not a blanket all-systems log rule. | Must Have |
| `REG-18` | Sec. 10, Rule 13 + FREE-AI | **Contingent / Ready** | AFL is not assumed to be a notified SDF in this fictional case. Re-check the latest Central Government notification at the time of applicability review; readiness measures are not evidence of designation (`ASS-03`, `DEC-04`). | Should Have |
| `REG-19` | RBI NBFC Responsible Business Conduct Second Amendment Directions, 2026 (Chapter IIIA) | **Effective 1 Jan 2027; conditional on entity/activity scope** | For an in-scope NBFC, apply Chapter IIIA to own/third-party advertising, marketing and product sales: explicit product-specific consent, clear terms/charges/risks, default “No”, no dark patterns/compulsory bundling, and explicit opt-in plus simple unsubscribe for promotional messages. The Direction excludes specified NBFC classes and has additional categories for Chapter IIIA; confirm AFL classification and product flows before implementation (`SRC-24`). | Must Have |


## 3. Later corrections and textual order

- **G.S.R. 892(E), 10 December 2025 (published in the Gazette on 11 December 2025):** corrigendum to the English DPDP Rules, 2025. The corrigendum should be read with G.S.R. 846(E); it does not replace the commencement schedule in G.S.R. 843(E).
- **S.O. 5458(E), 5 October 2026 (published 6 October 2026):** Digital Personal Data Protection (Removal of Difficulties) Order, 2026. It corrects the wording of Section 9(1) and Section 10(2)(c)(ii). It is a textual clarification and does not change the phased commencement dates.
- The one-year / eighteen-month dates are calculated from the Gazette publication date of 13 November 2025. Phase II therefore commenced on 13 November 2026; the eighteen-month tranche is scheduled for 13 May 2027.

**Source-check note:** the Gazette notifications control over summaries and secondary commentary. Confirm the latest official consolidated Act and Rules before any real implementation.
