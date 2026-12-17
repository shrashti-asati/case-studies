# Analytics Scope Scope Definition Note (Independent Student Execution)

**Document ID:** DOC-AH-01  
**Version:** 1.0  
**Status:** Scope Definition Specification Only (Zero Analytics Executed)  

> [!IMPORTANT]
> **Strict Exclusion Boundary:** In accordance with Section 2 of the project scope, **zero** SQL scripts, Excel analytical workbooks, Power BI `.pbix` files, synthetic raw datasets, or KPI calculations were created in this repository.

> **PDI scope clarification:** The master Personal Data Inventory contains `PDI-01`–`PDI-16`. This scope definition intentionally covers only `PDI-01`–`PDI-15`; `PDI-16` (HR data) is deferred to a separate Phase 2 workstream and is not part of the current analytics scope.

---

## How Independent SQL, Excel & Power BI Work Connects to These BA Requirements

When executing the separate **Data & BI Analytics Track** independently, the portfolio owner can trace directly back to the baselined BA specifications as follows:

1. **Entity & Schema Alignment (`06-solution-and-process-design/02-personal-data-inventory-and-flows.md`):**
   - Model relational SQL tables representing `PDI-01`–`PDI-15` (Consent Receipts `SOL-01`, Loan Accounts/Legal Holds `SOL-04`, DSAR & Grievance Tickets `SOL-03`, and LSP Compliance Registry `SOL-06`) using anonymized/synthetic IDs only.
2. **Business Rules Translated to SQL Logic (`05-requirements-engineering/04-business-rules-catalogue.md`):**
   - Apply `BRL-12` (15-business-day internal target and conditional RB-IOS 2026 escalation-risk threshold) to measure DSAR turnaround compliance.
   - Apply `BRL-09` & `BRL-11` (category-specific statutory retention periods and trigger dates, plus the proposed 180-day lead inactivity rule) to classify retention eligibility.
   - Apply `BRL-02` & `BRL-04` (purpose-level `P01`–`P04` grant vs. withdrawal events) to measure consent opt-in/withdrawal rates.
3. **Executive Power BI / Excel Dashboard Alignment (`08-implementation-and-portfolio/03-post-implementation-evaluation-plan.md`):**
   - Build visuals tracking `KPI-01` through `KPI-06` for `STK-01` (CRO), `STK-02` (Privacy Lead), and `STK-08` (GRO).
