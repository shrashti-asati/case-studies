# Simulated Discovery Findings

**Document ID:** DOC-03-02  
**Version:** 1.0  
**Status:** Simulated Case-Study Evidence  

> [!IMPORTANT]
> **Explicit Simulation Label:** All workshop observations, system limitations, and metrics below are **SIMULATED** for the fictional *Aarohan Finance Limited (AFL)* scenario. They are **not** real interview records.

---

## 1. Simulated Workshop & Audit Outputs

| Simulated Session | Simulated Stakeholders | Key Simulated Findings |
|---|---|---|
| `SIM-DOC-01` (App & Policy Audit) | BA Lead, `STK-02`, `STK-05` | *Aarohan QuickLoan* & web portal use one bundled *"I agree to Terms & Conditions and Privacy Policy"* checkbox linking to a 14-page English PDF (`ISS-04`). No itemized Rule 3 notice, no withdrawal button, and no DPBI complaint info exist. |
| `SIM-SYS-01` (IT & CISO Walkthrough) | BA Lead, `STK-04`–`STK-06` | Core LOS/LMS sit on AWS Mumbai (`ap-south-1`), but: (a) LOS only stores a single boolean `consent_flag = Y/N` (`ASS-07`); (b) SIEM logs purge after **90 days** (a potential gap for categories and purposes that fall within Rule 6(1)(e) or Rule 8(3); the exact datasets and purposes still require mapping); (c) marketing CRM uses an offshore email relay storing borrower emails/IPs outside India. |
| `SIM-OPS-01` (Branch & Lending Ops) | BA Lead, `STK-07` | Branch staff scan paper KYC forms, email PDFs to central credit ops, and leave copies on local PCs (`ISS-03`). *Aarohan QuickLoan* persists lead forms to CRM before checking DOB `<18`. Credit ML scoring lacks structured FREE-AI explainability/fairness logs (`ASS-09`). |
| `SIM-VND-01` (LSP & Recovery Review) | BA Lead, `STK-03`, `STK-10` | 3 of 8 LSPs lack DPDP DPA addenda (`ISS-02`); 1 legacy LSP DLA still requests optional mobile storage permissions violating RBI Digital Lending Ch. IV; recovery overdue files are emailed as password-protected CSVs (`ASS-08`). |
| `SIM-GRO-01` (Grievance & DSAR Review) | BA Lead, `STK-08` | Access/deletion/opt-out emails arrive at `support@` and are tracked in an Excel sheet (`ISS-05`). Average turnaround is 18–45 days; 2 tickets breached 30 days due to manual multi-DB queries and PMLA uncertainty. |

---

## 2. Assumed Current-State Process Ownership

| Process Area | Owner (`STK-*`) | Core Systems | External Processors |
|---|---|---|---|
| Digital & Branch Onboarding + KYC | `STK-07` | *Aarohan QuickLoan*, Web, LOS, V-CIP | LSPs, UIDAI/KUA, CKYCR, CICs |
| Underwriting, Servicing & Recovery | `STK-07` | LMS, Credit ML Engine, Dialer | Payment Gateways, Recovery Agencies |
| Marketing & Retargeting | `STK-05` / Mktg | CRM, Email/SMS Gateways | LSPs, Global Email SaaS |
| DSAR & Grievance Redressal | `STK-08` | Shared Mailbox, Excel Tracker | Borrowers (`STK-11`), RBI Ombudsman |
| Security, Logging & Breach IR | `STK-04` | SIEM, Cloud KMS, IAM | CERT-In, RBI DAKSH, DPBI |
| Vendor & LSP Governance | `STK-03`, `STK-10` | Contract Repository | 8 LSPs, KYC, Cloud & Recovery Vendors |
