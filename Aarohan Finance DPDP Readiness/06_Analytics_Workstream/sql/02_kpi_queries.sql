-- =============================================================================
-- Aarohan Finance DPDP Readiness | Analytics Workstream (Phase A: Analytics)
-- 02_kpi_queries.sql - KPI calculations & supporting analysis queries
-- Engine: SQLite 3 (date/time functions are SQLite-flavoured)
-- Snapshot / as-of date: 2026-12-15  |  Measurement window: 2026-01-01 to 2026-11-30
--
-- Query index (each block starts with "-- @query: <name>"):
--   kpi_summary                         : KPI-01 to KPI-06 headline scorecard
--   kpi_01_by_channel / _gap_reasons    : Rule 3 notice & consent receipt coverage
--   kpi_02_overall / _by_purpose / _latency_buckets : withdrawal propagation latency
--   kpi_03_overall / _by_regime / _by_type / _open_backlog : DSAR & grievance SLA
--   kpi_04_overall / _by_record_class   : statutory retention & lead purge integrity
--   kpi_05_overall / _by_channel        : age-gate effectiveness
--   kpi_06_lsp_gate / _lsp_detail / _drills : LSP gate & breach drill readiness
--   supplemental_*                      : opt-in rates, trends, backlog aging, incidents
--
-- All data is synthetic / fictional and every number is a simulated KPI result,
-- NOT evidence of a real lender's compliance or performance.
-- =============================================================================

-- @query: kpi_summary
WITH
kpi01 AS (
    SELECT COUNT(*) AS total_applications,
           SUM(CASE WHEN consent_id IS NOT NULL AND TRIM(consent_id) <> ''
                     AND notice_version_id IS NOT NULL AND TRIM(notice_version_id) <> ''
                     AND rule3_notice_shown_at IS NOT NULL
                     AND rule3_notice_shown_at <= application_created_at
                    THEN 1 ELSE 0 END) AS compliant_applications
    FROM fact_applications
),
kpi02 AS (
    SELECT COUNT(*) AS total_withdrawals,
           SUM(CASE WHEN crm_suppressed_at IS NOT NULL
                     AND crm_suppressed_at <= datetime(withdrawal_timestamp, '+60 seconds')
                     AND (lsp_webhook_required = 0
                          OR (lsp_webhook_ack_at IS NOT NULL
                              AND lsp_webhook_ack_at <= datetime(withdrawal_timestamp, '+60 seconds')))
                    THEN 1 ELSE 0 END) AS met_withdrawals
    FROM fact_consent_withdrawals
),
kpi03 AS (
    SELECT COUNT(*) AS closed_tickets,
           SUM(CASE WHEN cd.business_day_index - od.business_day_index <= 15 THEN 1 ELSE 0 END) AS met_tickets
    FROM fact_tickets t
    JOIN dim_date od ON od.full_date = date(t.opened_at)
    JOIN dim_date cd ON cd.full_date = date(t.closed_at)
    WHERE t.closed_at IS NOT NULL
),
kpi04 AS (
    SELECT COUNT(*) AS premature_deletions
    FROM fact_retention_records
    WHERE purged_date IS NOT NULL
      AND (purged_date < expiry_date OR legal_hold_flag = 1)
),
kpi05 AS (
    SELECT COALESCE(SUM(minor_pii_persisted_to_crm_los), 0) AS minor_pii_rows
    FROM fact_age_gate_events
),
kpi06 AS (
    SELECT SUM(CASE WHEN active_flag = 1 THEN 1 ELSE 0 END) AS active_lsps,
           SUM(CASE WHEN active_flag = 1
                     AND dpa_status = 'VALID'
                     AND dla_reporting_evidence = 'VERIFIED'
                     AND published_details_current = 'YES' THEN 1 ELSE 0 END) AS passing_lsps
    FROM fact_lsp_registry
),
kpi06_drills AS (
    SELECT COUNT(*) AS drills_total,
           SUM(CASE WHEN overall_result = 'PASS' AND cert_in_6h_met = 1 AND dpdp_72h_met = 1 THEN 1 ELSE 0 END) AS drills_pass
    FROM fact_breach_drills
)
SELECT 'KPI-01' AS kpi_id,
       'Rule 3 Notice & Consent Receipt Coverage' AS kpi_name,
       'Percent of onboarding flows with valid consent_id & notice_version_id shown before PII persistence' AS metric_definition,
       ROUND(100.0 * k.compliant_applications / k.total_applications, 2) AS metric_value,
       '%' AS unit,
       100.0 AS target_value,
       CASE WHEN 100.0 * k.compliant_applications / k.total_applications >= 100.0 THEN 'MET' ELSE 'NOT MET' END AS status,
       'BR-01, BR-02' AS linked_br,
       'STK-02' AS owner_role
FROM kpi01 k
UNION ALL
SELECT 'KPI-02',
       'Opt-Out Propagation Latency',
       'Percent of withdrawals propagated to CRM and LSP webhook acknowledgement within 60 seconds',
       ROUND(100.0 * k.met_withdrawals / k.total_withdrawals, 2),
       '%',
       99.0,
       CASE WHEN 100.0 * k.met_withdrawals / k.total_withdrawals >= 99.0 THEN 'MET' ELSE 'NOT MET' END,
       'BR-02',
       'STK-05'
FROM kpi02 k
UNION ALL
SELECT 'KPI-03',
       'DSAR & Grievance SLA Adherence',
       'Percent of closed tickets resolved within the 15-business-day internal service target',
       ROUND(100.0 * k.met_tickets / k.closed_tickets, 2),
       '%',
       90.0,
       CASE WHEN 100.0 * k.met_tickets / k.closed_tickets >= 90.0 THEN 'MET' ELSE 'NOT MET' END,
       'BR-04, BR-05',
       'STK-08'
FROM kpi03 k
UNION ALL
SELECT 'KPI-04',
       'Statutory Retention Integrity',
       'Premature statutory / legal-hold deletions (count) - target zero',
       k.premature_deletions,
       'records',
       0,
       CASE WHEN k.premature_deletions = 0 THEN 'MET' ELSE 'NOT MET' END,
       'BR-06',
       'STK-03'
FROM kpi04 k
UNION ALL
SELECT 'KPI-05',
       'Adult-Only Eligibility Gate Effectiveness',
       'Minor PII records persisted to CRM/LOS (count) - target zero',
       k.minor_pii_rows,
       'records',
       0,
       CASE WHEN k.minor_pii_rows = 0 THEN 'MET' ELSE 'NOT MET' END,
       'BR-03',
       'STK-07'
FROM kpi05 k
UNION ALL
SELECT 'KPI-06',
       'LSP Gate & Breach Drill Readiness',
       'Percent of active LSPs passing DPA / DLA evidence / published-details gate (drills: '
         || (SELECT drills_pass || '/' || drills_total || ' PASS' FROM kpi06_drills) || ')',
       ROUND(100.0 * l.passing_lsps / l.active_lsps, 2),
       '%',
       100.0,
       CASE WHEN 100.0 * l.passing_lsps / l.active_lsps >= 100.0
             AND (SELECT drills_pass FROM kpi06_drills) = (SELECT drills_total FROM kpi06_drills)
            THEN 'MET' ELSE 'NOT MET' END,
       'BR-08, BR-09',
       'STK-04, STK-10'
FROM kpi06 l;

-- @query: kpi_01_by_channel
SELECT a.channel,
       c.channel_name,
       COUNT(*) AS applications,
       SUM(CASE WHEN a.consent_id IS NOT NULL AND TRIM(a.consent_id) <> ''
                 AND a.notice_version_id IS NOT NULL AND TRIM(a.notice_version_id) <> ''
                 AND a.rule3_notice_shown_at IS NOT NULL
                 AND a.rule3_notice_shown_at <= a.application_created_at
                THEN 1 ELSE 0 END) AS compliant_applications,
       ROUND(100.0 * SUM(CASE WHEN a.consent_id IS NOT NULL AND TRIM(a.consent_id) <> ''
                 AND a.notice_version_id IS NOT NULL AND TRIM(a.notice_version_id) <> ''
                 AND a.rule3_notice_shown_at IS NOT NULL
                 AND a.rule3_notice_shown_at <= a.application_created_at
                THEN 1 ELSE 0 END) / COUNT(*), 2) AS coverage_pct
FROM fact_applications a
JOIN dim_channel c ON c.channel_code = a.channel
GROUP BY a.channel, c.channel_name
ORDER BY coverage_pct;

-- @query: kpi_01_gap_reasons
SELECT COUNT(*) AS total_applications,
       SUM(CASE WHEN consent_id IS NULL OR TRIM(consent_id) = '' THEN 1 ELSE 0 END) AS missing_consent_id,
       SUM(CASE WHEN notice_version_id IS NULL OR TRIM(notice_version_id) = '' THEN 1 ELSE 0 END) AS missing_notice_version,
       SUM(CASE WHEN rule3_notice_shown_at IS NULL THEN 1 ELSE 0 END) AS notice_not_shown,
       SUM(CASE WHEN rule3_notice_shown_at IS NOT NULL
                 AND rule3_notice_shown_at > application_created_at THEN 1 ELSE 0 END) AS notice_after_persistence
FROM fact_applications;

-- @query: kpi_02_overall
WITH calc AS (
    SELECT w.*,
           CASE WHEN w.crm_suppressed_at IS NOT NULL
                 AND (w.lsp_webhook_required = 0 OR w.lsp_webhook_ack_at IS NOT NULL)
                THEN 86400.0 * (
                    julianday(CASE WHEN w.lsp_webhook_required = 1
                                   THEN MAX(w.crm_suppressed_at, w.lsp_webhook_ack_at)
                                   ELSE w.crm_suppressed_at END)
                    - julianday(w.withdrawal_timestamp)
                )
                ELSE NULL END AS latency_seconds,
           CASE WHEN w.crm_suppressed_at IS NOT NULL
                 AND w.crm_suppressed_at <= datetime(w.withdrawal_timestamp, '+60 seconds')
                 AND (w.lsp_webhook_required = 0
                      OR (w.lsp_webhook_ack_at IS NOT NULL
                          AND w.lsp_webhook_ack_at <= datetime(w.withdrawal_timestamp, '+60 seconds')))
                THEN 1 ELSE 0 END AS sla_60s_met
    FROM fact_consent_withdrawals w
)
SELECT COUNT(*) AS total_withdrawals,
       SUM(sla_60s_met) AS sla_met_count,
       SUM(CASE WHEN sla_60s_met = 0 THEN 1 ELSE 0 END) AS breach_count,
       SUM(CASE WHEN lsp_webhook_required = 1 AND lsp_webhook_ack_at IS NULL THEN 1 ELSE 0 END) AS pending_lsp_ack,
       ROUND(100.0 * SUM(sla_60s_met) / COUNT(*), 2) AS sla_met_pct,
       99.0 AS target_pct,
       CASE WHEN 100.0 * SUM(sla_60s_met) / COUNT(*) >= 99.0 THEN 'MET' ELSE 'NOT MET' END AS status,
       ROUND(AVG(latency_seconds), 1) AS avg_latency_seconds,
       ROUND(MAX(latency_seconds), 1) AS max_latency_seconds
FROM calc;

-- @query: kpi_02_by_purpose
WITH calc AS (
    SELECT w.*,
           CASE WHEN w.crm_suppressed_at IS NOT NULL
                 AND (w.lsp_webhook_required = 0 OR w.lsp_webhook_ack_at IS NOT NULL)
                THEN 86400.0 * (
                    julianday(CASE WHEN w.lsp_webhook_required = 1
                                   THEN MAX(w.crm_suppressed_at, w.lsp_webhook_ack_at)
                                   ELSE w.crm_suppressed_at END)
                    - julianday(w.withdrawal_timestamp)
                )
                ELSE NULL END AS latency_seconds,
           CASE WHEN w.crm_suppressed_at IS NOT NULL
                 AND w.crm_suppressed_at <= datetime(w.withdrawal_timestamp, '+60 seconds')
                 AND (w.lsp_webhook_required = 0
                      OR (w.lsp_webhook_ack_at IS NOT NULL
                          AND w.lsp_webhook_ack_at <= datetime(w.withdrawal_timestamp, '+60 seconds')))
                THEN 1 ELSE 0 END AS sla_60s_met
    FROM fact_consent_withdrawals w
)
SELECT purpose_code,
       COUNT(*) AS withdrawals,
       SUM(sla_60s_met) AS sla_met_count,
       ROUND(100.0 * SUM(sla_60s_met) / COUNT(*), 2) AS sla_met_pct,
       ROUND(AVG(latency_seconds), 1) AS avg_latency_seconds,
       ROUND(MAX(latency_seconds), 1) AS max_latency_seconds,
       SUM(CASE WHEN sla_60s_met = 0 THEN 1 ELSE 0 END) AS breaches
FROM calc
GROUP BY purpose_code
ORDER BY purpose_code;

-- @query: kpi_02_latency_buckets
WITH calc AS (
    SELECT w.*,
           CASE WHEN w.crm_suppressed_at IS NOT NULL
                 AND (w.lsp_webhook_required = 0 OR w.lsp_webhook_ack_at IS NOT NULL)
                THEN 86400.0 * (
                    julianday(CASE WHEN w.lsp_webhook_required = 1
                                   THEN MAX(w.crm_suppressed_at, w.lsp_webhook_ack_at)
                                   ELSE w.crm_suppressed_at END)
                    - julianday(w.withdrawal_timestamp)
                )
                ELSE NULL END AS latency_seconds
    FROM fact_consent_withdrawals w
),
bucketed AS (
    SELECT CASE WHEN latency_seconds IS NULL THEN 4
                WHEN latency_seconds <= 10 THEN 1
                WHEN latency_seconds <= 30 THEN 2
                WHEN latency_seconds <= 60 THEN 3
                ELSE 5 END AS bucket_order,
           CASE WHEN latency_seconds IS NULL THEN 'Pending / no acknowledgement'
                WHEN latency_seconds <= 10 THEN '<= 10 sec'
                WHEN latency_seconds <= 30 THEN '11-30 sec'
                WHEN latency_seconds <= 60 THEN '31-60 sec'
                ELSE '> 60 sec' END AS latency_bucket
    FROM calc
)
SELECT latency_bucket, COUNT(*) AS withdrawals
FROM bucketed
GROUP BY bucket_order, latency_bucket
ORDER BY bucket_order;

-- @query: kpi_03_overall
WITH calc AS (
    SELECT t.ticket_id,
           t.regime,
           t.ticket_type,
           cd.business_day_index - od.business_day_index AS business_days_to_close,
           CASE WHEN cd.business_day_index - od.business_day_index <= 15 THEN 1 ELSE 0 END AS within_15bd
    FROM fact_tickets t
    JOIN dim_date od ON od.full_date = date(t.opened_at)
    JOIN dim_date cd ON cd.full_date = date(t.closed_at)
    WHERE t.closed_at IS NOT NULL
)
SELECT COUNT(*) AS closed_tickets,
       SUM(within_15bd) AS met_count,
       SUM(CASE WHEN within_15bd = 0 THEN 1 ELSE 0 END) AS missed_count,
       ROUND(100.0 * SUM(within_15bd) / COUNT(*), 2) AS adherence_pct,
       90.0 AS target_pct,
       CASE WHEN 100.0 * SUM(within_15bd) / COUNT(*) >= 90.0 THEN 'MET' ELSE 'NOT MET' END AS status,
       ROUND(AVG(business_days_to_close), 1) AS avg_business_days,
       MAX(business_days_to_close) AS max_business_days
FROM calc;

-- @query: kpi_03_by_regime
WITH calc AS (
    SELECT t.regime,
           cd.business_day_index - od.business_day_index AS bd_to_close,
           CASE WHEN cd.business_day_index - od.business_day_index <= 15 THEN 1 ELSE 0 END AS within_15bd
    FROM fact_tickets t
    JOIN dim_date od ON od.full_date = date(t.opened_at)
    JOIN dim_date cd ON cd.full_date = date(t.closed_at)
    WHERE t.closed_at IS NOT NULL
)
SELECT regime,
       COUNT(*) AS closed_tickets,
       SUM(within_15bd) AS met_count,
       ROUND(100.0 * SUM(within_15bd) / COUNT(*), 2) AS adherence_pct,
       ROUND(AVG(bd_to_close), 1) AS avg_business_days
FROM calc
GROUP BY regime
ORDER BY adherence_pct;

-- @query: kpi_03_by_type
WITH calc AS (
    SELECT t.ticket_type,
           t.regime,
           cd.business_day_index - od.business_day_index AS bd_to_close,
           CASE WHEN cd.business_day_index - od.business_day_index <= 15 THEN 1 ELSE 0 END AS within_15bd
    FROM fact_tickets t
    JOIN dim_date od ON od.full_date = date(t.opened_at)
    JOIN dim_date cd ON cd.full_date = date(t.closed_at)
    WHERE t.closed_at IS NOT NULL
)
SELECT ticket_type,
       regime,
       COUNT(*) AS closed_tickets,
       SUM(within_15bd) AS met_count,
       ROUND(100.0 * SUM(within_15bd) / COUNT(*), 2) AS adherence_pct,
       ROUND(AVG(bd_to_close), 1) AS avg_business_days
FROM calc
GROUP BY ticket_type, regime
ORDER BY adherence_pct, ticket_type;

-- @query: kpi_03_open_backlog
WITH asof AS (
    SELECT business_day_index AS asof_bd
    FROM dim_date
    WHERE full_date = '2026-12-15'
)
SELECT t.status,
       COUNT(*) AS tickets,
       SUM(CASE WHEN a.asof_bd - od.business_day_index > 15 THEN 1 ELSE 0 END) AS over_15_business_days,
       SUM(CASE WHEN a.asof_bd - od.business_day_index <= 15 THEN 1 ELSE 0 END) AS within_15_business_days,
       ROUND(AVG(a.asof_bd - od.business_day_index), 1) AS avg_elapsed_business_days,
       MAX(a.asof_bd - od.business_day_index) AS max_elapsed_business_days
FROM fact_tickets t
JOIN dim_date od ON od.full_date = date(t.opened_at)
CROSS JOIN asof a
WHERE t.closed_at IS NULL
GROUP BY t.status
ORDER BY t.status;

-- @query: supplemental_ticket_aging
WITH asof AS (
    SELECT business_day_index AS asof_bd FROM dim_date WHERE full_date = '2026-12-15'
),
open_t AS (
    SELECT t.ticket_id,
           t.status,
           a.asof_bd - od.business_day_index AS elapsed_bd
    FROM fact_tickets t
    JOIN dim_date od ON od.full_date = date(t.opened_at)
    CROSS JOIN asof a
    WHERE t.closed_at IS NULL
),
bucketed AS (
    SELECT CASE WHEN elapsed_bd <= 5 THEN '0-5 bd'
                WHEN elapsed_bd <= 10 THEN '6-10 bd'
                WHEN elapsed_bd <= 15 THEN '11-15 bd'
                WHEN elapsed_bd <= 25 THEN '16-25 bd'
                ELSE '> 25 bd' END AS aging_bucket,
           CASE WHEN elapsed_bd <= 5 THEN 1
                WHEN elapsed_bd <= 10 THEN 2
                WHEN elapsed_bd <= 15 THEN 3
                WHEN elapsed_bd <= 25 THEN 4
                ELSE 5 END AS bucket_order,
           status
    FROM open_t
)
SELECT aging_bucket,
       COUNT(*) AS open_tickets,
       SUM(CASE WHEN status = 'ESCALATED' THEN 1 ELSE 0 END) AS escalated
FROM bucketed
GROUP BY bucket_order, aging_bucket
ORDER BY bucket_order;

-- @query: kpi_04_overall
WITH snap AS (SELECT '2026-12-15' AS d),
rec AS (
    SELECT r.*,
           CASE WHEN r.legal_hold_flag = 0 AND r.expiry_date <= (SELECT d FROM snap) THEN 1 ELSE 0 END AS due_nonhold,
           CASE WHEN r.purged_date IS NOT NULL
                 AND (r.purged_date < r.expiry_date OR r.legal_hold_flag = 1) THEN 1 ELSE 0 END AS premature_flag,
           CASE WHEN r.legal_hold_flag = 0 AND r.expiry_date <= (SELECT d FROM snap)
                 AND r.purged_date IS NOT NULL AND r.purged_date >= r.expiry_date
                 AND julianday(r.purged_date) - julianday(r.expiry_date) <= 30 THEN 1 ELSE 0 END AS timely_purged_flag,
           CASE WHEN r.legal_hold_flag = 0 AND r.expiry_date <= (SELECT d FROM snap)
                 AND r.purged_date IS NULL THEN 1 ELSE 0 END AS overdue_not_purged_flag
    FROM fact_retention_records r
),
lead_calc AS (
    SELECT l.*,
           CASE WHEN l.converted_flag = 0 AND l.purge_due_date <= (SELECT d FROM snap) THEN 1 ELSE 0 END AS due_lead,
           CASE WHEN l.purged_date IS NOT NULL AND l.purged_date < l.purge_due_date THEN 1 ELSE 0 END AS premature_lead_purge,
           CASE WHEN l.converted_flag = 0 AND l.purge_due_date <= (SELECT d FROM snap)
                 AND l.purged_date IS NOT NULL AND l.purged_date >= l.purge_due_date
                 AND julianday(l.purged_date) - julianday(l.purge_due_date) <= 30 THEN 1 ELSE 0 END AS timely_purged_lead
    FROM fact_leads l
)
SELECT (SELECT COUNT(*) FROM rec WHERE premature_flag = 1) AS premature_deletions,
       (SELECT SUM(due_nonhold) FROM rec) AS expired_nonhold_due,
       (SELECT SUM(timely_purged_flag) FROM rec) AS timely_purged,
       (SELECT ROUND(100.0 * SUM(timely_purged_flag) / NULLIF(SUM(due_nonhold), 0), 2) FROM rec) AS timely_purge_pct,
       (SELECT SUM(overdue_not_purged_flag) FROM rec) AS overdue_not_purged,
       (SELECT SUM(legal_hold_flag) FROM rec) AS legal_hold_records,
       (SELECT COUNT(*) FROM rec WHERE legal_hold_flag = 1 AND purged_date IS NOT NULL) AS legal_hold_records_purged,
       (SELECT SUM(due_lead) FROM lead_calc) AS leads_due_for_purge,
       (SELECT SUM(timely_purged_lead) FROM lead_calc) AS leads_purged_on_time,
       (SELECT ROUND(100.0 * SUM(timely_purged_lead) / NULLIF(SUM(due_lead), 0), 2) FROM lead_calc) AS lead_purge_pct,
       (SELECT COUNT(*) FROM lead_calc WHERE due_lead = 1 AND purged_date IS NULL) AS leads_overdue_not_purged,
       (SELECT SUM(premature_lead_purge) FROM lead_calc) AS premature_lead_purges;

-- @query: kpi_04_by_record_class
WITH snap AS (SELECT '2026-12-15' AS d),
rec AS (
    SELECT r.*,
           CASE WHEN r.legal_hold_flag = 0 AND r.expiry_date <= (SELECT d FROM snap) THEN 1 ELSE 0 END AS due_nonhold,
           CASE WHEN r.purged_date IS NOT NULL
                 AND (r.purged_date < r.expiry_date OR r.legal_hold_flag = 1) THEN 1 ELSE 0 END AS premature_flag,
           CASE WHEN r.legal_hold_flag = 0 AND r.expiry_date <= (SELECT d FROM snap)
                 AND r.purged_date IS NOT NULL AND r.purged_date >= r.expiry_date
                 AND julianday(r.purged_date) - julianday(r.expiry_date) <= 30 THEN 1 ELSE 0 END AS timely_purged_flag,
           CASE WHEN r.legal_hold_flag = 0 AND r.expiry_date <= (SELECT d FROM snap)
                 AND r.purged_date IS NULL THEN 1 ELSE 0 END AS overdue_not_purged_flag
    FROM fact_retention_records r
)
SELECT record_class,
       COUNT(*) AS total_records,
       MIN(retention_months) AS retention_months_config,
       SUM(due_nonhold) AS expired_nonhold_due,
       SUM(timely_purged_flag) AS timely_purged,
       ROUND(100.0 * SUM(timely_purged_flag) / NULLIF(SUM(due_nonhold), 0), 2) AS timely_purge_pct,
       SUM(overdue_not_purged_flag) AS overdue_not_purged,
       SUM(legal_hold_flag) AS legal_hold_records,
       SUM(premature_flag) AS premature_deletions,
       SUM(CASE WHEN purged_date IS NOT NULL AND premature_flag = 0 THEN 1 ELSE 0 END) AS total_purged
FROM rec
GROUP BY record_class
ORDER BY record_class;

-- @query: kpi_05_overall
SELECT SUM(checks_total) AS checks_total,
       SUM(adult_passed) AS adult_passed,
       SUM(minor_rejected) AS minor_rejected,
       ROUND(100.0 * SUM(minor_rejected) / SUM(checks_total), 2) AS minor_rejected_pct_of_checks,
       ROUND(100.0 * SUM(minor_rejected) / NULLIF(SUM(minor_rejected) + SUM(minor_pii_persisted_to_crm_los), 0), 2) AS minor_rejected_pre_persistence_pct,
       SUM(minor_pii_persisted_to_crm_los) AS minor_pii_persisted,
       0 AS target_minor_pii_rows,
       CASE WHEN SUM(minor_pii_persisted_to_crm_los) = 0 THEN 'MET' ELSE 'NOT MET' END AS status
FROM fact_age_gate_events;

-- @query: kpi_05_by_channel
SELECT channel,
       SUM(checks_total) AS checks_total,
       SUM(adult_passed) AS adult_passed,
       SUM(minor_rejected) AS minor_rejected,
       ROUND(100.0 * SUM(minor_rejected) / SUM(checks_total), 2) AS minor_rejected_pct,
       SUM(minor_pii_persisted_to_crm_los) AS minor_pii_persisted
FROM fact_age_gate_events
GROUP BY channel
ORDER BY channel;

-- @query: kpi_06_lsp_gate
WITH lsp AS (
    SELECT SUM(CASE WHEN active_flag = 1 THEN 1 ELSE 0 END) AS active_lsps,
           SUM(CASE WHEN active_flag = 1
                     AND dpa_status = 'VALID'
                     AND dla_reporting_evidence = 'VERIFIED'
                     AND published_details_current = 'YES' THEN 1 ELSE 0 END) AS passing_lsps
    FROM fact_lsp_registry
),
drills AS (
    SELECT COUNT(*) AS drills_total,
           SUM(CASE WHEN overall_result = 'PASS' AND cert_in_6h_met = 1 AND dpdp_72h_met = 1 THEN 1 ELSE 0 END) AS drills_pass
    FROM fact_breach_drills
)
SELECT lsp.active_lsps,
       lsp.passing_lsps,
       ROUND(100.0 * lsp.passing_lsps / lsp.active_lsps, 2) AS gate_pass_pct,
       100.0 AS target_pct,
       CASE WHEN 100.0 * lsp.passing_lsps / lsp.active_lsps >= 100.0 THEN 'MET' ELSE 'NOT MET' END AS lsp_gate_status,
       drills.drills_total,
       drills.drills_pass,
       CASE WHEN drills.drills_pass = drills.drills_total THEN 'PASS' ELSE 'FAIL' END AS drill_status,
       CASE WHEN 100.0 * lsp.passing_lsps / lsp.active_lsps >= 100.0
             AND drills.drills_pass = drills.drills_total THEN 'MET' ELSE 'NOT MET' END AS overall_kpi06_status
FROM lsp
CROSS JOIN drills;

-- @query: kpi_06_lsp_detail
SELECT r.lsp_id,
       d.lsp_name,
       d.city,
       r.active_flag,
       r.dpa_status,
       r.dpa_expiry_date,
       r.dla_reporting_evidence,
       r.published_details_current,
       r.published_details_updated_date,
       r.india_storage_attested,
       r.banned_mobile_permissions_requested,
       r.api_calls_last_30d,
       CASE WHEN r.active_flag = 1
             AND r.dpa_status = 'VALID'
             AND r.dla_reporting_evidence = 'VERIFIED'
             AND r.published_details_current = 'YES' THEN 'PASS' ELSE 'BLOCKED' END AS gate_result,
       CASE WHEN r.active_flag = 0 THEN 'INACTIVE'
            WHEN r.dpa_status <> 'VALID' THEN 'DPA_NOT_VALID'
            WHEN r.dla_reporting_evidence <> 'VERIFIED' THEN 'DLA_EVIDENCE_NOT_VERIFIED'
            WHEN r.published_details_current <> 'YES' THEN 'PUBLISHED_DETAILS_NOT_CURRENT'
            WHEN r.india_storage_attested <> 'YES' THEN 'INDIA_STORAGE_NOT_ATTESTED'
            WHEN r.banned_mobile_permissions_requested = 1 THEN 'PROHIBITED_PERMISSIONS_REQUESTED'
            ELSE 'PASS' END AS gate_reason,
       r.notes
FROM fact_lsp_registry r
JOIN dim_lsp d ON d.lsp_id = r.lsp_id
ORDER BY gate_result, r.lsp_id;

-- @query: kpi_06_drills
SELECT drill_id,
       drill_date,
       scenario,
       cert_in_reportable,
       detection_to_cert_in_report_hours,
       CASE WHEN cert_in_reportable = 1 AND detection_to_cert_in_report_hours <= 6 THEN 'MET' ELSE 'NOT APPLICABLE / FAIL' END AS cert_in_6h_status,
       detection_to_dpdp_intimation_hours,
       detection_to_dpdp_detailed_info_hours,
       CASE WHEN detection_to_dpdp_detailed_info_hours <= 72 THEN 'MET' ELSE 'FAIL' END AS dpdp_72h_status,
       overall_result,
       notes
FROM fact_breach_drills
ORDER BY drill_date;

-- @query: supplemental_consent_optin_by_purpose
WITH app_tot AS (SELECT COUNT(*) AS total_apps FROM fact_applications),
grants AS (
    SELECT purpose_code, COUNT(*) AS grants
    FROM fact_consent_events
    WHERE event_type = 'GRANT'
    GROUP BY purpose_code
),
wds AS (
    SELECT purpose_code, COUNT(*) AS withdrawals
    FROM fact_consent_withdrawals
    GROUP BY purpose_code
)
SELECT p.purpose_code,
       p.purpose_name,
       p.consent_backed_flag,
       (SELECT total_apps FROM app_tot) AS eligible_applications,
       COALESCE(g.grants, 0) AS grants,
       ROUND(100.0 * COALESCE(g.grants, 0) / (SELECT total_apps FROM app_tot), 2) AS optin_rate_pct,
       COALESCE(w.withdrawals, 0) AS withdrawals,
       ROUND(100.0 * COALESCE(w.withdrawals, 0) / NULLIF(g.grants, 0), 2) AS withdrawal_rate_of_grants_pct
FROM dim_purpose p
LEFT JOIN grants g ON g.purpose_code = p.purpose_code
LEFT JOIN wds w ON w.purpose_code = p.purpose_code
WHERE p.consent_backed_flag = 1
ORDER BY p.purpose_code;

-- @query: supplemental_consent_optin_by_channel
WITH app_ch AS (
    SELECT channel, COUNT(*) AS apps
    FROM fact_applications
    GROUP BY channel
),
grants AS (
    SELECT channel, purpose_code, COUNT(*) AS grants
    FROM fact_consent_events
    WHERE event_type = 'GRANT'
    GROUP BY channel, purpose_code
)
SELECT ac.channel,
       p.purpose_code,
       ac.apps AS eligible_applications,
       COALESCE(g.grants, 0) AS grants,
       ROUND(100.0 * COALESCE(g.grants, 0) / ac.apps, 2) AS optin_rate_pct
FROM app_ch ac
CROSS JOIN (SELECT purpose_code FROM dim_purpose WHERE consent_backed_flag = 1) p
LEFT JOIN grants g ON g.channel = ac.channel AND g.purpose_code = p.purpose_code
ORDER BY p.purpose_code, ac.channel;

-- @query: supplemental_monthly_trends
WITH months AS (
    SELECT DISTINCT strftime('%Y-%m', full_date) AS month
    FROM dim_date
    WHERE full_date BETWEEN '2026-01-01' AND '2026-11-30'
),
apps AS (
    SELECT strftime('%Y-%m', application_created_at) AS month,
           COUNT(*) AS applications,
           SUM(CASE WHEN decision = 'APPROVED' THEN 1 ELSE 0 END) AS approved_applications
    FROM fact_applications
    GROUP BY 1
),
ce AS (
    SELECT strftime('%Y-%m', event_timestamp) AS month,
           SUM(CASE WHEN event_type = 'GRANT' THEN 1 ELSE 0 END) AS consent_grants,
           SUM(CASE WHEN event_type = 'WITHDRAW' THEN 1 ELSE 0 END) AS consent_withdrawals
    FROM fact_consent_events
    GROUP BY 1
),
tk_open AS (
    SELECT strftime('%Y-%m', opened_at) AS month, COUNT(*) AS tickets_opened
    FROM fact_tickets GROUP BY 1
),
tk_close AS (
    SELECT strftime('%Y-%m', closed_at) AS month, COUNT(*) AS tickets_closed
    FROM fact_tickets WHERE closed_at IS NOT NULL GROUP BY 1
),
wd AS (
    SELECT strftime('%Y-%m', withdrawal_timestamp) AS month, COUNT(*) AS withdrawal_events
    FROM fact_consent_withdrawals GROUP BY 1
)
SELECT m.month,
       COALESCE(a.applications, 0) AS applications,
       COALESCE(a.approved_applications, 0) AS approved_applications,
       COALESCE(ce.consent_grants, 0) AS consent_grants,
       COALESCE(wd.withdrawal_events, 0) AS withdrawals,
       COALESCE(tk_open.tickets_opened, 0) AS tickets_opened,
       COALESCE(tk_close.tickets_closed, 0) AS tickets_closed
FROM months m
LEFT JOIN apps a ON a.month = m.month
LEFT JOIN ce ON ce.month = m.month
LEFT JOIN tk_open ON tk_open.month = m.month
LEFT JOIN tk_close ON tk_close.month = m.month
LEFT JOIN wd ON wd.month = m.month
ORDER BY m.month;

-- @query: supplemental_incidents_breach_clocks
SELECT incident_id,
       incident_category,
       detected_at,
       affected_data_principals,
       cert_in_reportable,
       status,
       ROUND(24.0 * (julianday(cert_in_reported_at) - julianday(detected_at)), 2) AS hours_to_cert_in_report,
       CASE WHEN cert_in_reportable = 0 THEN 'NOT_APPLICABLE'
            WHEN cert_in_reported_at IS NULL THEN 'PENDING'
            WHEN 24.0 * (julianday(cert_in_reported_at) - julianday(detected_at)) <= 6 THEN 'MET'
            ELSE 'BREACHED' END AS cert_in_6h_status,
       ROUND(24.0 * (julianday(dpdp_intimated_at) - julianday(detected_at)), 2) AS hours_to_dpdp_intimation,
       ROUND(24.0 * (julianday(dpdp_detailed_info_at) - julianday(detected_at)), 2) AS hours_to_dpdp_detailed_info,
       CASE WHEN affected_data_principals = 0 AND dpdp_intimated_at IS NULL THEN 'NOT_APPLICABLE'
            WHEN dpdp_detailed_info_at IS NOT NULL
                 AND 24.0 * (julianday(dpdp_detailed_info_at) - julianday(detected_at)) <= 72 THEN 'MET'
            WHEN dpdp_detailed_info_at IS NOT NULL THEN 'BREACHED'
            WHEN 24.0 * (julianday('2026-12-15 18:00:00') - julianday(detected_at)) <= 72 THEN 'PENDING_WITHIN_72H'
            ELSE 'BREACHED' END AS dpdp_72h_detailed_info_status
FROM fact_incidents
ORDER BY detected_at;
