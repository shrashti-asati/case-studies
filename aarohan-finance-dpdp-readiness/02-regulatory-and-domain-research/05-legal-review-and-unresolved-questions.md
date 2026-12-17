# Legal Review Questions and Unresolved Interpretations

**Document ID:** DOC-02-05  
**Version:** 1.0  
**Status:** Open for Counsel Sign-Off (`DEP-01`)  

> [!IMPORTANT]
> **BA Integrity Boundary:** A Business Analyst identifies and frames legal ambiguities for General Counsel (`STK-03`); the BA does **not** issue legal opinions. Every build item affected below carries a dependency on Counsel resolution prior to development freeze.

---

| ID | Topic | Legal / Privacy Question for Counsel (`STK-03`) | Affected Artefacts | Working BA Assumption Pending Sign-Off |
|---|---|---|---|---|
| `LQ-01` | Sec. 6 Consent vs. Sec. 7 Legal Use | Should statutory KYC (Aadhaar/PAN/CKYCR) and CICRA credit pulls rely on Sec. 7(a) legal compliance or be paired with Sec. 6 consent? | `REG-02`, `FR-04`, `BRL-02` | Present Rule 3 notice for all flows; separate mandatory loan/KYC processing from optional marketing consent toggles. |
| `LQ-02` | Withdrawal During Active Loan | For active-loan servicing, recovery and credit-information furnishing, what processing is based on consent and what may rely on another lawful basis or statutory duty? What notices, scope and withdrawal handling are required? | `REG-02`, `BRL-04` | Honour optional marketing/cross-sell opt-outs immediately; determine the lawful basis and explain any servicing/recovery/credit-information processing that continues after a consent withdrawal (`LQ-01`). |
| `LQ-03` | PMLA / NBFC KYC category-specific Scope Boundaries | Which auxiliary tables (clickstream telemetry, marketing lead scores, non-dispute call recordings) fall *outside* PMLA Sec. 12 and must be deleted on erasure? | `REG-09`, `BRL-09`, `05-02` | Map each identity and transaction record to the relevant PMLA Sec. 12(3) / PML Rules / NBFC KYC clause and correct trigger; do not assume every field in a KYC, sanction, disbursal or ledger system is retained for the same period. Telemetry, marketing and non-dispute audio require separate purpose/retention analysis. |
| `LQ-04` | Sec. 5(2) Notice for Closed Loans | Must Sec. 5(2) retrospective notices be sent to ~850k closed historical accounts sitting passively in category-specific PMLA/KYC retention archive, or only active borrowers? | `REG-03`, `TR-03` | Dispatch Sec. 5(2) notices to ~350k active borrowers & opted-in leads; confirm passive PMLA archive scope with Counsel. |
| `LQ-05` | Reference & Co-Applicant Contacts | Given RBI Digital Lending Ch. IV's ban on phone contact scraping, how should emergency/reference contacts be consented under Rule 3? | `REG-01`, `REG-15` | Eliminate non-consented reference fields; capture only verified co-applicants/guarantors with direct Rule 3 notice. |
| `LQ-06` | Rule 11 PwD Guardian Verification | What documentary proof suffices under Rules 10–12 when a lawful guardian acts on behalf of a person with disability? | `REG-14`, `FR-06` | Route Rule 11 cases through manual branch legal verification queue with court guardianship order upload. |
| `LQ-07` | Sec. 14 Nominee Activation | What exact identity & death/incapacity verification proof is needed before a DPDP nominee exercises Access/Correction/Erasure? | `REG-07`, `FR-11` | Allow nominee registration in profile; require GRO verification of death/incapacity certificate + nominee KYC. |
| `LQ-08` | Global SaaS Telemetry & RBI Ch. IV | Does sending masked IP/email metadata to global email/APM SaaS violate RBI Digital Lending's strict India storage rule? | `REG-16`, `05-02` | Pin all borrower-facing services to India cloud regions (`ap-south-1`) and scrub PII before any global SaaS telemetry. |
| `LQ-09` | CICRA Correction Sync | When a borrower corrects PAN/address under DPDP Sec. 12, what SLA and payload apply for notifying Credit Information Companies under CICRA 2005? | `REG-06`, `BRL-08` | Validate OVD -> update LOS/LMS atomically -> trigger CKYCR & CICRA dispute/update batch within standard reporting cycle. |
| `LQ-10` | Rule 4 Consent Manager Schema | Which exact technical payload/signature standard should `SOL-02` enforce across newly registered DPBI Consent Managers (post-Nov 2026)? | `REG-04`, `SOL-02` | Implement decoupled REST adapter pattern capable of supporting signed JSON consent artefacts without core LOS rework. |
| `LQ-11` | 8th Schedule Day-1 Languages | Is launching English + Hindi + Marathi + Tamil on 13 May 2027 (plus on-demand translation) compliant with Sec. 5(3), or are all 22 languages mandatory Day 1? | `REG-03`, `DEC-07` | Launch 4 primary footprint languages Day 1 via metadata CMS extensible to all 22 Eighth Schedule languages (`NFR-08`). |
| `LQ-12` | FREE-AI & Sec. 10 Algorithmic Audit | What level of model explainability and bias testing satisfies RBI FREE-AI (`ID=1306`) and potential future SDF Rule 13 audits for credit scoring? | `REG-18`, `SOL-08` | Maintain model cards, feature-exclusion logs, and annual fairness reviews (`FR-21`). |


## Regulatory source-use and legal interpretation boundary

The source register prioritises primary statutes, Gazette notifications, RBI directions and CERT-In instruments. Professional standards, public GitHub examples and Reddit discussions are classified as non-regulatory references and must not be cited as legal authority. This is a student portfolio case study, not legal advice or a compliance opinion. Before real-world use, qualified counsel/compliance owners must validate current amendments, commencement, entity coverage, clause-level interpretation, retention triggers, credit-information reporting basis, cross-border/data-residency scope and incident-notification duties. In particular, RB-IOS 2026 replaced RB-IOS 2021 from 1 July 2026, and RBI issued new NBFC cybersecurity Directions on 31 July 2026.
