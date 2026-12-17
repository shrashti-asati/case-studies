# Post-Implementation Evaluation and Benefits Monitoring Plan

**Document ID:** DOC-07-03  
**Version:** 1.0  
**Status:** Future Evaluation Criteria Only (No Analytics Executed)  

> [!IMPORTANT]
> **Analytics Boundary:** This document defines *future* evaluation KPIs per BABOK® v3 (*Solution Evaluation*). **Zero SQL queries, Excel calculations, Power BI visuals, or synthetic KPI results have been executed here.**

---

## Future Benefits & Compliance Evaluation Criteria (`KPI-01` – `KPI-06`)

| KPI ID | Evaluation Metric | Linked `BR-*` | Target Post-Go-Live Benchmark | Owner |
|---|---|---|---|---|
| `KPI-01` | **Rule 3 Notice & Consent Receipt Coverage** (% onboarding flows with valid `consent_id` & `notice_version_id`) | `BR-01`, `BR-02` | 100% of applicable notices for new digital/branch processing; consent receipts counted only for consent-backed purposes | `STK-02` |
| `KPI-02` | **Opt-Out Propagation Latency** (borrower withdrawal to CRM & LSP webhook acknowledgement) | `BR-02` | <=60 seconds (99% of events) | `STK-05` |
| `KPI-03` | **DSAR & Grievance SLA Adherence** (% closed within 15-business-day internal target and separately tracked applicable DPDP/RB-IOS timelines) | `BR-04`, `BR-05` | >=90% within 15-business-day internal target; statutory/escalation measures segmented by applicable regime | `STK-08` |
| `KPI-04` | **Statutory Retention Integrity** (premature deletion of legally retained records; timely purge after approved retention expiry; lead purge per approved policy) | `BR-06` | 0 premature PMLA deletions | `STK-03` |
| `KPI-05` | **Adult-Only Product Eligibility Check Effectiveness** (minor PII rows written to CRM/LOS) | `BR-03` | 0 minor PII records stored | `STK-07` |
| `KPI-06` | **LSP Gate & Breach Drill Readiness** (% active LSPs with valid DPA and evidence of required RE DLA reporting/current published details; tabletop drill <=6h/72h) | `BR-08`, `BR-09` | 100% valid LSPs; drill pass | `STK-04`, `STK-10` |
