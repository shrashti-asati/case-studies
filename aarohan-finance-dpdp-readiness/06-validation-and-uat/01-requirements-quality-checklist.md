# Requirements Quality Verification and Validation Checklist

**Document ID:** DOC-06-01  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

> [!NOTE]
> Aligned to IIBA BABOK® v3 (*Requirements Analysis and Design Definition*): **Verification** checks structural requirement quality; **Validation** confirms alignment to business & regulatory needs. No live stakeholder sign-off is claimed.

---

## 1. BABOK® v3 Verification Checklist

| Quality Criterion | Audit Check Across `BR-*`, `FR-*`, `NFR-*`, `BRL-*` | Outcome | Evidence |
|---|---|---|---|
| **Atomic** | Single testable behaviour per `FR-*` and `BRL-*`. | Pass | `FR-04` (Consent capture), `FR-05` (Withdrawal), `FR-06` (Age gate) cleanly decoupled. |
| **Complete** | All 18 `REG-*`, 12 `GAP-*`, and 8 `BN-*` items traced. | Pass | 100% mapped in `04-requirements-engineering/06-requirements-traceability-matrix.csv`. |
| **Consistent** | Internal consistency of proposed retention/SLA/breach rules across DPDP, PMLA, CICRA, RBI and CERT-In. | Review required | Proposed controls are documented in `BRL-09`, `BRL-10`, `BRL-12`, `BRL-13`; legal applicability and interpretations remain open review items. |
| **Unambiguous & Measurable** | Quantitative metrics replace vague qualifiers. | Pass | `NFR-04` (`<300 ms`), `BRL-12` (`15d/30d`), `BRL-16` (`>=365d`). |
| **Testable** | Every requirement paired with Gherkin AC (`US-*`) and UAT case (`TC-*`). | Pass | 24 cases (`TC-01`–`TC-24`) in `03-uat-test-cases-and-traceability.csv`. |
| **Prioritized** | MoSCoW rationale separates May 2027 Must-Haves from Should-Haves. | Pass | `BR-01`–`BR-09` Must Have; `BR-10`/`FR-07`/`FR-21` Should Have. |

---

## 2. Cross-Document Validation Checks

| Check ID | Validation Question | Outcome | Reference |
|---|---|---|---|
| `VAL-01` | Are unresolved legal questions (`LQ-01`–`LQ-12`) separated from settled statutory rules? | Pass | `02-regulatory-and-domain-research/05-*` |
| `VAL-02` | Are simulated findings (`03-02`) and proposed designs (`05-*`) explicitly labelled as non-implemented? | Pass | Document headers & disclosures |
| `VAL-03` | Is the strict analytics exclusion respected across all BA artefacts? | Pass | Zero SQL/Excel/Power BI files |
