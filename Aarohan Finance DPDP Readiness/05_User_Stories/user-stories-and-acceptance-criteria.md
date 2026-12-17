# User Stories and Gherkin Acceptance Criteria

**Document ID:** DOC-04-05  
**Version:** 1.0  
**Status:** Baselined (Portfolio Case Study)  

---

## `US-01` – `US-24` (Linked to RTM & UAT; some requirements have multiple tests)

### `US-01`: Standalone Multilingual Rule 3 Notice (`BR-01`, `FR-01`, `FR-02`)
**As an** applicant (`STK-11`), **I want** a standalone, plain-language Rule 3 notice in my language before entering PII on *Aarohan QuickLoan*, **so that** I understand exact data items, purposes, withdrawal steps, and DPBI rights.  
- **Given** a new loan session, **When** I pick EN/HI/MR/TA and start applying, **Then** the standalone Rule 3 notice renders unbundled from T&Cs/KFS before any PII persists, recording `notice_version_id` and `language_code`.

### `US-02`: Sec. 5(2) Retrospective Notice Campaign (`BR-01`, `FR-03`)
**As a** Privacy Lead (`STK-02`), **I want** to send itemized Rule 3 notices to active pre-May 2027 borrowers, **so that** ongoing servicing complies with Sec. 5(2).  
- **Given** an active pre-May 2027 borrower, **When** the notice batch runs, **Then** SMS/email + in-app banner deliver the Rule 3 notice and log acknowledgement without interrupting EMI servicing.

### `US-03`: Granular Affirmative Consent Capture (`BR-02`, `FR-04`)
**As an** applicant (`STK-11`), **I want** optional marketing/cross-sell toggles unticked and separable from loan underwriting, **so that** declining marketing never hurts my loan application.  
- **Given** the consent screen after Rule 3 notice, **When** it loads, **Then** `P03`/`P04` default OFF, submitting with both OFF succeeds `<300 ms`, and the system records a non-consent state without fabricating a consent receipt; a consent receipt is created only for a purpose where consent is the approved ground and the Data Principal affirmatively opts in. Where the RBI NBFC Responsible Business Conduct Second Amendment Directions apply (effective 1 January 2027), the journey must also avoid dark patterns and compulsory bundling and must capture explicit consent for applicable add-on sales.

### `US-04`: Two-Tap Withdrawal & CM Sync (`BR-02`, `FR-05`, `FR-07`)
**As a** borrower (`STK-11`), **I want** to withdraw optional consents in two taps or via a Rule 4 Consent Manager, **so that** AFL and LSPs stop promotional outreach immediately.  
- **Given** `P03=GRANTED` (or a signed CM webhook), **When** I toggle OFF `P03`, **Then** status flips to `WITHDRAWN`, CRM blocks outreach, LSP webhooks fire `<60s`, while any continued servicing or credit-information furnishing is separately supported by a documented lawful basis (`BRL-04`).

### `US-05`: Adult-Only Product Eligibility Gate (`BR-03`, `FR-06`)
**As a** Lending Ops Head (`STK-07`), **I want** `<18` applicants rejected before CRM/LOS write, **so that** the adult-only lending product rule is consistently enforced; this is a product eligibility decision, not a claim that DPDP prohibits all processing of children's data.  
- **Given** DOB indicates age below 18 and the adult-only product rule applies, **When** submitted, **Then** API returns `HTTP 422` before the loan application record is created; any separately approved child-data processing must be assessed under Section 9 and applicable Rules, not inferred from this product gate. Where personal data of a person with disability with a lawful guardian is processed, the Rule 11 guardian-verification path routes to the Branch Legal Queue.

### `US-06`: Self-Service Sec. 11 Access Report (`BR-04`, `FR-08`)
**As a** borrower (`STK-11`), **I want** to download my data summary and Processor list from the Rights Portal, **so that** I can exercise Sec. 11 access rights.  
- **Given** an OTP-authenticated borrower, **When** submitting an Access request, **Then** a PDF/JSON summary lists PII categories, active purposes, and exact Processor/LSP identities (`BRL-07`).

### `US-07`: KYC Correction & CKYCR / Credit Information Company reporting (`BR-04`, `FR-10`)
**As a** borrower (`STK-11`), **I want** verified KYC corrections synced across AFL, CKYCR, and credit bureaus, **so that** my records stay accurate.  
- **Given** an Address/PAN correction with OVD upload, **When** Ops approves, **Then** LOS/LMS/CRM update atomically and queue applicable CKYCR and credit-information updates after validation (`BRL-08`).

### `US-08`: Sec. 14 Right to Nominate (`BR-04`, `FR-11`)
**As a** borrower (`STK-11`), **I want** to nominate a trusted individual for data rights upon death/incapacity, **so that** my rights remain protected.  
- **Given** an authenticated borrower profile, **When** adding a nominee with OTP, **Then** the nominee is stored and any activation requires GRO verification of KYC + death/incapacity certificate (`BRL-06`).

### `US-09`: Unified DSAR & Grievance Workflow (`BR-05`, `FR-09`)
**As a** GRO (`STK-08`), **I want** internal service-target alerts and regime-specific statutory/escalation clocks, **so that** cases are prioritised without misrepresenting an Ombudsman approach threshold as a universal resolution SLA.  
- **Given** an open ticket, **When** the internal 15-business-day target approaches or applicable DPDP/RB-IOS deadlines are reached, **Then** the system alerts the GRO using the correct clock and records the applicable regime/coverage decision (`BRL-12`).

### `US-10`: Erasure with Category-Based Statutory Retention Hold (`BR-06`, `FR-12`, `FR-13`)
**As a** Compliance Lead (`STK-02`), **I want** erasure requests to delete optional data while retaining only record classes with a verified statutory basis, **so that** the organization can demonstrate purpose-limited retention and lawful erasure decisions.  
- **Given** a loan closed 2 years ago, **When** erasure is requested, **Then** optional telemetry/marketing PII is purged where no other lawful basis applies; each retained record is tied to an approved statutory provision, retention trigger and expiry date in `LEGAL_HOLD_ARCHIVE` (`BRL-09`).

### `US-11`: Automated Scheduled Expiry Purge (`BR-06`, `FR-14`)
**As an** IT Admin (`STK-05`), **I want** daily jobs purging unconverted leads (>180d) and post-PMLA expired files, **so that** stale PII is not kept indefinitely.  
- **Given** leads exceed the approved inactivity threshold and record-class retention periods have expired with no active hold, **When** the dual-control batch executes, **Then** eligible records are anonymized/deleted (`BRL-11`).

### `US-12`: Branch Paperless DLP & Purpose-Specific Log Retention (`BR-07`, `FR-15`, `FR-17`)
**As a** CISO (`STK-04`), **I want** field-appropriate masking, branch direct-to-DMS uploads and separately classified log-retention policies, **so that** security controls and retention decisions are evidenced.  
- **Given** a branch KYC scan and representative security/processing logs, **When** the scan is uploaded and retention policies are evaluated, **Then** local disk saves/email attachments are blocked, Aadhaar/PAN use their own masking conventions, Rule 6(1)(e) and Rule 8(3) scopes are separately mapped, and WORM remains an identified design control rather than a statutory format (`BRL-16`).

### `US-13`: Dual-Clock 6h & 72h Breach SOAR (`BR-08`, `FR-16`)
**As a** CISO (`STK-04`), **I want** DPDP notification without delay and detailed-information deadline tracking, CERT-In six-hour timer where reportable, and separately validated RBI incident timer, **so that** statutory breach windows are never missed.  
- **Given** awareness of a personal data breach, **When** the incident is recorded, **Then** the workflow initiates DPDP notifications without delay and tracks the 72-hour detailed-information deadline; CERT-In and RBI clocks run only where the relevant incident/entity falls within the applicable requirements (`BRL-13`).

### `US-14`: LSP DPA & DLA Reporting Evidence Gate (`BR-09`, `FR-18`)
**As a** Vendor Risk Lead (`STK-10`), **I want** LSP onboarding to require a valid DPA and evidence that the RE has completed applicable DLA reporting, **so that** third-party onboarding is controlled without implying RBI registration or endorsement.  
- **Given** an LSP with an expired DPA or missing RE reporting evidence, **When** it attempts an API call, **Then** the gateway blocks the call and records the failed control; CIMS reporting is described as an RE-submitted reporting record, not an RBI-issued registration.

### `US-15`: Recovery Portal Access Revocation (`BR-09`, `FR-19`)
**As a** Recovery Operations Lead (`STK-07`), **I want** agency portal access restricted by role and revoked after loan regularisation or closure, **so that** recovery data access remains time-bound and auditable.  
- **Given** an agency user with access to an overdue account, **When** the loan is regularised or closed, **Then** the account-level access is revoked within the proposed 15-minute internal target and the event is logged.

### `US-16`: Conditional SDF Governance Readiness (`BR-10`, `FR-21`)
**As a** Privacy Lead (`STK-02`), **I want** reusable DPIA and model-governance evidence, **so that** the organisation can activate additional SDF controls if formally notified.
- **Given** AFL is not currently assumed to be an SDF, **When** the governance hub is configured, **Then** reusable templates are available but SDF-only statutory duties remain inactive unless AFL is formally notified and applicability is confirmed.

### `US-17`: Rule 9 Public Privacy / Data Processing Contact (`BR-10`, `FR-22`)
**As a** Data Principal (`STK-11`), **I want** a clear public contact route for privacy questions, **so that** I know whom to approach about my personal data.
- **Given** the public website and Aarohan QuickLoan are available, **When** I open the privacy/contact page, **Then** the business contact information identifies the DPO where applicable or another designated person able to answer Data Principal questions; any internal service target, LSP list and Board-complaint route are clearly distinguished from statutory contact wording.

### `US-18`: Accessible Notices and Rights Journeys (`BR-01`, `BR-10`, `NFR-08`)
**As an** applicant or borrower (`STK-11`), **I want** notice and rights journeys to be accessible and readable, **so that** I can understand notices and exercise rights using supported assistive technologies.
- **Given** the notice and Rights Portal are available in supported languages, **When** I navigate using keyboard and assistive-technology checks, **Then** the journeys meet the portfolio target of WCAG 2.1 Level AA and render supported scripts correctly.

### `US-19`: Product-Specific Sale Consent & Key Disclosures (`BR-11`, `FR-23`)
**As a** borrower (`STK-11`), **I want** each own or third-party financial product/service presented with clear key disclosures and a separate affirmative choice, **so that** I can make an informed product-specific decision.
- **Given** an in-scope product-sale journey, **When** a product or add-on is presented, **Then** its key features, charges, interest rate, risks, financial commitment, lock-in and exit terms are visible before consent; each product has a dedicated choice defaulting to `No`; the user must go through applicable terms before consent; and sale-consent records are retained until one year after the relevant agreement ceases.

### `US-20`: Promotional Opt-In & Simple Unsubscribe (`BR-11`, `FR-24`)
**As a** borrower (`STK-11`), **I want** promotional messages only after a separate explicit opt-in and a simple unsubscribe route, **so that** product marketing remains under my control.
- **Given** a customer has not opted in or has unsubscribed, **When** an own/third-party promotional alert is queued, **Then** the communication is suppressed across AFL and relevant agents/channels; only a recorded, active promotional opt-in permits sending.

### `US-21`: Dark-Pattern and Compulsory-Bundling Safeguards (`BR-11`, `FR-25`)
**As a** borrower (`STK-11`), **I want** product journeys free from deceptive interface patterns and prohibited compulsory bundling, **so that** my choice is not manipulated.
- **Given** an in-scope NBFC or DSA/DMA sales interface, **When** the journey is tested for preselected add-ons, false urgency, basket sneaking, confirm shaming, forced action or other relevant dark patterns, **Then** prohibited patterns are absent and periodic user-test/internal-audit evidence exists; third-party products are not compulsorily bundled with AFL's own product except where the Direction permits; and loan-funded purchase of a product requires explicit customer consent.

### `US-22`: DSA/DMA Engagement & Agent Conduct (`BR-11`, `FR-26`)
**As a** Vendor Risk Lead (`STK-10`), **I want** sales/marketing agents and their sub-agents governed by due diligence, training, a public empanelment list and a code of conduct, **so that** outsourced selling remains accountable and customer information is protected.
- **Given** an LSP/DSA/DMA performs sales or marketing functions, **When** the engagement and ongoing conduct are reviewed, **Then** the agent is classified by actual function; required pre/post-engagement checks, qualifications, training, undertakings, audit and public disclosures exist; website-list changes are updated within seven calendar days; agent identity is distinguishable where required; and communications, visit permissions, DND, non-coercion and customer confidentiality controls are evidenced.

### `US-23`: Product Suitability & Secure Sale Documentation (`BR-11`, `FR-27`)
**As a** Product Compliance Lead (`STK-02`), **I want** customer suitability/appropriateness assessed and product documents securely provided, **so that** the sale is suitable and the customer receives clear evidence.
- **Given** a product is not determined suitable for all customers under approved policy, **When** it is offered to an individual, **Then** suitability is assessed against product complexity, risk-return, time horizon and fees against customer age, income, financial literacy and risk tolerance; the customer receives a product-specific application acknowledgement/contact and signed terms securely in a language understood by them (and prescribed formats where applicable).

### `US-24`: Post-Sale Feedback & Mis-Selling Redress (`BR-11`, `FR-28`)
**As a** Customer Experience Lead (`STK-08`), **I want** post-sale feedback and a defined mis-selling complaint/remedy workflow, **so that** customers can report unsuitable, misleading or unauthorised sales and receive appropriate redress.
- **Given** a product sale or a mis-selling complaint, **When** the post-sale control operates, **Then** feedback is sought within 30 days and summarised in a half-yearly review; complaints are accepted within the applicable sectoral timeline or, where none is specified, within 30 days of receiving signed terms; established mis-selling triggers refund of the full amount paid, sale cancellation where applicable and compensation for resulting loss under the approved policy.

**Scope condition for `US-19`–`US-24`:** execute as mandatory Chapter IIIA controls only after Compliance confirms the entity and activity fall within the Direction's applicability criteria. The fictional case does not establish AFL's legal classification or actual product/agent arrangements.
