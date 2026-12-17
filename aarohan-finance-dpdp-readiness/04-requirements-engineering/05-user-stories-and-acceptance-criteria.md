# User Stories and Gherkin Acceptance Criteria

**Document ID:** DOC-04-05  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## `US-01` – `US-14` (Linked 1:1 to RTM & UAT)

### `US-01`: Standalone Multilingual Rule 3 Notice (`BR-01`, `FR-01`, `FR-02`)
**As an** applicant (`STK-11`), **I want** a standalone, plain-language Rule 3 notice in my language before entering PII on *Aarohan QuickLoan*, **so that** I understand exact data items, purposes, withdrawal steps, and DPBI rights.  
- **Given** a new loan session, **When** I pick EN/HI/MR/TA and start applying, **Then** the standalone Rule 3 notice renders unbundled from T&Cs/KFS before any PII persists, recording `notice_version_id` and `language_code`.

### `US-02`: Sec. 5(2) Retrospective Notice Campaign (`BR-01`, `FR-03`)
**As a** Privacy Lead (`STK-02`), **I want** to send itemized Rule 3 notices to active pre-May 2027 borrowers, **so that** ongoing servicing complies with Sec. 5(2).  
- **Given** an active pre-May 2027 borrower, **When** the notice batch runs, **Then** SMS/email + in-app banner deliver the Rule 3 notice and log acknowledgement without interrupting EMI servicing.

### `US-03`: Granular Affirmative Consent Capture (`BR-02`, `FR-04`)
**As an** applicant (`STK-11`), **I want** optional marketing/cross-sell toggles unticked and separable from loan underwriting, **so that** declining marketing never hurts my loan application.  
- **Given** the consent screen after Rule 3 notice, **When** it loads, **Then** `P03`/`P04` default OFF, submitting with `P03`/`P04` OFF succeeds `<300 ms`, and an immutable JSON Consent Receipt (`consent_id`) is stored.

### `US-04`: Two-Tap Withdrawal & CM Sync (`BR-02`, `FR-05`, `FR-07`)
**As a** borrower (`STK-11`), **I want** to withdraw optional consents in two taps or via a Rule 4 Consent Manager, **so that** AFL and LSPs stop promotional outreach immediately.  
- **Given** `P03=GRANTED` (or a signed CM webhook), **When** I toggle OFF `P03`, **Then** status flips to `WITHDRAWN`, CRM blocks outreach, LSP webhooks fire `<60s`, while any continued servicing or credit-information furnishing is separately supported by a documented lawful basis (`BRL-04`).

### `US-05`: Pre-Persistence `<18` Gate (`BR-03`, `FR-06`)
**As a** Lending Ops Head (`STK-07`), **I want** `<18` applicants rejected before CRM/LOS write, **so that** AFL never stores minor PII without verifiable parental consent.  
- **Given** DOB `<18 years` at Step 1, **When** submitted, **Then** API returns `HTTP 422` with zero PII persisted (`BRL-14`); Rule 11 PwD guardian cases route to Branch Legal Queue.

### `US-06`: Self-Service Sec. 11 Access Report (`BR-04`, `FR-08`)
**As a** borrower (`STK-11`), **I want** to download my data summary and Processor list from the Rights Portal, **so that** I can exercise Sec. 11 access rights.  
- **Given** an OTP-authenticated borrower, **When** submitting an Access request, **Then** a PDF/JSON summary lists PII categories, active purposes, and exact Processor/LSP identities (`BRL-07`).

### `US-07`: KYC Correction & CKYCR/CICRA Sync (`BR-04`, `FR-10`)
**As a** borrower (`STK-11`), **I want** verified KYC corrections synced across AFL, CKYCR, and credit bureaus, **so that** my records stay accurate.  
- **Given** an Address/PAN correction with OVD upload, **When** Ops approves, **Then** LOS/LMS/CRM update atomically and queue applicable CKYCR and credit-information updates after validation (`BRL-08`).

### `US-08`: Sec. 14 Right to Nominate (`BR-04`, `FR-11`)
**As a** borrower (`STK-11`), **I want** to nominate a trusted individual for data rights upon death/incapacity, **so that** my rights remain protected.  
- **Given** an authenticated borrower profile, **When** adding a nominee with OTP, **Then** the nominee is stored and any activation requires GRO verification of KYC + death/incapacity certificate (`BRL-06`).

### `US-09`: Unified DSAR & Grievance <=30d SLA (`BR-05`, `FR-09`)
**As a** GRO (`STK-08`), **I want** automated Day 15 / Day 25 SLA timers across all DSARs and RBI complaints, **so that** zero tickets breach 30 days.  
- **Given** an open ticket, **When** elapsed time reaches Day 15 and Day 25, **Then** auto-escalation alerts GRO and Compliance Lead before the 30-day ceiling (`BRL-12`).

### `US-10`: Erasure with Category-Based Statutory Retention Hold (`BR-06`, `FR-12`, `FR-13`)
**As a** Compliance Lead (`STK-02`), **I want** erasure requests to delete optional data while retaining only record classes with a verified statutory basis, **so that** the organization can demonstrate purpose-limited retention and lawful erasure decisions.  
- **Given** a loan closed 2 years ago, **When** erasure is requested, **Then** optional telemetry/marketing PII is purged where no other lawful basis applies; each retained record is tied to an approved statutory provision, retention trigger and expiry date in `LEGAL_HOLD_ARCHIVE` (`BRL-09`).

### `US-11`: Automated Scheduled Expiry Purge (`BR-06`, `FR-14`)
**As an** IT Admin (`STK-05`), **I want** daily jobs purging unconverted leads (>180d) and post-PMLA expired files, **so that** stale PII is not kept indefinitely.  
- **Given** leads exceed the approved inactivity threshold and record-class retention periods have expired with no active hold, **When** the dual-control batch executes, **Then** eligible records are anonymized/deleted (`BRL-11`).

### `US-12`: Branch Paperless DLP & >=365d SIEM (`BR-07`, `FR-15`, `FR-17`)
**As a** CISO (`STK-04`), **I want** AES-256 masking, branch direct-to-DMS uploads, and >=365-day immutable logs, **so that** Rule 6 & Rule 8(3) controls are provable.  
- **Given** a branch KYC scan, **When** uploaded via tablet, **Then** local disk saves/email attachments are blocked, UI masks Aadhaar/PAN, and SIEM enforces >=365-day WORM retention (`BRL-16`).

### `US-13`: Dual-Clock 6h & 72h Breach SOAR (`BR-08`, `FR-16`)
**As a** CISO (`STK-04`), **I want** automated CERT-In six-hour timer where reportable, applicable RBI incident timer, and DPBI Rule 7 immediate/72-hour workflow, **so that** statutory breach windows are never missed.  
- **Given** breach confirmation `T0`, **When** incident opens, **Then** SOAR tracks CERT-In six-hour reporting where applicable, RBI reporting per confirmed direction, an internal initial DPBI target, and the Rule 7 72-hour detailed-information deadline (`BRL-13`).

### `US-14`: LSP Gate, Recovery Portal & FREE-AI/SDF Hub (`BR-09`, `BR-10`, `FR-18`–`FR-22`)
**As a** Vendor/Privacy Lead (`STK-10`, `STK-02`), **I want** expired LSPs blocked, recovery auto-revoked, India residency enforced, and DPIA/FREE-AI/DPO registries live, **so that** third-party and SDF risks stay controlled.  
- **Given** an LSP with expired DPA/CIMS ID or an offshore PII call, **When** API executes, **Then** Gateway blocks (`HTTP 403`), recovery auto-revokes <=15m post-closure, and DPIA/FREE-AI/DPO pages remain active (`BRL-15`).
