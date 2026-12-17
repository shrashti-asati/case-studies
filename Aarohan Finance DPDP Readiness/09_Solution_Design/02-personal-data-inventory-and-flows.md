# Personal Data Inventory (RoPA) and Data Flow Specification

**Document ID:** DOC-05-02  
**Version:** 1.0  
**Status:** Proposed Target Design (Not Implemented)  

---

## 1. End-to-End Personal Data Flow

```mermaid
flowchart LR
    IN[Applicant / LSP DLA / Branch Tablet] -->|TLS 1.3 + Rule 3 Notice| GATE[SOL-01 Age Gate & Consent Ledger]
    GATE -->|>=18 + Receipt| CORE[LOS / LMS / DMS AWS Mumbai ap-south-1]
    GATE -->|P03 Opt-in Only| CRM[Marketing CRM AWS Mumbai]
    CORE -->|Statutory KYC/Credit| STAT[CKYCR / UIDAI / CICs]
    CORE -->|>60 DPD Masked API| REC[SOL-06 Recovery Portal]
    CORE -->|Post-closure statutory retention (record-class specific)| HOLD[LEGAL_HOLD_ARCHIVE]
    CRM -->|180d Inactive / Withdrawal| PURGE[Hard Delete / Anonymize SOL-04]
```

---

## 2. Personal Data Inventory / RoPA (`PDI-01` – `PDI-16`)

| PDI ID | Data Domain | Core Data Elements | Source | Purpose & DPDP Basis | India Storage System | Processors Shared | Retention / Hold Rule |
|---|---|---|---|---|---|---|---|
| `PDI-01` | Prospect Leads | Name, Mobile, Email, City, Amount | *Aarohan QuickLoan* / Web | `P03` (Sec. 6 Consent) | CRM (AWS Mumbai) | India SMS/WhatsApp | 180d inactive or instant withdrawal purge |
| `PDI-02` | LSP DLA Leads | Name, Mobile, PAN Hash, Income, `consent_id` | 8 LSP DLAs | `P01` (Sec. 6 Consent) | Gateway -> LOS/CRM | Originating LSP | 180d if unconverted; else loan lifecycle |
| `PDI-03` | `<18` Gate Telemetry | Timestamp, Channel, Anonymized Count | All Channels | `AGE_AUDIT` (adult-only product eligibility control; not a blanket DPDP Sec. 9 prohibition) | `SOL-01` Audit Log | None | 365d (anonymized aggregate only; no applicant identifiers) |
| `PDI-04` | Identity / KYC | Masked Aadhaar, PAN, OVD, Photo, CKYCR ID | e-KYC / V-CIP / Branch | `P01` (lawful ground to be confirmed in purpose-wise matrix; Section 7(a) only if its specific conditions are met) | LOS & DMS (Mumbai) | UIDAI/KUA, CKYCR, KYC API | PMLA Sec. 12(3) identity-record period where applicable; confirm exact record type and trigger against current NBFC KYC directions |
| `PDI-05` | V-CIP Video & Geo | Live Video, Timestamp, Lat/Long | Mobile V-CIP | `P01` (RBI KYC purpose; DPDP lawful ground to be validated separately) | Encrypted DMS (Mumbai) | India V-CIP Vendor | PMLA Sec. 12(3) identity-record period where applicable; confirm exact record type and trigger against current NBFC KYC directions |
| `PDI-06` | Financial / AA Data | Bank Statements, ITR, GST, AA JSON | AA / Upload | `P01` (Sec. 6 Consent) | LOS Store (Mumbai) | Account Aggregator, OCR | Retention period to be determined by the approved purpose/record-class schedule and applicable law; rejected-application retention requires legal approval |
| `PDI-07` | Credit Bureau Data | Score, Tradelines, Repayment History | CIBIL/Experian/Equifax | `P02` (DPDP lawful ground to be validated; CICRA duties assessed separately) | LOS Store (Mumbai) | CICs | Credit-information retention and furnishing per applicable CICRA/RBI requirements; legal basis and expiry to be validated |
| `PDI-08` | Contract & Disbursal | Loan ID, Bank A/C, IFSC, Signed KFS | LMS / Bank API | `P01` (Sec. 6 + RBI DL) | LMS (Mumbai) | Sponsor Bank, PG | PMLA Sec. 12(3) transaction-record period where applicable; use transaction date as trigger and validate record category |
| `PDI-09` | Repayment & e-NACH | EMI Ledger, Mandate ID, Tx Logs | LMS / NPCI | `P01` (Sec. 7 + PMLA) | LMS (Mumbai) | NPCI, Sponsor Bank | PMLA Sec. 12(3) category-specific period: identity records and transaction records have different trigger dates; map exact field-level schedule before implementation |
| `PDI-10` | Collections Audio | Call Audio, Metadata, PTP Notes | Dialer | Servicing (Sec. 7) | Dialer Cloud (Mumbai) | India Telephony | Approved call-recording schedule; extend only for a documented legal hold, dispute or other lawful basis |
| `PDI-11` | Recovery Portal | Masked Phone, Name, Overdue Amt, Address | `SOL-06` Portal | Recovery (Sec. 7 + RBI) | `SOL-06` (Mumbai) | Recovery Agencies (View) | Auto-revoked <=15m on regularization |
| `PDI-12` | Consent Ledger | `consent_id`, Notice Ver, Lang, Timestamp | `SOL-01` / `SOL-02` | Proof (Rule 3 & 8(3)) | `SOL-01` proposed tamper-evident store (Mumbai) | Consent Manager (if used) | one year for the specifically scoped Rule 6(1)(e) / Rule 8(3) data and purposes where DPDP Rules require; longer only where a separate statutory basis is documented |
| `PDI-13` | DSAR / Grievance | `ticket_id`, Type, OVD Proof, SLA Log | `SOL-03` Portal | Rights (Rule 14 / RBI) | `SOL-03` (Mumbai) | None | Proposed internal audit retention period; legal basis, necessity and expiry to be confirmed in the approved schedule |
| `PDI-14` | Sec. 14 Nominee | Nominee Name, Relation, Contact | `SOL-03` Profile | Nomination (Sec. 14) | `SOL-03` (Mumbai) | None | Until replaced or the approved record-class retention period expires; validate nominee record handling and any applicable legal hold |
| `PDI-15` | SIEM Security Logs | `user_id`, Role, IP, Endpoint, Auth Event | All Apps / DMS | Security (Rule 6(1)(e); Rule 8(3) only where its Seventh Schedule purpose applies) | SIEM (Mumbai) | India Managed SOC | one year for the specifically scoped Rule 6(1)(e) / Rule 8(3) data and purposes where DPDP Rules require; longer only where a specific law or documented incident/legal hold requires it |
| `PDI-16` | HR Data *(Phase 2)* | Employee Name, PAN, Payroll | HRMS | Employment (Sec. 7(i)) | HRMS (Mumbai) | India Payroll | Deferred to HR Phase 2 |
