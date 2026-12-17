# Training, SOP Ownership, and BA Handover Pack

**Document ID:** DOC-07-02  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## 1. Standard Operating Procedures (SOPs) & Operational Ownership

| SOP ID | SOP Title | Process Owner (`STK-*`) | Key Controls Governed |
|---|---|---|---|
| `SOP-01` | Rule 3 Notice Versioning & 8th Schedule Updates | `STK-02` (Privacy Lead) | `BRL-01`, `NFR-10` |
| `SOP-02` | Branch Paperless V-CIP Scan & Rule 11 Guardian Queue | `STK-07` (Lending Ops) | `FR-06`, `FR-15` |
| `SOP-03` | Unified DSAR, Nominee & 15d/30d Grievance Handling | `STK-08` (GRO) | `BRL-06`, `BRL-08`, `BRL-12` |
| `SOP-04` | Category-Based Statutory Retention Hold & Dual-Control Bulk Purge Approval | `STK-03` (Legal) & `STK-05` (IT) | `BRL-09`, `BRL-10`, `BRL-11` |
| `SOP-05` | CERT-In 6h (where reportable), applicable RBI and DPDP Rule 7 breach playbook | `STK-04` (CISO) & `STK-02` | `BRL-13`, `FR-16` |
| `SOP-06` | LSP / Recovery Onboarding, CIMS Check & Annual Audit | `STK-10` & `STK-03` | `BRL-15`, `FR-18`, `FR-19` |

---

## 2. Role-Based Training Plan (`TR-06`)

- **Branch & Credit Ops (`STK-07`):** Mandatory paperless V-CIP tablet upload training, ban on local PDF saves/emails, `<18` block handling, and Rule 11 guardian escalation.
- **Support & GRO (`STK-08`):** Unified Rights Portal operation, statutory partial-hold customer scripting, nominee activation verification, and Day 15/Day 25 SLA management.
- **SecOps & IT (`STK-04`, `STK-05`):** >=2 pre-May 2027 tabletop drills for 6h/72h breach clocks, >=365d SIEM alerting, and dual-control bulk purge sign-off.
- **Marketing & LSPs (`STK-10`):** Ban on dark patterns/pre-ticked boxes, real-time opt-out webhook compliance, and RBI Digital Lending Ch. IV mobile-permission bans.

---

## 3. BA Handover Actions for Downstream Teams

1. **Legal (`STK-03`):** Resolve `LQ-01`–`LQ-12` (`02-regulatory-and-domain-research/05-*`) and issue DPA addenda (`TR-05`).
2. **Architecture & IT (`STK-05`, `STK-06`):** Configure India CMP core (`DEC-02`), build `SOL-01`–`SOL-08` orchestration, expand SIEM to >=365 days, and remove offshore email relay.
3. **QA (`STK-09`):** Execute `TC-01`–`TC-24` (`06-validation-and-uat/03-*`) in India staging post-SIT.
4. **Portfolio Student:** Execute independent SQL/Excel/Power BI track per `analytics-handoff/01-analytics-scope-handoff-note.md`.
