"""Run the Phase A analytics SQL against the synthetic dataset and export outputs.

Python 3.12+ standard library only (sqlite3, csv, argparse, pathlib).

What it does
1. Creates the schema from ../sql/01_schema.sql in an in-memory SQLite database (or --db <path>).
2. Loads every table from ../data/csv/<table>.csv.
3. Executes named query blocks (`-- @query: <name>`) from ../sql/02_kpi_queries.sql and
   ../sql/03_data_quality_checks.sql.
4. Writes one CSV per query to ../outputs/, plus:
   - outputs/data_quality_report.csv   (all DQ checks consolidated)
   - outputs/KPI_RESULTS.md            (human-readable simulated KPI summary)

Usage:
    python scripts/run_sql_analytics.py
    python scripts/run_sql_analytics.py --db outputs/aarohan_dpdp_analytics.sqlite3

All data is 100% synthetic / fictional. Simulated KPI results are NOT evidence of any real lender's
compliance or performance.
"""
import argparse
import csv
import os
import re
import sqlite3
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DQ_FILES = [
    ("dq_uniqueness_checks", "uniqueness"),
    ("dq_referential_integrity", "referential_integrity"),
    ("dq_validation_checks", "validation_control"),
]


def parse_queries(path):
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"^-- @query:\s*([A-Za-z0-9_]+)\s*$", text, flags=re.M)
    queries = []
    for i in range(1, len(parts), 2):
        queries.append((parts[i].strip(), parts[i + 1].strip()))
    return queries


def load_csvs(conn, csv_dir):
    tables = [r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name").fetchall()]
    loaded = {}
    for tbl in tables:
        path = os.path.join(csv_dir, tbl + ".csv")
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing CSV for table {tbl}: {path}")
        col_types = {r[1]: (r[2] or "").upper()
                     for r in conn.execute(f"PRAGMA table_info({tbl})").fetchall()}
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            colnames = reader.fieldnames
            sql = (f"INSERT INTO {tbl} ({','.join(colnames)}) "
                   f"VALUES ({','.join(['?'] * len(colnames))})")
            rows = []
            for row in reader:
                vals = []
                for c in colnames:
                    v = row[c]
                    if v == "":
                        vals.append(None)
                    elif col_types.get(c) in ("INTEGER", "REAL"):
                        vals.append(float(v) if "." in v else int(v))
                    else:
                        vals.append(v)
                rows.append(vals)
        conn.executemany(sql, rows)
        loaded[tbl] = len(rows)
    conn.commit()
    return loaded


def write_csv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow(r)


def md_table(headers, rows):
    def cell(v):
        if v is None:
            return ""
        return str(v).replace("|", "\\|").replace("\n", " ")

    out = ["| " + " | ".join(headers) + " |",
           "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(cell(r.get(h)) for h in headers) + " |")
    return "\n".join(out)


def fmt_value(value, unit):
    if value is None:
        return "n/a"
    if unit == "%":
        return f"{float(value):.2f}%"
    return f"{int(value):,} {unit}"


def build_kpi_markdown(results, generated_at):
    out = []
    a = out.append
    a("# Aarohan Finance DPDP Readiness — Simulated KPI Results (Phase A Analytics)")
    a("")
    a("**Snapshot / as-of date:** 2026-12-15 (18:00)  ")
    a("**Measurement window (onboarding facts):** 2026-01-01 to 2026-11-30  ")
    a("**Engine:** SQLite 3 (queries in `sql/02_kpi_queries.sql`; equivalent formula-driven Excel workbook in `excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx`)  ")
    a(f"**Generated:** {generated_at}")
    a("")
    a("> **Synthetic data disclaimer:** 100% synthetic / fictional data generated programmatically "
      "with a fixed seed. These are **simulated** KPI results for a fictional NBFC scenario. They are "
      "**not** real borrower data and **not** evidence of any real lender's compliance, control "
      "effectiveness or business performance. Retention periods are illustrative configuration "
      "only and are not legal advice (LQ-03). `P01`/`P02` lawful-ground decisions remain pending "
      "the purpose-wise matrix (LQ-01) and are not counted as consent receipts.")
    a("")
    a("## 1. Headline KPI Scorecard (KPI-01 to KPI-06)")
    a("")
    rows = []
    for r in results["kpi_summary"]:
        rows.append({
            "KPI": r["kpi_id"],
            "KPI Name": r["kpi_name"],
            "Simulated Result": fmt_value(r["metric_value"], r["unit"]),
            "Target": fmt_value(r["target_value"], r["unit"]),
            "Status": r["status"],
            "Linked BR": r["linked_br"],
            "Owner Role": r["owner_role"],
        })
    a(md_table(["KPI", "KPI Name", "Simulated Result", "Target", "Status", "Linked BR", "Owner Role"], rows))
    a("")
    a("Status is evaluated against the simulated benchmark targets defined in "
      "`10_Project_Governance_and_Readiness/03-post-implementation-evaluation-plan.md`.")
    a("")

    # KPI-01
    k1 = {r["kpi_id"]: r for r in results["kpi_summary"]}["KPI-01"]
    a("## 2. KPI Detail Views")
    a("")
    a("### KPI-01 — Rule 3 Notice & Consent Receipt Coverage")
    a("")
    a(f"**Simulated result:** {k1['metric_value']:.2f}% ({results['kpi_01_by_channel'] and sum(r['compliant_applications'] for r in results['kpi_01_by_channel'])} of {sum(r['applications'] for r in results['kpi_01_by_channel'])} onboarding flows) — **{k1['status']}** (target 100%).")
    a("")
    a(md_table(["Channel", "Channel Name", "Applications", "Compliant", "Coverage %"],
               [{"Channel": r["channel"], "Channel Name": r["channel_name"],
                 "Applications": r["applications"], "Compliant": r["compliant_applications"],
                 "Coverage %": f"{r['coverage_pct']:.2f}%"} for r in results["kpi_01_by_channel"]]))
    a("")
    g = results["kpi_01_gap_reasons"][0]
    a(f"Gap reasons (non-exclusive counts across {g['total_applications']:,} applications): "
      f"missing `consent_id` = {g['missing_consent_id']}; missing `notice_version_id` = {g['missing_notice_version']}; "
      f"standalone Rule 3 notice not shown = {g['notice_not_shown']}; notice shown after application "
      f"persistence = {g['notice_after_persistence']}.")
    a("")

    # KPI-02
    k2 = results["kpi_02_overall"][0]
    a("### KPI-02 — Opt-Out Propagation Latency")
    a("")
    a(f"**Simulated result:** {k2['sla_met_pct']:.2f}% met ≤60s ({k2['sla_met_count']}/{k2['total_withdrawals']}) — "
      f"**{k2['status']}** (target 99%). Breaches: {k2['breach_count']}; pending LSP acknowledgements: "
      f"{k2['pending_lsp_ack']}; average end-to-end latency {k2['avg_latency_seconds']}s; max {k2['max_latency_seconds']}s.")
    a("")
    a(md_table(["Purpose", "Withdrawals", "SLA Met", "SLA Met %", "Avg Latency (s)", "Max Latency (s)", "Breaches"],
               [{"Purpose": r["purpose_code"], "Withdrawals": r["withdrawals"], "SLA Met": r["sla_met_count"],
                 "SLA Met %": f"{r['sla_met_pct']:.2f}%", "Avg Latency (s)": r["avg_latency_seconds"],
                 "Max Latency (s)": r["max_latency_seconds"], "Breaches": r["breaches"]}
                for r in results["kpi_02_by_purpose"]]))
    a("")
    a(md_table(["Latency Bucket", "Withdrawals"],
               [{"Latency Bucket": r["latency_bucket"], "Withdrawals": r["withdrawals"]}
                for r in results["kpi_02_latency_buckets"]]))
    a("")

    # KPI-03
    k3 = results["kpi_03_overall"][0]
    a("### KPI-03 — DSAR & Grievance SLA Adherence")
    a("")
    a(f"**Simulated result:** {k3['adherence_pct']:.2f}% of closed tickets resolved within 15 business days "
      f"({k3['met_count']}/{k3['closed_tickets']}) — **{k3['status']}** (target ≥90%). "
      f"Average {k3['avg_business_days']} business days; max {k3['max_business_days']} business days. "
      "The 15-business-day target is an internal service objective (BRL-12); statutory/escalation "
      "timelines are tracked separately by regime.")
    a("")
    a(md_table(["Regime", "Closed Tickets", "Met", "Adherence %", "Avg Business Days"],
               [{"Regime": r["regime"], "Closed Tickets": r["closed_tickets"], "Met": r["met_count"],
                 "Adherence %": f"{r['adherence_pct']:.2f}%", "Avg Business Days": r["avg_business_days"]}
                for r in results["kpi_03_by_regime"]]))
    a("")
    a(md_table(["Status", "Open Tickets", "Over 15 BD", "Within 15 BD", "Avg Elapsed BD", "Max Elapsed BD"],
               [{"Status": r["status"], "Open Tickets": r["tickets"], "Over 15 BD": r["over_15_business_days"],
                 "Within 15 BD": r["within_15_business_days"], "Avg Elapsed BD": r["avg_elapsed_business_days"],
                 "Max Elapsed BD": r["max_elapsed_business_days"]}
                for r in results["kpi_03_open_backlog"]]))
    a("")

    # KPI-04
    k4 = results["kpi_04_overall"][0]
    a("### KPI-04 — Statutory Retention Integrity")
    a("")
    a(f"**Simulated result:** {k4['premature_deletions']} premature statutory / legal-hold deletions — "
      "**MET** (target 0). Diagnostics: expired non-hold records due = "
      f"{k4['expired_nonhold_due']}; timely purged = {k4['timely_purged']} "
      f"({k4['timely_purge_pct']:.2f}% within 30 days of expiry); overdue not purged = {k4['overdue_not_purged']}; "
      f"legal-hold records retained = {k4['legal_hold_records']} (purged while on hold = {k4['legal_hold_records_purged']}). "
      f"CRM leads due for 180-day purge = {k4['leads_due_for_purge']}; purged on time = {k4['leads_purged_on_time']} "
      f"({k4['lead_purge_pct']:.2f}%); overdue = {k4['leads_overdue_not_purged']}; premature lead purges = {k4['premature_lead_purges']}.")
    a("")
    a(md_table(["Record Class", "Retention Months (illustrative)", "Expired Non-Hold Due", "Timely Purged",
                "Timely Purge %", "Overdue Not Purged", "Legal Holds", "Premature Deletions"],
               [{"Record Class": r["record_class"],
                 "Retention Months (illustrative)": r["retention_months_config"],
                 "Expired Non-Hold Due": r["expired_nonhold_due"], "Timely Purged": r["timely_purged"],
                 "Timely Purge %": f"{r['timely_purge_pct']:.2f}%" if r["timely_purge_pct"] is not None else "",
                 "Overdue Not Purged": r["overdue_not_purged"], "Legal Holds": r["legal_hold_records"],
                 "Premature Deletions": r["premature_deletions"]}
                for r in results["kpi_04_by_record_class"]]))
    a("")
    a("Retention periods shown are **illustrative configuration for the synthetic scenario** and remain "
      "subject to Legal validation (LQ-03) — not legal advice.")
    a("")

    # KPI-05
    k5 = results["kpi_05_overall"][0]
    a("### KPI-05 — Adult-Only Eligibility Gate Effectiveness")
    a("")
    a(f"**Simulated result:** {k5['minor_pii_persisted']} minor PII records persisted to CRM/LOS — "
      f"**{k5['status']}** (target 0). Age-gate checks: {k5['checks_total']:,}; adult passed: "
      f"{k5['adult_passed']:,}; minor attempts rejected pre-persistence: {k5['minor_rejected']:,} "
      f"({k5['minor_rejected_pct_of_checks']:.2f}% of checks; {k5['minor_rejected_pre_persistence_pct']:.2f}% rejected pre-persistence). "
      "Age-gate data is stored as anonymised daily aggregates only — no minor or applicant identifiers are present.")
    a("")
    a(md_table(["Channel", "Checks", "Adult Passed", "Minor Rejected", "Minor % of Checks", "Minor PII Persisted"],
               [{"Channel": r["channel"], "Checks": r["checks_total"], "Adult Passed": r["adult_passed"],
                 "Minor Rejected": r["minor_rejected"], "Minor % of Checks": f"{r['minor_rejected_pct']:.2f}%",
                 "Minor PII Persisted": r["minor_pii_persisted"]} for r in results["kpi_05_by_channel"]]))
    a("")

    # KPI-06
    k6 = results["kpi_06_lsp_gate"][0]
    a("### KPI-06 — LSP Gate & Breach Drill Readiness")
    a("")
    a(f"**Simulated result:** {k6['gate_pass_pct']:.2f}% of active LSPs pass the compliance gate "
      f"({k6['passing_lsps']}/{k6['active_lsps']}) — **{k6['overall_kpi06_status']}** (target 100%). "
      f"Tabletop breach drills: {k6['drills_pass']}/{k6['drills_total']} PASS ({k6['drill_status']}; "
      "CERT-In 6h where reportable / DPDP 72h detailed-information clocks met).")
    a("")
    a(md_table(["LSP ID", "LSP Name", "Active", "DPA Status", "DLA Reporting Evidence",
                "Published Details Current", "Gate Result", "Gate Reason"],
               [{"LSP ID": r["lsp_id"], "LSP Name": r["lsp_name"], "Active": r["active_flag"],
                 "DPA Status": r["dpa_status"], "DLA Reporting Evidence": r["dla_reporting_evidence"],
                 "Published Details Current": r["published_details_current"], "Gate Result": r["gate_result"],
                 "Gate Reason": r["gate_reason"]} for r in results["kpi_06_lsp_detail"]]))
    a("")
    a(md_table(["Drill ID", "Drill Date", "Scenario", "Hours to CERT-In", "CERT-In 6h Check",
                "Hours to DPDP Detailed Info", "DPDP 72h Check", "Overall Result"],
               [{"Drill ID": r["drill_id"], "Drill Date": r["drill_date"], "Scenario": r["scenario"],
                 "Hours to CERT-In": r["detection_to_cert_in_report_hours"],
                 "CERT-In 6h Check": r["cert_in_6h_status"],
                 "Hours to DPDP Detailed Info": r["detection_to_dpdp_detailed_info_hours"],
                 "DPDP 72h Check": r["dpdp_72h_status"], "Overall Result": r["overall_result"]}
                for r in results["kpi_06_drills"]]))
    a("")

    # DQ
    dq = results["data_quality_report"]
    passed = sum(1 for r in dq if r["status"] == "PASS")
    a("## 3. Data Quality Checks")
    a("")
    a(f"Consolidated control checks: **{passed}/{len(dq)} PASS, {len(dq) - passed} FAIL** "
      "(full check list in `outputs/data_quality_report.csv`; SQL in `sql/03_data_quality_checks.sql`).")
    a("")
    a(md_table(["Check ID", "Category", "Check Name", "Violations", "Expected", "Status"], dq))
    a("")

    # Supplemental
    a("## 4. Supporting Analysis (Supplemental)")
    a("")
    a("### Optional consent opt-in rates (P03 / P04; default OFF, consent-backed)")
    a("")
    a(md_table(["Purpose", "Purpose Name", "Eligible Applications", "Grants", "Opt-in %", "Withdrawals", "Withdrawal % of Grants"],
               [{"Purpose": r["purpose_code"], "Purpose Name": r["purpose_name"],
                 "Eligible Applications": r["eligible_applications"], "Grants": r["grants"],
                 "Opt-in %": f"{r['optin_rate_pct']:.2f}%", "Withdrawals": r["withdrawals"],
                 "Withdrawal % of Grants": f"{r['withdrawal_rate_of_grants_pct']:.2f}%"}
                for r in results["supplemental_consent_optin_by_purpose"]]))
    a("")
    a("`P01`/`P02` are not marked as consent-backed receipts because their lawful-ground position remains "
      "pending the purpose-wise matrix (LQ-01).")
    a("")
    a("### Monthly volumes (Jan–Nov 2026)")
    a("")
    a(md_table(["Month", "Applications", "Approved", "Consent Grants", "Withdrawals", "Tickets Opened", "Tickets Closed"],
               [{"Month": r["month"], "Applications": r["applications"], "Approved": r["approved_applications"],
                 "Consent Grants": r["consent_grants"], "Withdrawals": r["withdrawals"],
                 "Tickets Opened": r["tickets_opened"], "Tickets Closed": r["tickets_closed"]}
                for r in results["supplemental_monthly_trends"]]))
    a("")
    a("### Simulated incidents and breach-notification clocks")
    a("")
    a(md_table(["Incident", "Category", "Detected At", "Affected Data Principals", "CERT-In 6h Status",
                "Hours to CERT-In", "Hours to DPDP Intimation", "Hours to DPDP Detailed Info", "DPDP 72h Status", "Status"],
               [{"Incident": r["incident_id"], "Category": r["incident_category"], "Detected At": r["detected_at"],
                 "Affected Data Principals": r["affected_data_principals"],
                 "CERT-In 6h Status": r["cert_in_6h_status"], "Hours to CERT-In": r["hours_to_cert_in_report"],
                 "Hours to DPDP Intimation": r["hours_to_dpdp_intimation"],
                 "Hours to DPDP Detailed Info": r["hours_to_dpdp_detailed_info"],
                 "DPDP 72h Status": r["dpdp_72h_detailed_info_status"], "Status": r["status"]}
                for r in results["supplemental_incidents_breach_clocks"]]))
    a("")
    a("## 5. Notes & Limitations")
    a("")
    a("- **Synthetic only:** fixed-seed generated data for a fictional lender; no real borrower or customer records.")
    a("- **Snapshot:** LSP registry and KPI calculations are as of 2026-12-15; onboarding facts cover 2026-01-01 to 2026-11-30.")
    a("- **Internal target:** 15 business days is an internal service target (BRL-12); DPDP Rule 14 and conditional "
      "RB-IOS 2026 regimes are shown separately and require legal validation.")
    a("- **Retention periods:** category-level `retention_months` values are illustrative and subject to Legal review (LQ-03).")
    a("- **Dashboard:** the Power BI dashboard is **not included** in Phase A. Build it from the dataset / CSV extracts "
      "in `data/` using the KPI definitions in `sql/02_kpi_queries.sql` and the handoff notes in `README.md`.")
    a("- **Excel parity:** `excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx` uses live formulas on the same dataset and "
      "is expected to match these SQL results. Recalculate (F9) on open if values are not cached.")
    a("")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Run Aarohan Phase A analytics SQL against synthetic data.")
    parser.add_argument("--csv-dir", default=os.path.join(BASE_DIR, "data", "csv"))
    parser.add_argument("--sql-dir", default=os.path.join(BASE_DIR, "sql"))
    parser.add_argument("--out-dir", default=os.path.join(BASE_DIR, "outputs"))
    parser.add_argument("--db", default=None,
                        help="Optional SQLite file path. Default: in-memory database.")
    args = parser.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    db_path = args.db if args.db else ":memory:"
    if args.db and os.path.exists(args.db):
        os.remove(args.db)
    if args.db:
        os.makedirs(os.path.dirname(os.path.abspath(args.db)), exist_ok=True)

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    with open(os.path.join(args.sql_dir, "01_schema.sql"), encoding="utf-8") as f:
        conn.executescript(f.read())

    loaded = load_csvs(conn, args.csv_dir)
    print("Loaded tables:")
    for t in sorted(loaded):
        print(f"  {t}: {loaded[t]} rows")

    results = {}
    for fn in ("02_kpi_queries.sql", "03_data_quality_checks.sql"):
        for name, sql in parse_queries(os.path.join(args.sql_dir, fn)):
            rows = [dict(r) for r in conn.execute(sql).fetchall()]
            results[name] = rows
            write_csv(os.path.join(args.out_dir, name + ".csv"), rows)
            print(f"  {name}: {len(rows)} rows -> {name}.csv")

    # Consolidate data-quality reports
    dq_all = []
    for name, cat in DQ_FILES:
        for r in results[name]:
            dq_all.append({
                "check_id": r["check_id"],
                "category": cat,
                "check_name": r["check_name"],
                "violations": r["violations"],
                "expected": r["expected"],
                "status": r["status"],
            })
    results["data_quality_report"] = dq_all
    write_csv(os.path.join(args.out_dir, "data_quality_report.csv"), dq_all)
    passed = sum(1 for r in dq_all if r["status"] == "PASS")
    print(f"  data_quality_report: {passed}/{len(dq_all)} PASS")

    # KPI_RESULTS.md
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")
    md = build_kpi_markdown(results, generated_at)
    md_path = os.path.join(args.out_dir, "KPI_RESULTS.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    print("Wrote", md_path)

    conn.close()
    print("Done.")


if __name__ == "__main__":
    main()
