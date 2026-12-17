-- =============================================================================
-- Aarohan Finance DPDP Readiness | Analytics Workstream (Phase A: Analytics)
-- 01_schema.sql - SQLite 3 schema for the synthetic analytical dataset
-- Snapshot / as-of date used by KPI logic: 2026-12-15
-- Measurement window (onboarding facts): 2026-01-01 to 2026-11-30
--
-- IMPORTANT: All data loaded into these tables is 100% synthetic and fictional.
-- It is not real borrower data and does not represent any real lender's system.
-- =============================================================================

PRAGMA foreign_keys = OFF;

DROP TABLE IF EXISTS fact_incidents;
DROP TABLE IF EXISTS fact_breach_drills;
DROP TABLE IF EXISTS fact_lsp_registry;
DROP TABLE IF EXISTS fact_tickets;
DROP TABLE IF EXISTS fact_retention_records;
DROP TABLE IF EXISTS fact_leads;
DROP TABLE IF EXISTS fact_age_gate_events;
DROP TABLE IF EXISTS fact_consent_withdrawals;
DROP TABLE IF EXISTS fact_consent_events;
DROP TABLE IF EXISTS fact_applications;
DROP TABLE IF EXISTS dim_lsp;
DROP TABLE IF EXISTS dim_purpose;
DROP TABLE IF EXISTS dim_channel;
DROP TABLE IF EXISTS dim_date;

-- -----------------------------------------------------------------------------
-- DIMENSIONS
-- -----------------------------------------------------------------------------
CREATE TABLE dim_date (
    date_key             INTEGER PRIMARY KEY,   -- YYYYMMDD
    full_date            TEXT    NOT NULL,      -- YYYY-MM-DD
    year                 INTEGER NOT NULL,
    quarter              INTEGER NOT NULL,
    month_num            INTEGER NOT NULL,
    month_name           TEXT    NOT NULL,
    day_of_month         INTEGER NOT NULL,
    day_name             TEXT    NOT NULL,
    is_weekend           INTEGER NOT NULL,      -- 1 = Sat/Sun
    is_business_day      INTEGER NOT NULL,      -- 1 = Mon-Fri
    business_day_index   INTEGER,               -- running index of business days (weekends NULL)
    UNIQUE (full_date)
);

CREATE TABLE dim_channel (
    channel_code         TEXT PRIMARY KEY,      -- APP / WEB / BRANCH / LSP_DLA / CONTACT_CENTRE / CONSENT_MANAGER
    channel_name         TEXT NOT NULL,
    channel_group        TEXT NOT NULL
);

CREATE TABLE dim_purpose (
    purpose_code         TEXT PRIMARY KEY,
    purpose_name         TEXT NOT NULL,
    dpdp_reference       TEXT,
    consent_backed_flag  INTEGER NOT NULL,      -- 1 = consent-backed purpose (consent receipts counted)
    optional_flag        INTEGER NOT NULL,
    default_off_flag     INTEGER NOT NULL,
    notes                TEXT
);

CREATE TABLE dim_lsp (
    lsp_id               TEXT PRIMARY KEY,
    lsp_name             TEXT NOT NULL,         -- fictional partner name
    city                 TEXT,
    region               TEXT,
    active_flag          INTEGER NOT NULL,
    onboarded_date       TEXT
);

-- -----------------------------------------------------------------------------
-- FACTS
-- -----------------------------------------------------------------------------

-- Onboarding journeys (adult applicants only; minor attempts never persisted)
CREATE TABLE fact_applications (
    application_id           TEXT PRIMARY KEY,
    borrower_id              TEXT NOT NULL,
    channel                  TEXT NOT NULL REFERENCES dim_channel(channel_code),
    lsp_id                   TEXT NULL REFERENCES dim_lsp(lsp_id),
    application_created_at   TEXT NOT NULL,     -- YYYY-MM-DD HH:MM:SS
    rule3_notice_shown_at    TEXT NULL,
    notice_version_id        TEXT NULL,
    consent_id               TEXT NULL,
    language_code            TEXT,
    decision                 TEXT,              -- APPROVED / REJECTED / IN_PROGRESS
    product                  TEXT
);

-- Consent ledger events (only consent-backed optional purposes P03 / P04 carry GRANT events)
CREATE TABLE fact_consent_events (
    consent_event_id     TEXT PRIMARY KEY,
    application_id       TEXT NOT NULL REFERENCES fact_applications(application_id),
    borrower_id          TEXT NOT NULL,
    purpose_code         TEXT NOT NULL REFERENCES dim_purpose(purpose_code),
    event_type           TEXT NOT NULL,         -- GRANT / WITHDRAW
    event_timestamp      TEXT NOT NULL,
    channel              TEXT NOT NULL REFERENCES dim_channel(channel_code),
    notice_version_id    TEXT NULL,
    consent_id           TEXT NULL,
    lawful_ground        TEXT,
    source_system        TEXT
);

-- Withdrawal propagation detail (CRM suppression + LSP webhook acknowledgement) for KPI-02
CREATE TABLE fact_consent_withdrawals (
    withdrawal_id            TEXT PRIMARY KEY,
    withdrawal_event_id      TEXT NOT NULL REFERENCES fact_consent_events(consent_event_id),
    application_id           TEXT NOT NULL REFERENCES fact_applications(application_id),
    borrower_id              TEXT NOT NULL,
    purpose_code             TEXT NOT NULL REFERENCES dim_purpose(purpose_code),
    channel                  TEXT NOT NULL REFERENCES dim_channel(channel_code),
    withdrawal_timestamp     TEXT NOT NULL,
    crm_suppressed_at        TEXT NULL,
    lsp_webhook_required     INTEGER NOT NULL,  -- 1 = application originated via LSP_DLA channel
    lsp_webhook_ack_at       TEXT NULL          -- NULL when not applicable or still pending
);

-- Anonymised daily aggregates of age-gate checks (PDI-03 pattern: no applicant identifiers)
CREATE TABLE fact_age_gate_events (
    event_date                          TEXT NOT NULL,
    channel                             TEXT NOT NULL REFERENCES dim_channel(channel_code),
    checks_total                        INTEGER NOT NULL,
    adult_passed                        INTEGER NOT NULL,
    minor_rejected                      INTEGER NOT NULL,
    minor_pii_persisted_to_crm_los      INTEGER NOT NULL,
    PRIMARY KEY (event_date, channel)
);

-- CRM leads with 180-day inactivity purge policy (BRL-11)
CREATE TABLE fact_leads (
    lead_id              TEXT PRIMARY KEY,
    channel              TEXT NOT NULL REFERENCES dim_channel(channel_code),
    lsp_id               TEXT NULL REFERENCES dim_lsp(lsp_id),
    created_date         TEXT NOT NULL,
    last_activity_date   TEXT NOT NULL,
    converted_flag       INTEGER NOT NULL,
    consent_status       TEXT,
    purge_due_date       TEXT NULL,             -- last_activity_date + 180 days (unconverted leads)
    purged_date          TEXT NULL,
    purge_outcome        TEXT
);

-- Archived loan record classes with category-based retention configuration
-- NOTE: retention_months values are ILLUSTRATIVE config for the synthetic scenario;
--       exact legal periods remain subject to Legal review (LQ-03) and are not legal advice.
CREATE TABLE fact_retention_records (
    record_id            TEXT PRIMARY KEY,
    loan_id              TEXT NOT NULL,
    borrower_id          TEXT NOT NULL,
    record_class         TEXT NOT NULL,         -- KYC_IDENTITY / CONTRACT_RECORD / TRANSACTION_LOG / CREDIT_BUREAU_LINK / COLLECTION_AUDIO
    trigger_event        TEXT NOT NULL,         -- LOAN_CLOSED / TXN_POSTED
    trigger_date         TEXT NOT NULL,
    retention_months     INTEGER NOT NULL,
    expiry_date          TEXT NOT NULL,
    legal_hold_flag      INTEGER NOT NULL,
    hold_basis           TEXT NULL,
    hold_review_date     TEXT NULL,
    purged_date          TEXT NULL
);

-- DSAR & grievance tickets (15-business-day internal service target; BRL-12)
CREATE TABLE fact_tickets (
    ticket_id            TEXT PRIMARY KEY,
    borrower_id          TEXT NOT NULL,
    channel              TEXT NOT NULL REFERENCES dim_channel(channel_code),
    ticket_type          TEXT NOT NULL,         -- ACCESS / CORRECTION / ERASURE / NOMINATION / GRIEVANCE_DPDP / GRIEVANCE_RBI / SERVICE_REQUEST
    regime               TEXT NOT NULL,         -- DPDP_RULE14 / RB_IOS_2026 / INTERNAL_GRIEVANCE
    opened_at            TEXT NOT NULL,
    closed_at            TEXT NULL,
    status               TEXT NOT NULL          -- CLOSED / OPEN / ESCALATED
);

-- LSP compliance snapshot (BRL-15 gate inputs)
CREATE TABLE fact_lsp_registry (
    lsp_id                               TEXT PRIMARY KEY,
    snapshot_date                        TEXT NOT NULL,
    active_flag                          INTEGER NOT NULL,
    dpa_status                           TEXT NOT NULL,   -- VALID / EXPIRED / MISSING
    dpa_signed_date                      TEXT NULL,
    dpa_expiry_date                      TEXT NULL,
    dla_reporting_evidence               TEXT NOT NULL,   -- VERIFIED / PENDING / MISSING
    published_details_current            TEXT NOT NULL,   -- YES / NO
    published_details_updated_date       TEXT NULL,
    india_storage_attested               TEXT NOT NULL,
    banned_mobile_permissions_requested  INTEGER NOT NULL,
    api_calls_last_30d                   INTEGER,
    notes                                TEXT
);

-- Tabletop breach drills (6h CERT-In where reportable / 72h DPDP detailed info)
CREATE TABLE fact_breach_drills (
    drill_id                                TEXT PRIMARY KEY,
    drill_date                              TEXT NOT NULL,
    scenario                                TEXT NOT NULL,
    cert_in_reportable                      INTEGER NOT NULL,
    detection_to_cert_in_report_hours       REAL,
    detection_to_dpdp_intimation_hours      REAL,
    detection_to_dpdp_detailed_info_hours   REAL,
    cert_in_6h_met                          INTEGER,
    dpdp_72h_met                            INTEGER,
    overall_result                          TEXT,
    notes                                   TEXT
);

-- Supplemental: simulated personal-data breach incidents and notification clocks
CREATE TABLE fact_incidents (
    incident_id                 TEXT PRIMARY KEY,
    detected_at                 TEXT NOT NULL,
    incident_category           TEXT NOT NULL,
    affected_data_principals    INTEGER NOT NULL,
    cert_in_reportable          INTEGER NOT NULL,
    cert_in_reported_at         TEXT NULL,
    dpdp_intimated_at           TEXT NULL,
    dpdp_detailed_info_at       TEXT NULL,
    contained_at                TEXT NULL,
    status                      TEXT NOT NULL,
    notes                       TEXT
);

-- Helpful indexes (optional, created in addition to PKs)
CREATE INDEX idx_app_channel ON fact_applications(channel);
CREATE INDEX idx_app_created ON fact_applications(application_created_at);
CREATE INDEX idx_consent_app ON fact_consent_events(application_id);
CREATE INDEX idx_consent_purpose ON fact_consent_events(purpose_code, event_type);
CREATE INDEX idx_withdraw_event ON fact_consent_withdrawals(withdrawal_event_id);
CREATE INDEX idx_ticket_status ON fact_tickets(status, regime);
CREATE INDEX idx_retention_class ON fact_retention_records(record_class);
CREATE INDEX idx_leads_due ON fact_leads(purge_due_date);
