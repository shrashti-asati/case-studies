# Aarohan Finance DPDP Readiness — Simulated KPI Results (Phase A Analytics)

**Snapshot / as-of date:** 2026-12-15 (18:00)  
**Measurement window (onboarding facts):** 2026-01-01 to 2026-11-30  
**Engine:** SQLite 3 (queries in `sql/02_kpi_queries.sql`; equivalent formula-driven Excel workbook in `excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx`)  
**Generated:** 2026-12-17 13:18

> **Synthetic data disclaimer:** 100% synthetic / fictional data generated programmatically with a fixed seed. These are **simulated** KPI results for a fictional NBFC scenario. They are **not** real borrower data and **not** evidence of any real lender's compliance, control effectiveness or business performance. Retention periods are illustrative configuration only and are not legal advice (LQ-03). `P01`/`P02` lawful-ground decisions remain pending the purpose-wise matrix (LQ-01) and are not counted as consent receipts.

## 1. Headline KPI Scorecard (KPI-01 to KPI-06)

| KPI | KPI Name | Simulated Result | Target | Status | Linked BR | Owner Role |
|---|---|---|---|---|---|---|
| KPI-01 | Rule 3 Notice & Consent Receipt Coverage | 96.23% | 100.00% | NOT MET | BR-01, BR-02 | STK-02 |
| KPI-02 | Opt-Out Propagation Latency | 98.33% | 99.00% | NOT MET | BR-02 | STK-05 |
| KPI-03 | DSAR & Grievance SLA Adherence | 90.49% | 90.00% | MET | BR-04, BR-05 | STK-08 |
| KPI-04 | Statutory Retention Integrity | 0 records | 0 records | MET | BR-06 | STK-03 |
| KPI-05 | Adult-Only Eligibility Gate Effectiveness | 0 records | 0 records | MET | BR-03 | STK-07 |
| KPI-06 | LSP Gate & Breach Drill Readiness | 62.50% | 100.00% | NOT MET | BR-08, BR-09 | STK-04, STK-10 |

Status is evaluated against the simulated benchmark targets defined in `10_Project_Governance_and_Readiness/03-post-implementation-evaluation-plan.md`.

## 2. KPI Detail Views

### KPI-01 — Rule 3 Notice & Consent Receipt Coverage

**Simulated result:** 96.23% (2502 of 2600 onboarding flows) — **NOT MET** (target 100%).

| Channel | Channel Name | Applications | Compliant | Coverage % |
|---|---|---|---|---|
| LSP_DLA | LSP / DLA API | 315 | 294 | 93.33% |
| BRANCH | Branch Tablet | 336 | 321 | 95.54% |
| WEB | Aarohan Website Portal | 524 | 504 | 96.18% |
| APP | Aarohan QuickLoan App | 1425 | 1383 | 97.05% |

Gap reasons (non-exclusive counts across 2,600 applications): missing `consent_id` = 32; missing `notice_version_id` = 22; standalone Rule 3 notice not shown = 18; notice shown after application persistence = 26.

### KPI-02 — Opt-Out Propagation Latency

**Simulated result:** 98.33% met ≤60s (177/180) — **NOT MET** (target 99%). Breaches: 3; pending LSP acknowledgements: 1; average end-to-end latency 12.7s; max 134.0s.

| Purpose | Withdrawals | SLA Met | SLA Met % | Avg Latency (s) | Max Latency (s) | Breaches |
|---|---|---|---|---|---|---|
| P03_MARKETING_PROMO | 123 | 120 | 97.56% | 13.4 | 134.0 | 3 |
| P04_PARTNER_CROSS_SELL | 57 | 57 | 100.00% | 11.4 | 44.0 | 0 |

| Latency Bucket | Withdrawals |
|---|---|
| <= 10 sec | 94 |
| 11-30 sec | 72 |
| 31-60 sec | 11 |
| Pending / no acknowledgement | 1 |
| > 60 sec | 2 |

### KPI-03 — DSAR & Grievance SLA Adherence

**Simulated result:** 90.49% of closed tickets resolved within 15 business days (1303/1440) — **MET** (target ≥90%). Average 8.9 business days; max 34 business days. The 15-business-day target is an internal service objective (BRL-12); statutory/escalation timelines are tracked separately by regime.

| Regime | Closed Tickets | Met | Adherence % | Avg Business Days |
|---|---|---|---|---|
| DPDP_RULE14 | 911 | 811 | 89.02% | 9.2 |
| INTERNAL_GRIEVANCE | 222 | 204 | 91.89% | 8.5 |
| RB_IOS_2026 | 307 | 288 | 93.81% | 8.4 |

| Status | Open Tickets | Over 15 BD | Within 15 BD | Avg Elapsed BD | Max Elapsed BD |
|---|---|---|---|---|---|
| ESCALATED | 32 | 32 | 0 | 81.7 | 139 |
| OPEN | 128 | 60 | 68 | 21.0 | 65 |

### KPI-04 — Statutory Retention Integrity

**Simulated result:** 0 premature statutory / legal-hold deletions — **MET** (target 0). Diagnostics: expired non-hold records due = 543; timely purged = 513 (94.48% within 30 days of expiry); overdue not purged = 30; legal-hold records retained = 149 (purged while on hold = 0). CRM leads due for 180-day purge = 606; purged on time = 587 (96.86%); overdue = 19; premature lead purges = 0.

| Record Class | Retention Months (illustrative) | Expired Non-Hold Due | Timely Purged | Timely Purge % | Overdue Not Purged | Legal Holds | Premature Deletions |
|---|---|---|---|---|---|---|---|
| COLLECTION_AUDIO | 24 | 112 | 107 | 95.54% | 5 | 14 | 0 |
| CONTRACT_RECORD | 60 | 51 | 49 | 96.08% | 2 | 31 | 0 |
| CREDIT_BUREAU_LINK | 36 | 180 | 167 | 92.78% | 13 | 25 | 0 |
| KYC_IDENTITY | 60 | 51 | 50 | 98.04% | 1 | 28 | 0 |
| TRANSACTION_LOG | 60 | 149 | 140 | 93.96% | 9 | 51 | 0 |

Retention periods shown are **illustrative configuration for the synthetic scenario** and remain subject to Legal validation (LQ-03) — not legal advice.

### KPI-05 — Adult-Only Eligibility Gate Effectiveness

**Simulated result:** 0 minor PII records persisted to CRM/LOS — **MET** (target 0). Age-gate checks: 2,903; adult passed: 2,832; minor attempts rejected pre-persistence: 71 (2.45% of checks; 100.00% rejected pre-persistence). Age-gate data is stored as anonymised daily aggregates only — no minor or applicant identifiers are present.

| Channel | Checks | Adult Passed | Minor Rejected | Minor % of Checks | Minor PII Persisted |
|---|---|---|---|---|---|
| APP | 1521 | 1478 | 43 | 2.83% | 0 |
| BRANCH | 405 | 396 | 9 | 2.22% | 0 |
| LSP_DLA | 376 | 366 | 10 | 2.66% | 0 |
| WEB | 601 | 592 | 9 | 1.50% | 0 |

### KPI-06 — LSP Gate & Breach Drill Readiness

**Simulated result:** 62.50% of active LSPs pass the compliance gate (5/8) — **NOT MET** (target 100%). Tabletop breach drills: 2/2 PASS (PASS; CERT-In 6h where reportable / DPDP 72h detailed-information clocks met).

| LSP ID | LSP Name | Active | DPA Status | DLA Reporting Evidence | Published Details Current | Gate Result | Gate Reason |
|---|---|---|---|---|---|---|---|
| LSP-05 | Udyam Lending Partner | 1 | VALID | VERIFIED | NO | BLOCKED | PUBLISHED_DETAILS_NOT_CURRENT |
| LSP-06 | Setu Finance Connect | 1 | EXPIRED | VERIFIED | YES | BLOCKED | DPA_NOT_VALID |
| LSP-07 | Arunodaya Finserv | 1 | VALID | PENDING | YES | BLOCKED | DLA_EVIDENCE_NOT_VERIFIED |
| LSP-01 | Vridhi FinServe | 1 | VALID | VERIFIED | YES | PASS | PASS |
| LSP-02 | Nexa Loan Assist | 1 | VALID | VERIFIED | YES | PASS | PASS |
| LSP-03 | Pragati Credit Desk | 1 | VALID | VERIFIED | YES | PASS | PASS |
| LSP-04 | Sahayak Digital Partners | 1 | VALID | VERIFIED | YES | PASS | PASS |
| LSP-08 | Kiran Loan Marketplace | 1 | VALID | VERIFIED | YES | PASS | PASS |

| Drill ID | Drill Date | Scenario | Hours to CERT-In | CERT-In 6h Check | Hours to DPDP Detailed Info | DPDP 72h Check | Overall Result |
|---|---|---|---|---|---|---|---|
| DR-01 | 2026-09-18 | LSP webhook data exposure (simulated tabletop) | 3.5 | MET | 41.0 | MET | PASS |
| DR-02 | 2026-11-20 | Lost branch tablet with masked KYC cache (simulated tabletop) | 4.8 | MET | 64.5 | MET | PASS |

## 3. Data Quality Checks

Consolidated control checks: **24/24 PASS, 0 FAIL** (full check list in `outputs/data_quality_report.csv`; SQL in `sql/03_data_quality_checks.sql`).

| Check ID | Category | Check Name | Violations | Expected | Status |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

## 4. Supporting Analysis (Supplemental)

### Optional consent opt-in rates (P03 / P04; default OFF, consent-backed)

| Purpose | Purpose Name | Eligible Applications | Grants | Opt-in % | Withdrawals | Withdrawal % of Grants |
|---|---|---|---|---|---|---|
| P03_MARKETING_PROMO | Marketing & promotional communications | 2600 | 893 | 34.35% | 123 | 13.77% |
| P04_PARTNER_CROSS_SELL | Partner / third-party cross-sell | 2600 | 486 | 18.69% | 57 | 11.73% |

`P01`/`P02` are not marked as consent-backed receipts because their lawful-ground position remains pending the purpose-wise matrix (LQ-01).

### Monthly volumes (Jan–Nov 2026)

| Month | Applications | Approved | Consent Grants | Withdrawals | Tickets Opened | Tickets Closed |
|---|---|---|---|---|---|---|
| 2026-01 | 187 | 102 | 112 | 1 | 131 | 86 |
| 2026-02 | 187 | 116 | 102 | 3 | 116 | 112 |
| 2026-03 | 183 | 109 | 101 | 6 | 135 | 122 |
| 2026-04 | 221 | 134 | 115 | 8 | 154 | 158 |
| 2026-05 | 233 | 143 | 118 | 18 | 136 | 143 |
| 2026-06 | 252 | 152 | 131 | 9 | 143 | 134 |
| 2026-07 | 246 | 153 | 146 | 25 | 143 | 131 |
| 2026-08 | 258 | 165 | 135 | 20 | 154 | 152 |
| 2026-09 | 288 | 188 | 140 | 17 | 172 | 143 |
| 2026-10 | 285 | 167 | 156 | 28 | 171 | 155 |
| 2026-11 | 260 | 163 | 123 | 45 | 99 | 95 |

### Simulated incidents and breach-notification clocks

| Incident | Category | Detected At | Affected Data Principals | CERT-In 6h Status | Hours to CERT-In | Hours to DPDP Intimation | Hours to DPDP Detailed Info | DPDP 72h Status | Status |
|---|---|---|---|---|---|---|---|---|---|
| INC-2026-001 | MISCONFIGURED_SHARE | 2026-02-18 09:15:00 | 1840 | MET | 3.42 | 4.25 | 48.75 | MET | CLOSED |
| INC-2026-002 | PHISHING | 2026-04-07 22:10:00 | 12 | MET | 3.92 | 4.58 | 65.33 | MET | CLOSED |
| INC-2026-003 | LOST_DEVICE | 2026-06-21 11:00:00 | 3 | MET | 2.83 | 3.33 | 55.0 | MET | CLOSED |
| INC-2026-004 | VENDOR_BREACH | 2026-08-05 16:30:00 | 420 | MET | 3.67 | 4.5 | 65.0 | MET | CLOSED |
| INC-2026-005 | UNAUTHORISED_ACCESS_ATTEMPT | 2026-10-12 03:20:00 | 0 | NOT_APPLICABLE |  |  |  | NOT_APPLICABLE | CLOSED |
| INC-2026-006 | PHISHING | 2026-12-14 22:00:00 | 5 | MET | 3.67 | 4.25 |  | PENDING_WITHIN_72H | UNDER_REVIEW |

## 5. Notes & Limitations

- **Synthetic only:** fixed-seed generated data for a fictional lender; no real borrower or customer records.
- **Snapshot:** LSP registry and KPI calculations are as of 2026-12-15; onboarding facts cover 2026-01-01 to 2026-11-30.
- **Internal target:** 15 business days is an internal service target (BRL-12); DPDP Rule 14 and conditional RB-IOS 2026 regimes are shown separately and require legal validation.
- **Retention periods:** category-level `retention_months` values are illustrative and subject to Legal review (LQ-03).
- **Dashboard:** the Power BI dashboard is **not included** in Phase A. Build it from the dataset / CSV extracts in `data/` using the KPI definitions in `sql/02_kpi_queries.sql` and the handoff notes in `README.md`.
- **Excel parity:** `excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx` uses live formulas on the same dataset and is expected to match these SQL results. Recalculate (F9) on open if values are not cached.
