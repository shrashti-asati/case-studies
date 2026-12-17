-- =============================================================================
-- Aarohan Finance DPDP Readiness | Analytics Workstream (Phase A: Analytics)
-- 03_data_quality_checks.sql - dataset integrity & sanity checks (SQLite 3)
--
-- Each block starts with "-- @query: <name>".
-- Status = PASS when violations = 0, FAIL otherwise (INFO for row counts).
-- =============================================================================

-- @query: dq_row_counts
SELECT 'dim_date' AS table_name, COUNT(*) AS row_count FROM dim_date
UNION ALL SELECT 'dim_channel', COUNT(*) FROM dim_channel
UNION ALL SELECT 'dim_purpose', COUNT(*) FROM dim_purpose
UNION ALL SELECT 'dim_lsp', COUNT(*) FROM dim_lsp
UNION ALL SELECT 'fact_applications', COUNT(*) FROM fact_applications
UNION ALL SELECT 'fact_consent_events', COUNT(*) FROM fact_consent_events
UNION ALL SELECT 'fact_consent_withdrawals', COUNT(*) FROM fact_consent_withdrawals
UNION ALL SELECT 'fact_age_gate_events', COUNT(*) FROM fact_age_gate_events
UNION ALL SELECT 'fact_leads', COUNT(*) FROM fact_leads
UNION ALL SELECT 'fact_retention_records', COUNT(*) FROM fact_retention_records
UNION ALL SELECT 'fact_tickets', COUNT(*) FROM fact_tickets
UNION ALL SELECT 'fact_lsp_registry', COUNT(*) FROM fact_lsp_registry
UNION ALL SELECT 'fact_breach_drills', COUNT(*) FROM fact_breach_drills
UNION ALL SELECT 'fact_incidents', COUNT(*) FROM fact_incidents;

-- @query: dq_uniqueness_checks
SELECT 'DQ-01' AS check_id,
       'Duplicate application_id in fact_applications' AS check_name,
       COUNT(*) AS violations,
       0 AS expected,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END AS status
FROM (SELECT application_id FROM fact_applications GROUP BY application_id HAVING COUNT(*) > 1)
UNION ALL
SELECT 'DQ-02', 'Duplicate consent_event_id in fact_consent_events', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM (SELECT consent_event_id FROM fact_consent_events GROUP BY consent_event_id HAVING COUNT(*) > 1)
UNION ALL
SELECT 'DQ-03', 'Duplicate withdrawal_id in fact_consent_withdrawals', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM (SELECT withdrawal_id FROM fact_consent_withdrawals GROUP BY withdrawal_id HAVING COUNT(*) > 1)
UNION ALL
SELECT 'DQ-04', 'Duplicate ticket_id in fact_tickets', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM (SELECT ticket_id FROM fact_tickets GROUP BY ticket_id HAVING COUNT(*) > 1)
UNION ALL
SELECT 'DQ-05', 'Duplicate record_id in fact_retention_records', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM (SELECT record_id FROM fact_retention_records GROUP BY record_id HAVING COUNT(*) > 1)
UNION ALL
SELECT 'DQ-06', 'Duplicate lead_id in fact_leads', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM (SELECT lead_id FROM fact_leads GROUP BY lead_id HAVING COUNT(*) > 1)
UNION ALL
SELECT 'DQ-07', 'Duplicate (event_date, channel) in fact_age_gate_events', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM (SELECT event_date, channel FROM fact_age_gate_events GROUP BY event_date, channel HAVING COUNT(*) > 1);

-- @query: dq_referential_integrity
SELECT 'DQ-10' AS check_id,
       'Consent events referencing unknown application_id' AS check_name,
       COUNT(*) AS violations,
       0 AS expected,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END AS status
FROM fact_consent_events ce
LEFT JOIN fact_applications a ON a.application_id = ce.application_id
WHERE a.application_id IS NULL
UNION ALL
SELECT 'DQ-11', 'Withdrawals referencing missing or non-WITHDRAW consent event', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_consent_withdrawals w
LEFT JOIN fact_consent_events ce ON ce.consent_event_id = w.withdrawal_event_id
WHERE ce.consent_event_id IS NULL OR ce.event_type <> 'WITHDRAW'
UNION ALL
SELECT 'DQ-12', 'Applications referencing unknown channel', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_applications a
LEFT JOIN dim_channel c ON c.channel_code = a.channel
WHERE c.channel_code IS NULL
UNION ALL
SELECT 'DQ-13', 'Applications referencing unknown lsp_id', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_applications a
LEFT JOIN dim_lsp l ON l.lsp_id = a.lsp_id
WHERE a.lsp_id IS NOT NULL AND l.lsp_id IS NULL
UNION ALL
SELECT 'DQ-14', 'Tickets referencing borrower not present in fact_applications', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_tickets t
LEFT JOIN (SELECT DISTINCT borrower_id FROM fact_applications) b ON b.borrower_id = t.borrower_id
WHERE b.borrower_id IS NULL
UNION ALL
SELECT 'DQ-15', 'LSP registry rows missing from dim_lsp', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_lsp_registry r
LEFT JOIN dim_lsp l ON l.lsp_id = r.lsp_id
WHERE l.lsp_id IS NULL
UNION ALL
SELECT 'DQ-16', 'Consent events referencing unknown purpose_code', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_consent_events ce
LEFT JOIN dim_purpose p ON p.purpose_code = ce.purpose_code
WHERE p.purpose_code IS NULL
UNION ALL
SELECT 'DQ-17', 'Leads referencing unknown channel', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_leads l
LEFT JOIN dim_channel c ON c.channel_code = l.channel
WHERE c.channel_code IS NULL;

-- @query: dq_validation_checks
SELECT 'DQ-20' AS check_id,
       'Tickets closed before opened' AS check_name,
       COUNT(*) AS violations,
       0 AS expected,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END AS status
FROM fact_tickets
WHERE closed_at IS NOT NULL AND closed_at < opened_at
UNION ALL
SELECT 'DQ-21', 'Age-gate rows where checks_total <> adult_passed + minor_rejected', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_age_gate_events
WHERE checks_total <> adult_passed + minor_rejected
UNION ALL
SELECT 'DQ-22', 'Applications outside measurement window (2026-01-01 to 2026-11-30)', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_applications
WHERE application_created_at < '2026-01-01 00:00:00' OR application_created_at > '2026-11-30 23:59:59'
UNION ALL
SELECT 'DQ-23', 'Incident notification timestamp earlier than detection', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_incidents
WHERE (cert_in_reported_at IS NOT NULL AND cert_in_reported_at < detected_at)
   OR (dpdp_intimated_at IS NOT NULL AND dpdp_intimated_at < detected_at)
   OR (dpdp_detailed_info_at IS NOT NULL AND dpdp_detailed_info_at < detected_at)
UNION ALL
SELECT 'DQ-24', 'Withdrawals where withdrawal timestamp is missing', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_consent_withdrawals
WHERE withdrawal_timestamp IS NULL OR withdrawal_id IS NULL
UNION ALL
SELECT 'DQ-25', 'Retention records purged before expiry or while on legal hold (control exception count)', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_retention_records
WHERE purged_date IS NOT NULL AND (purged_date < expiry_date OR legal_hold_flag = 1)
UNION ALL
SELECT 'DQ-26', 'Leads purged before 180-day purge due date (control exception count)', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_leads
WHERE purged_date IS NOT NULL AND purge_due_date IS NOT NULL AND purged_date < purge_due_date
UNION ALL
SELECT 'DQ-27', 'Negative or zero counts in age-gate aggregates', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_age_gate_events
WHERE checks_total <= 0 OR adult_passed < 0 OR minor_rejected < 0 OR minor_pii_persisted_to_crm_los < 0
UNION ALL
SELECT 'DQ-28', 'Business dates missing from dim_date calendar', COUNT(*), 0,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM fact_tickets t
LEFT JOIN dim_date od ON od.full_date = date(t.opened_at)
WHERE od.full_date IS NULL OR od.is_business_day = 0;
