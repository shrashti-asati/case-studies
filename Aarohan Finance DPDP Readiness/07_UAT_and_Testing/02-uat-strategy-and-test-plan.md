# User Acceptance Testing (UAT) Strategy and Test Plan

**Document ID:** DOC-06-02  
**Version:** 1.0  
**Status:** Testing Plan Prepared (Not Executed)  

> [!IMPORTANT]
> **Testing Integrity Disclosure:** This is a **UAT planning artefact only**. No UAT execution, live defect logging, or business approval has occurred.

---

## 1. Test Scope & Environment Strategy

- **Objective:** Validate in a staging environment (India AWS `ap-south-1` with masked QA-generated test profiles) that proposed controls (`SOL-01`–`SOL-08`) satisfy `FR-01`–`FR-28`, `NFR-01`–`NFR-10`, and `BRL-01`–`BRL-20` before **13 May 2027**.
- **In-Scope:** Multilingual Rule 3 notices on *Aarohan QuickLoan*/Web, granular consent & withdrawal webhooks, adult-only product eligibility gate (assumed business policy; not a blanket statutory prohibition), Rule 4 CM adapter, DSAR Portal (Access, Correction, Erasure with category-based statutory retention review, Nomination), GRO 15-business-day internal target / conditional RB-IOS escalation threshold SLA timers, branch tablet DLP/encryption, CERT-In / applicable RBI / DPDP Rule 7 breach SOAR simulation, LSP DPA / RE DLA reporting-evidence gate, India residency, and RBI Chapter IIIA product-sale / promotional-consent journeys where applicable.
- **Out-of-Scope:** Production customer PII testing (strictly barred) and downstream analytics workstream (`06_Analytics_Workstream/` — Phase A synthetic-data SQL/Excel only; Power BI dashboard not included).

---

## 2. Entry & Exit Criteria

### Entry Criteria
1. 100% SIT pass for in-scope components, with zero open Sev-1 / Sev-2 defects.
2. Counsel / Compliance decisions recorded for the legal questions that affect the test scope (`LQ-01`–`LQ-13`); approved notice text and language validation evidence are available for relevant scenarios.
3. Staging mocks / test endpoints active for a registered Consent Manager, CKYCR, CICs, and LSP webhooks.
4. All 32 scenarios (`TC-01`–`TC-32`) baselined in `03-uat-test-cases-and-traceability.csv`.

### Exit Criteria *(For Future Execution)*
1. **100% execution** of all 32 cases, with all applicable Must-Have controls passing. Any unresolved critical / high defect blocks exit unless an authorised business owner formally accepts the residual risk and Legal / Compliance approves where a legal obligation is implicated.
2. **Zero open Sev-1 (Critical) or Sev-2 (High) defects.**
3. Completed UAT Sign-Off Checklist (`04-defect-log-and-signoff-checklist.md`).

---

## 3. Defect Severity & Retesting Protocol

| Severity | Definition | Target Fix SLA | Retest Requirement |
|---|---|---|---|
| **Sev-1 (Critical)** | Critical failure of a mandatory legal / security safeguard (for example, premature deletion of a record subject to a confirmed legal hold, unauthorised disclosure of sensitive identity data, or failure of an applicable withdrawal control). | <=24 hrs | Full regression on affected module + linked `BRL-*`. |
| **Sev-2 (High)** | Workflow failure risking regime-specific grievance timeline or broken LSP webhook sync without workaround. | <=48 hrs | Re-run failed `TC-*` + adjacent integration tests. |
| **Sev-3 (Medium)** | Minor UI/translation alignment issue with functional workaround. | <=5 business days | Verify fix in next staging build. |
| **Sev-4 (Low)** | Cosmetic polish without compliance impact. | Backlog | Visual confirmation prior to release. |


**Classification note:** The `<18` gate is an assumed product eligibility policy and is not presented as a blanket DPDP statutory prohibition. Classify a failure against the approved product requirement and risk assessment rather than automatically treating every age-gate failure as a statutory breach.

## 4. Execution evidence and status controls

- The test-case register is a design baseline only. All 32 rows are currently `Not Executed`.
- Record each run in `05-uat-execution-log-template.csv`; retain screenshots, logs, masked test data references and approvals in `test-evidence/` only after authorised execution.
- Use `06-uat-summary-and-coverage-report.md` to report actual run totals, pass / fail / blocked counts, defects, retests, evidence gaps and approval state. Update it only from the execution log and retained evidence.
- Do not record a pass from expected-result wording alone. A test is Passed only after an actual observed result has been compared with the expected result by an authorised tester.
