# User Acceptance Testing (UAT) Strategy and Test Plan

**Document ID:** DOC-06-02  
**Version:** 1.0  
**Status:** Testing Plan Prepared (Not Executed)  

> [!IMPORTANT]
> **Testing Integrity Disclosure:** This is a **UAT planning artefact only**. No UAT execution, live defect logging, or business approval has occurred.

---

## 1. Test Scope & Environment Strategy

- **Objective:** Validate in a staging environment (India AWS `ap-south-1` with masked QA-generated test profiles) that proposed controls (`SOL-01`–`SOL-08`) satisfy `FR-01`–`FR-28`, `NFR-01`–`NFR-10`, and `BRL-01`–`BRL-20` before **13 May 2027**.
- **In-Scope:** Multilingual Rule 3 notices on *Aarohan QuickLoan*/Web, granular consent & withdrawal webhooks, `<18` pre-persistence gate, Rule 4 CM adapter, DSAR Portal (Access, Correction, Erasure with category-based statutory retention review, Nomination), GRO 15-business-day internal target / conditional RB-IOS escalation threshold SLA timers, branch tablet DLP/encryption, CERT-In / applicable RBI / DPDP Rule 7 breach SOAR simulation, LSP DPA / RE DLA reporting-evidence gate, India residency, and RBI Chapter IIIA product-sale / promotional-consent journeys where applicable.
- **Out-of-Scope:** Production customer PII testing (strictly barred) and downstream student SQL/Excel/Power BI analytics.

---

## 2. Entry & Exit Criteria

### Entry Criteria
1. 100% SIT pass with zero open Sev-1/Sev-2 defects.
2. Legal sign-off on `LQ-01`–`LQ-13` (`DEP-01`) and 4-language Rule 3 notice copy (`DEP-05`).
3. Staging mocks active for DPBI Consent Manager, CKYCR, CICs, and LSP webhooks.
4. All 32 test cases (`TC-01`–`TC-32`) baselined in `03-uat-test-cases-and-traceability.csv`.

### Exit Criteria *(For Future Execution)*
1. **100% execution** of `TC-01`–`TC-32` and **100% pass rate** on Must-Have statutory controls.
2. **Zero open Sev-1 (Critical) or Sev-2 (High) defects.**
3. Completed UAT Sign-Off Checklist (`04-defect-log-and-signoff-checklist.md`).

---

## 3. Defect Severity & Retesting Protocol

| Severity | Definition | Target Fix SLA | Retest Requirement |
|---|---|---|---|
| **Sev-1 (Critical)** | Statutory failure (`<18` PII saved, PMLA record deleted early, unmasked Aadhaar, broken opt-out). | <=24 hrs | Full regression on affected module + linked `BRL-*`. |
| **Sev-2 (High)** | Workflow failure risking regime-specific grievance timeline or broken LSP webhook sync without workaround. | <=48 hrs | Re-run failed `TC-*` + adjacent integration tests. |
| **Sev-3 (Medium)** | Minor UI/translation alignment issue with functional workaround. | <=5 business days | Verify fix in next staging build. |
| **Sev-4 (Low)** | Cosmetic polish without compliance impact. | Backlog | Visual confirmation prior to release. |
