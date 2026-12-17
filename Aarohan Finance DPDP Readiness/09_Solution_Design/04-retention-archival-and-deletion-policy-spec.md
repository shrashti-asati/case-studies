# Retention, Archival, and Deletion Policy Specification (`SOL-04`)

**Document ID:** DOC-05-04  
**Version:** 1.0  
**Status:** Proposed Target Design (Not Implemented)  

---

## 1. Statutory Precedence & Retention Taxonomy

Under **DPDP Act Sec. 8(7)(a)**, erasure upon consent withdrawal or purpose completion does **not** apply where retention is required for compliance with any law in force. AFL proposes a category-based retention model to reconcile DPDP with **PMLA 2002, RBI (NBFC – KYC) Directions, 2025 and CICRA 2005**. Retention periods and trigger dates must be validated for each record class; no universal five-year retention rule is assumed:

| Tier | Classification | Trigger & Retention Duration | Behaviour on Erasure Request |
|---|---|---|---|
| **Tier 1: `LEGAL_HOLD_ARCHIVE`** | Only record classes for which a specific statute, regulation, court order or documented legal hold requires retention (e.g., defined KYC/transaction records, subject to clause-level review). | The exact period and trigger date are set per record class in an approved retention schedule; active loan status alone is not a blanket retention period. | **Restricted retention.** Keep the minimum required data, restrict access and secondary use, log access, record legal basis and expiry/review date, and communicate the hold where appropriate. |
| **Tier 2: Statutory Security & Consent Proof** | Consent Ledger (`PDI-12`), SIEM Access/Traffic Logs (`PDI-15`), GRO Audit Tickets (`PDI-13`) | One year for the specifically scoped data and purposes under Rule 6(1)(e) and Rule 8(3), respectively, where each provision applies. Map each dataset to the exact purpose and rule; do not combine them into a blanket retention rule. Any longer period needs a separate legal basis and record-class trigger. | **Controlled retention.** Preserve required evidence with integrity controls and restrict access; expire or anonymize when the approved period ends. |
| **Tier 3: Purgeable Operational / Marketing PII** | Unconverted CRM Leads (`PDI-01`/`02`), Marketing Preferences, Non-dispute Call Audio (`PDI-10`), App Telemetry | **180 days** inactivity for unconverted leads; **1 year** for non-dispute audio; **instant** upon opt-out/erasure. | **Hard-Deleted or Irreversibly Anonymized** across CRM, dialer, and linked LSPs via API delete webhooks (`FR-13`, `FR-14`). |

---

## 2. Automated Purge & Dual-Control Governance (`FR-14`)

1. Daily `SOL-04` batch evaluates the approved category-level retention schedule (including each legal trigger and expiry) and the proposed `Lead_Last_Activity + 180 Days` inactivity rule. The 180-day lead rule remains subject to business/legal approval.
2. Any bulk purge batch exceeding **500 records** pauses for automated sanity threshold validation and dual-control sign-off (`STK-02` + `STK-05`) before irreversible commit.
3. Post-purge, `SOL-04` emits an anonymized purge-audit summary to `SOL-05` (`PDI-15` retained one year for the specifically scoped Rule 6(1)(e) / Rule 8(3) data and purposes).
