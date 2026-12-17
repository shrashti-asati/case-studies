"""Generate the synthetic (fully fictional) dataset for the Aarohan Finance DPDP Readiness
analytics workstream.

- 100% synthetic / fictional data, generated programmatically with a fixed seed.
- Python 3.12+ standard library only (csv, random, datetime, argparse).
- Default output: ../data/csv/*.csv, plus ../data/generation_manifest.json.
- Optional: --out <dir>, --seed <int>, --manifest <path>.

Target folder: 06_Analytics_Workstream/scripts/
"""
import argparse
import csv
import json
import os
import random
from datetime import date, datetime, timedelta

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

_parser = argparse.ArgumentParser(description="Generate synthetic Aarohan DPDP analytics dataset.")
_parser.add_argument("--out", default=os.path.join(BASE_DIR, "data", "csv"),
                     help="Output directory for CSV files (default: ../data/csv)")
_parser.add_argument("--seed", type=int, default=20261217,
                     help="Random seed for deterministic output (default: 20261217)")
_parser.add_argument("--manifest", default=os.path.join(BASE_DIR, "data", "generation_manifest.json"),
                     help="Path for JSON generation manifest")
ARGS = _parser.parse_args()

SEED = ARGS.seed
random.seed(SEED)

CSV_DIR = os.path.abspath(ARGS.out)
os.makedirs(CSV_DIR, exist_ok=True)

AS_OF_DATE = date(2026, 12, 15)
AS_OF_TS = datetime(2026, 12, 15, 18, 0, 0)
WINDOW_START = date(2026, 1, 1)
WINDOW_END = date(2026, 11, 30)

FMT_TS = "%Y-%m-%d %H:%M:%S"
FMT_D = "%Y-%m-%d"


def ts(dt):
    return dt.strftime(FMT_TS)


def ds(d):
    return d.strftime(FMT_D)


def is_bd(d):
    return d.weekday() < 5


def add_bd(d, n):
    """Add n business days (Mon-Fri), skipping weekends."""
    step = 1 if n >= 0 else -1
    remaining = abs(n)
    cur = d
    while remaining > 0:
        cur += timedelta(days=step)
        if is_bd(cur):
            remaining -= 1
    return cur


def add_months(d, months):
    y = d.year + (d.month - 1 + months) // 12
    m = (d.month - 1 + months) % 12 + 1
    # clamp day
    day = d.day
    while True:
        try:
            return date(y, m, day)
        except ValueError:
            day -= 1


def rand_bd_date(start, end):
    """Random business day between start and end inclusive."""
    delta = (end - start).days
    for _ in range(1000):
        d = start + timedelta(days=random.randint(0, delta))
        if is_bd(d):
            return d
    raise RuntimeError("no business day found")


def rand_dt_on(d, h_start=9, h_end=18, minute_granularity=False):
    if minute_granularity:
        h = random.randint(h_start, h_end - 1)
        m = random.randint(0, 59)
        s = random.randint(0, 59)
    else:
        h = random.randint(h_start, h_end)
        m = random.randint(0, 59)
        s = random.randint(0, 59)
        if h == 24:
            h = 23
    return datetime(d.year, d.month, d.day, h, m, s)


def write_csv(name, columns, rows):
    path = os.path.join(CSV_DIR, name + ".csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(columns)
        for r in rows:
            out = []
            for v in r:
                if v is None:
                    out.append("")
                elif isinstance(v, datetime):
                    out.append(ts(v))
                elif isinstance(v, date):
                    out.append(ds(v))
                else:
                    out.append(v)
            w.writerow(out)
    print(f"wrote {name}: {len(rows)} rows")


# ----------------------------------------------------------------------------
# Dimensions
# ----------------------------------------------------------------------------
dim_date_rows = []
start_d = date(2025, 12, 1)
end_d = date(2027, 6, 30)
bd_idx = 0
cur = start_d
while cur <= end_d:
    if is_bd(cur):
        bd_idx += 1
    dim_date_rows.append((
        int(cur.strftime("%Y%m%d")), cur, cur.year, (cur.month - 1) // 3 + 1,
        cur.month, cur.strftime("%B"), cur.day, cur.strftime("%A"),
        1 if cur.weekday() >= 5 else 0,
        1 if is_bd(cur) else 0,
        bd_idx if is_bd(cur) else None,
    ))
    cur += timedelta(days=1)
# Put business_day_index only on business days; keep numeric for Excel readability (blank/weekend -> None)
write_csv("dim_date", [
    "date_key", "full_date", "year", "quarter", "month_num", "month_name",
    "day_of_month", "day_name", "is_weekend", "is_business_day", "business_day_index"
], dim_date_rows)

dim_channel_rows = [
    ("APP", "Aarohan QuickLoan App", "Own Digital"),
    ("WEB", "Aarohan Website Portal", "Own Digital"),
    ("BRANCH", "Branch Tablet", "Assisted"),
    ("LSP_DLA", "LSP / DLA API", "Partner"),
    ("CONTACT_CENTRE", "Contact Centre", "Assisted"),
    ("CONSENT_MANAGER", "DPBI Consent Manager", "External"),
]
write_csv("dim_channel", ["channel_code", "channel_name", "channel_group"], dim_channel_rows)

dim_purpose_rows = [
    ("P01_LOAN_ORIGINATION_KYC", "Loan origination & KYC", "Sec. 5 / Sec. 6",
     0, 0, 0, "Lawful ground pending purpose-wise matrix (LQ-01); not counted as consent receipt"),
    ("P02_CREDIT_BUREAU_CHECK", "Credit bureau check", "Sec. 5 / Sec. 6",
     0, 0, 0, "Lawful ground pending validation (LQ-01); CICRA duties assessed separately"),
    ("P03_MARKETING_PROMO", "Marketing & promotional communications", "Sec. 6(1) / Rule 8(3)",
     1, 1, 1, "Optional consent-backed purpose; default toggle OFF"),
    ("P04_PARTNER_CROSS_SELL", "Partner / third-party cross-sell", "Sec. 6(1)",
     1, 1, 1, "Optional consent-backed purpose; default toggle OFF"),
]
write_csv("dim_purpose", [
    "purpose_code", "purpose_name", "dpdp_reference", "consent_backed_flag",
    "optional_flag", "default_off_flag", "notes"
], dim_purpose_rows)

dim_lsp_rows = [
    ("LSP-01", "Vridhi FinServe", "Mumbai", "West", 1, date(2025, 3, 10)),
    ("LSP-02", "Nexa Loan Assist", "Pune", "West", 1, date(2025, 4, 2)),
    ("LSP-03", "Pragati Credit Desk", "Nagpur", "West", 1, date(2025, 5, 15)),
    ("LSP-04", "Sahayak Digital Partners", "Nashik", "West", 1, date(2025, 6, 20)),
    ("LSP-05", "Udyam Lending Partner", "Indore", "Central", 1, date(2025, 7, 1)),
    ("LSP-06", "Setu Finance Connect", "Jaipur", "North", 1, date(2025, 8, 12)),
    ("LSP-07", "Arunodaya Finserv", "Delhi", "North", 1, date(2025, 9, 5)),
    ("LSP-08", "Kiran Loan Marketplace", "Bengaluru", "South", 1, date(2025, 10, 18)),
]
write_csv("dim_lsp", [
    "lsp_id", "lsp_name", "city", "region", "active_flag", "onboarded_date"
], dim_lsp_rows)

# ----------------------------------------------------------------------------
# fact_applications (2,600 onboarding journeys, 2026-01-01 .. 2026-11-30)
# ----------------------------------------------------------------------------
N_APPS = 2600
channels = ["APP", "WEB", "BRANCH", "LSP_DLA"]
channel_p = [0.55, 0.20, 0.12, 0.13]
lsp_ids = [r[0] for r in dim_lsp_rows]
languages = ["EN", "HI", "MR", "TA"]
lang_p = [0.52, 0.28, 0.12, 0.08]
month_weights = [1.0 + 0.06 * i for i in range(11)]  # Jan..Nov growth
compliance_p = {"APP": 0.976, "WEB": 0.968, "BRANCH": 0.950, "LSP_DLA": 0.924}
gap_types = ["MISSING_CONSENT_ID", "MISSING_NOTICE_VERSION", "NOTICE_NOT_SHOWN", "NOTICE_AFTER_PERSISTENCE"]
gap_p = [0.30, 0.25, 0.20, 0.25]

applications = []
app_lookup = []  # (borrower_id, created_at)
for i in range(1, N_APPS + 1):
    month = random.choices(range(1, 12), weights=month_weights, k=1)[0]
    if month == 2:
        max_day = 28
    elif month in (4, 6, 9, 11):
        max_day = 30
    else:
        max_day = 31
    d = date(2026, month, random.randint(1, max_day))
    channel = random.choices(channels, weights=channel_p, k=1)[0]
    lsp_id = random.choice(lsp_ids) if channel == "LSP_DLA" else None
    created = rand_dt_on(d, 8, 21)
    lang = random.choices(languages, weights=lang_p, k=1)[0]
    app_id = f"APP-2026-{i:05d}"
    borrower_id = f"BRW-{100000 + i}"
    consent_id = f"CNS-2026-{i:06d}"
    notice_version = f"NTC-R3-{lang}-2026.1"
    notice_dt = created - timedelta(seconds=random.randint(30, 240))

    if random.random() > compliance_p[channel]:
        g = random.choices(gap_types, weights=gap_p, k=1)[0]
        if g == "MISSING_CONSENT_ID":
            consent_id = None
        elif g == "MISSING_NOTICE_VERSION":
            notice_version = None
        elif g == "NOTICE_NOT_SHOWN":
            notice_dt = None
        elif g == "NOTICE_AFTER_PERSISTENCE":
            notice_dt = created + timedelta(seconds=random.randint(5, 90))

    decision = random.choices(["APPROVED", "REJECTED", "IN_PROGRESS"], weights=[0.60, 0.28, 0.12], k=1)[0]
    applications.append((
        app_id, borrower_id, channel, lsp_id, created, notice_dt, notice_version,
        consent_id, lang, decision, "Aarohan QuickLoan"
    ))
    app_lookup.append((borrower_id, created))

applications.sort(key=lambda r: r[4])
write_csv("fact_applications", [
    "application_id", "borrower_id", "channel", "lsp_id", "application_created_at",
    "rule3_notice_shown_at", "notice_version_id", "consent_id", "language_code",
    "decision", "product"
], applications)

# ----------------------------------------------------------------------------
# fact_consent_events + fact_consent_withdrawals
# ----------------------------------------------------------------------------
p03_optin = {"APP": 0.38, "WEB": 0.34, "BRANCH": 0.29, "LSP_DLA": 0.24}
p04_optin = {"APP": 0.22, "WEB": 0.19, "BRANCH": 0.16, "LSP_DLA": 0.12}
withdraw_p = {"P03_MARKETING_PROMO": 0.14, "P04_PARTNER_CROSS_SELL": 0.11}

consent_events = []
# entries for withdrawals to build details later: dict per grant
pending_grants = []
for row in applications:
    (app_id, borrower_id, channel, lsp_id, created, notice_dt, notice_version,
     consent_id, lang, decision, product) = row
    for purpose, probs in (("P03_MARKETING_PROMO", p03_optin), ("P04_PARTNER_CROSS_SELL", p04_optin)):
        if random.random() < probs[channel]:
            grant_ts = created + timedelta(seconds=random.randint(15, 300))
            consent_events.append({
                "application_id": app_id, "borrower_id": borrower_id, "purpose_code": purpose,
                "event_type": "GRANT", "event_timestamp": grant_ts, "channel": channel,
                "notice_version_id": notice_version, "consent_id": consent_id,
                "lawful_ground": "CONSENT_SEC_6_1", "source_system": "CONSENT_LEDGER",
            })
            pending_grants.append({
                "application_id": app_id, "borrower_id": borrower_id, "purpose_code": purpose,
                "channel": channel, "grant_ts": grant_ts, "notice_version_id": notice_version,
                "consent_id": consent_id, "lsp_context": (channel == "LSP_DLA"),
            })

# Withdrawals: pick subset of grants
withdrawals_detail = []
for g in pending_grants:
    if random.random() < withdraw_p[g["purpose_code"]]:
        for _ in range(30):
            delta_days = random.randint(1, 160)
            wd_dt = g["grant_ts"] + timedelta(days=delta_days)
            # random time of day
            wd_dt = datetime(wd_dt.year, wd_dt.month, wd_dt.day, random.randint(6, 23), random.randint(0, 59), random.randint(0, 59))
            if wd_dt <= datetime(2026, 11, 30, 23, 59, 59):
                break
        else:
            continue
        # withdrawal initiation channel
        wd_channel = random.choices(
            ["APP", "WEB", "CONTACT_CENTRE", "CONSENT_MANAGER"],
            weights=[0.80, 0.12, 0.05, 0.03], k=1)[0]
        w = dict(g)
        w["withdrawal_ts"] = wd_dt
        w["wd_channel"] = wd_channel
        w["lsp_required"] = 1 if g["lsp_context"] else 0
        w["is_breach"] = False
        w["breach_type"] = None
        withdrawals_detail.append(w)

# Assign normal propagation latencies (all SLA met <= 60s)
for w in withdrawals_detail:
    crm_lat = random.randint(1, 18)
    w["crm_at"] = w["withdrawal_ts"] + timedelta(seconds=crm_lat)
    if w["lsp_required"]:
        # ensure total <= 58s
        max_ack_lat = max(5, 56 - crm_lat)
        ack_lat = random.randint(4, max_ack_lat)
        w["ack_at"] = w["withdrawal_ts"] + timedelta(seconds=crm_lat + ack_lat)
    else:
        w["ack_at"] = None

# Inject SLA breaches (target: a few breaches, overall < 99%)
lsp_rows = [w for w in withdrawals_detail if w["lsp_required"]]
non_lsp_rows = [w for w in withdrawals_detail if not w["lsp_required"]]
if len(lsp_rows) >= 2:
    # 1) LSP ack slow (~75-190s total)
    w1 = random.choice(lsp_rows)
    w1["is_breach"] = True
    w1["breach_type"] = "LSP_ACK_SLOW"
    w1["crm_at"] = w1["withdrawal_ts"] + timedelta(seconds=random.randint(4, 12))
    w1["ack_at"] = w1["withdrawal_ts"] + timedelta(seconds=random.randint(75, 190))
    # 2) LSP ack pending
    remaining_lsp = [w for w in lsp_rows if w is not w1]
    w2 = random.choice(remaining_lsp)
    w2["is_breach"] = True
    w2["breach_type"] = "LSP_ACK_PENDING"
    w2["crm_at"] = w2["withdrawal_ts"] + timedelta(seconds=random.randint(4, 14))
    w2["ack_at"] = None
# 3) CRM suppression slow (>60s)
candidates = [w for w in withdrawals_detail if not w["is_breach"]]
w3 = random.choice(candidates)
w3["is_breach"] = True
w3["breach_type"] = "CRM_SLOW"
w3["crm_at"] = w3["withdrawal_ts"] + timedelta(seconds=random.randint(64, 95))
if w3["lsp_required"]:
    w3["ack_at"] = w3["crm_at"] + timedelta(seconds=random.randint(3, 12))

# Append WITHDRAW consent events and build withdrawal fact
withdrawals_detail.sort(key=lambda w: w["withdrawal_ts"])
withdrawal_rows = []
for idx, w in enumerate(withdrawals_detail, start=1):
    event_id = None  # filled after sorting all consent events
    w["withdrawal_id"] = f"WD-{idx:04d}"
    w["withdraw_event_id"] = f"CE-W-{idx:05d}"

# create consent events list with IDs sorted by timestamp
all_events = []
for e in consent_events:
    all_events.append(e)
for w in withdrawals_detail:
    all_events.append({
        "application_id": w["application_id"], "borrower_id": w["borrower_id"],
        "purpose_code": w["purpose_code"], "event_type": "WITHDRAW",
        "event_timestamp": w["withdrawal_ts"], "channel": w["channel"],
        "notice_version_id": w["notice_version_id"], "consent_id": w["consent_id"],
        "lawful_ground": "CONSENT_SEC_6_1", "source_system": "CONSENT_LEDGER",
    })
all_events.sort(key=lambda e: e["event_timestamp"])
consent_event_rows = []
for i, e in enumerate(all_events, start=1):
    e["consent_event_id"] = f"CE-{i:06d}"
    consent_event_rows.append((
        e["consent_event_id"], e["application_id"], e["borrower_id"], e["purpose_code"],
        e["event_type"], e["event_timestamp"], e["channel"], e["notice_version_id"],
        e["consent_id"], e["lawful_ground"], e["source_system"]
    ))

# map withdrawal event id -> actual consent event id by matching withdrawal_ts + application + purpose
event_index = {}
for e in all_events:
    if e["event_type"] == "WITHDRAW":
        key = (e["application_id"], e["purpose_code"], e["event_timestamp"])
        event_index[key] = e["consent_event_id"]

for w in withdrawals_detail:
    ev_id = event_index[(w["application_id"], w["purpose_code"], w["withdrawal_ts"])]
    withdrawal_rows.append((
        w["withdrawal_id"], ev_id, w["application_id"], w["borrower_id"], w["purpose_code"],
        w["wd_channel"], w["withdrawal_ts"], w["crm_at"], w["lsp_required"], w["ack_at"]
    ))

consent_event_rows.sort(key=lambda r: r[5])
write_csv("fact_consent_events", [
    "consent_event_id", "application_id", "borrower_id", "purpose_code", "event_type",
    "event_timestamp", "channel", "notice_version_id", "consent_id", "lawful_ground",
    "source_system"
], consent_event_rows)

write_csv("fact_consent_withdrawals", [
    "withdrawal_id", "withdrawal_event_id", "application_id", "borrower_id",
    "purpose_code", "channel", "withdrawal_timestamp", "crm_suppressed_at",
    "lsp_webhook_required", "lsp_webhook_ack_at"
], withdrawal_rows)

# ----------------------------------------------------------------------------
# fact_age_gate_events (anonymised daily aggregates, no PII)
# ----------------------------------------------------------------------------
app_count_by_dc = {}
for row in applications:
    d = row[4].date()
    key = (d, row[2])
    app_count_by_dc[key] = app_count_by_dc.get(key, 0) + 1

age_gate_rows = []
tot_checks = 0
tot_minors = 0
d = WINDOW_START
while d <= WINDOW_END:
    for ch in channels:
        base = app_count_by_dc.get((d, ch), 0)
        if base == 0:
            if random.random() < 0.08:
                base = 1
            else:
                continue
        checks = max(1, int(round(base * random.uniform(1.01, 1.07))) + (1 if random.random() < 0.25 else 0))
        minor_rate = random.uniform(0.020, 0.036)
        minor_rej = sum(1 for _ in range(checks) if random.random() < minor_rate)
        minor_rej = min(minor_rej, checks)
        adult = checks - minor_rej
        age_gate_rows.append((d, ch, checks, adult, minor_rej, 0))
        tot_checks += checks
        tot_minors += minor_rej
    d += timedelta(days=1)
write_csv("fact_age_gate_events", [
    "event_date", "channel", "checks_total", "adult_passed", "minor_rejected",
    "minor_pii_persisted_to_crm_los"
], age_gate_rows)

# ----------------------------------------------------------------------------
# fact_leads (PDI-01/02 CRM leads, 180-day inactivity purge policy)
# ----------------------------------------------------------------------------
N_LEADS = 1600
lead_channels = ["APP", "WEB", "BRANCH", "LSP_DLA"]
lead_ch_p = [0.35, 0.20, 0.10, 0.35]
lead_rows = []
due_count = 0
for i in range(1, N_LEADS + 1):
    # created between 2025-09-01 and 2026-11-30
    start_ts = date(2025, 9, 1)
    span = (date(2026, 11, 30) - start_ts).days
    # weight recent slightly
    off = int((random.random() ** 0.85) * span)
    created = start_ts + timedelta(days=off)
    channel = random.choices(lead_channels, weights=lead_ch_p, k=1)[0]
    lsp_id = random.choice(lsp_ids) if channel == "LSP_DLA" else None
    converted = 1 if random.random() < 0.27 else 0
    last_activity = created + timedelta(days=random.randint(0, 25))
    if last_activity > date(2026, 11, 30):
        last_activity = date(2026, 11, 30)
    consent_status = random.choices(
        ["OPTED_IN", "OPTED_OUT", "NO_CONSENT"], weights=[0.42, 0.23, 0.35], k=1)[0]
    if converted:
        purge_due = None
        purged = None
        outcome = "CONVERTED"
    else:
        purge_due = last_activity + timedelta(days=180)
        if purge_due <= AS_OF_DATE:
            due_count += 1
            if random.random() < 0.975:
                p = purge_due + timedelta(days=random.randint(0, 10))
                if p > AS_OF_DATE:
                    p = AS_OF_DATE
                purged = p
                outcome = "PURGED_ON_TIME"
            else:
                purged = None
                outcome = "OVERDUE_NOT_PURGED"
        else:
            purged = None
            outcome = "WITHIN_180D_WINDOW"
    lead_rows.append((
        f"LEAD-{i:06d}", channel, lsp_id, created, last_activity, converted,
        consent_status, purge_due, purged, outcome
    ))
write_csv("fact_leads", [
    "lead_id", "channel", "lsp_id", "created_date", "last_activity_date",
    "converted_flag", "consent_status", "purge_due_date", "purged_date", "purge_outcome"
], lead_rows)

# ----------------------------------------------------------------------------
# fact_retention_records (archived loan record classes with illustrative retention config)
# ----------------------------------------------------------------------------
N_LOANS = 420
loan_close_dates = []
start_close = date(2020, 6, 1)
end_close = date(2026, 11, 30)
span = (end_close - start_close).days
for i in range(N_LOANS):
    off = int((random.random() ** 0.8) * span)
    loan_close_dates.append(start_close + timedelta(days=off))

retention_rows = []
rec_seq = 0
for li, close_d in enumerate(loan_close_dates, start=1):
    loan_id = f"LN-{li:06d}"
    borrower_id = f"BRW-A{li:05d}"
    # record classes per loan
    rec_defs = [
        ("KYC_IDENTITY", "LOAN_CLOSED", close_d, 60),
        ("CONTRACT_RECORD", "LOAN_CLOSED", close_d, 60),
        ("CREDIT_BUREAU_LINK", "LOAN_CLOSED", close_d, 36),
    ]
    if random.random() < 0.45:
        rec_defs.append(("COLLECTION_AUDIO", "LOAN_CLOSED", close_d, 24))
    # 2 transactions per loan
    for _ in range(2):
        txn_d = close_d - timedelta(days=random.randint(0, 300))
        rec_defs.append(("TRANSACTION_LOG", "TXN_POSTED", txn_d, 60))
    for record_class, trigger_event, trigger_date, ret_months in rec_defs:
        rec_seq += 1
        expiry = add_months(trigger_date, ret_months)
        # legal hold ~6%
        hold = 1 if random.random() < 0.06 else 0
        if hold:
            hold_basis = random.choice(["ACTIVE_DISPUTE", "FRAUD_INVESTIGATION", "NPA_LEGAL_RECOVERY", "COURT_ORDER"])
            hold_review = AS_OF_DATE + timedelta(days=random.randint(30, 180))
        else:
            hold_basis = None
            hold_review = None
        purged = None
        if not hold and expiry <= AS_OF_DATE:
            if random.random() < 0.96:
                p = expiry + timedelta(days=random.randint(0, 20))
                if p > AS_OF_DATE:
                    p = AS_OF_DATE
                purged = p
            else:
                purged = None
        retention_rows.append((
            f"REC-{rec_seq:06d}", loan_id, borrower_id, record_class, trigger_event,
            trigger_date, ret_months, expiry, hold, hold_basis, hold_review, purged
        ))
write_csv("fact_retention_records", [
    "record_id", "loan_id", "borrower_id", "record_class", "trigger_event",
    "trigger_date", "retention_months", "expiry_date", "legal_hold_flag",
    "hold_basis", "hold_review_date", "purged_date"
], retention_rows)

# ----------------------------------------------------------------------------
# fact_tickets (DSAR & grievance workflow, 15-business-day internal target)
# ----------------------------------------------------------------------------
N_TICKETS = 1600
ticket_types = ["ACCESS", "CORRECTION", "ERASURE", "NOMINATION", "GRIEVANCE_DPDP", "GRIEVANCE_RBI", "SERVICE_REQUEST"]
ticket_p = [0.12, 0.17, 0.14, 0.06, 0.15, 0.22, 0.14]
regime_map = {
    "ACCESS": "DPDP_RULE14", "CORRECTION": "DPDP_RULE14", "ERASURE": "DPDP_RULE14",
    "NOMINATION": "DPDP_RULE14", "GRIEVANCE_DPDP": "DPDP_RULE14",
    "GRIEVANCE_RBI": "RB_IOS_2026", "SERVICE_REQUEST": "INTERNAL_GRIEVANCE",
}
compliance_by_regime = {"DPDP_RULE14": 0.893, "RB_IOS_2026": 0.947, "INTERNAL_GRIEVANCE": 0.922}
ticket_channels = ["APP", "WEB", "BRANCH", "CONTACT_CENTRE"]
ticket_ch_p = [0.44, 0.20, 0.12, 0.24]

# borrowers sorted by application created_at for realistic ticket date filtering
app_sorted = sorted(app_lookup, key=lambda x: x[1])

def pick_borrower(opened_dt):
    eligible = [b for b in app_sorted if b[1] <= opened_dt]
    if not eligible:
        return app_sorted[0][0]
    return random.choice(eligible)[0]

# Split statuses: closed 1440, open 128, escalated 32 (total 1600)
n_closed = 1440
n_open = 128
n_escalated = N_TICKETS - n_closed - n_open  # 32

ticket_rows = []
# Closed tickets: opened Jan 1 - Nov 10 2026 business days
for i in range(1, n_closed + 1):
    ttype = random.choices(ticket_types, weights=ticket_p, k=1)[0]
    regime = regime_map[ttype]
    ch = random.choices(ticket_channels, weights=ticket_ch_p, k=1)[0]
    od = rand_bd_date(date(2026, 1, 1), date(2026, 11, 10))
    o_dt = rand_dt_on(od, 9, 17, minute_granularity=True)
    if random.random() < compliance_by_regime[regime]:
        # skew toward earlier closure: triangular-ish
        bd = int(round(random.triangular(1, 15, 6)))
    else:
        bd = random.randint(16, 34)
    cd = add_bd(od, bd)
    c_dt = rand_dt_on(cd, 9, 18, minute_granularity=True)
    # ensure closed after opened on same-day edge (bd>=1 so date later, fine)
    if c_dt > AS_OF_TS:
        c_dt = AS_OF_TS - timedelta(minutes=random.randint(5, 120))
    status = "CLOSED"
    ticket_rows.append((None, ch, ttype, regime, o_dt, c_dt, status))

# Open tickets: recent to mid-age
for i in range(n_open):
    ttype = random.choices(ticket_types, weights=ticket_p, k=1)[0]
    regime = regime_map[ttype]
    ch = random.choices(ticket_channels, weights=ticket_ch_p, k=1)[0]
    r = random.random()
    if r < 0.60:
        od = rand_bd_date(date(2026, 11, 20), date(2026, 12, 12))
    elif r < 0.85:
        od = rand_bd_date(date(2026, 10, 15), date(2026, 11, 19))
    else:
        od = rand_bd_date(date(2026, 9, 15), date(2026, 10, 14))
    o_dt = rand_dt_on(od, 9, 17, minute_granularity=True)
    if o_dt > AS_OF_TS:
        o_dt = AS_OF_TS - timedelta(hours=random.randint(2, 48))
    ticket_rows.append((None, ch, ttype, regime, o_dt, None, "OPEN"))

# Escalated tickets: older stuck tickets
for i in range(n_escalated):
    ttype = random.choices(ticket_types, weights=ticket_p, k=1)[0]
    regime = regime_map[ttype]
    ch = random.choices(ticket_channels, weights=ticket_ch_p, k=1)[0]
    od = rand_bd_date(date(2026, 6, 1), date(2026, 11, 10))
    o_dt = rand_dt_on(od, 9, 17, minute_granularity=True)
    ticket_rows.append((None, ch, ttype, regime, o_dt, None, "ESCALATED"))

ticket_rows.sort(key=lambda r: r[4])
final_tickets = []
for idx, (_, ch, ttype, regime, o_dt, c_dt, status) in enumerate(ticket_rows, start=1):
    borrower = pick_borrower(o_dt)
    final_tickets.append((
        f"TKT-2026-{idx:05d}", borrower, ch, ttype, regime, o_dt, c_dt, status
    ))
write_csv("fact_tickets", [
    "ticket_id", "borrower_id", "channel", "ticket_type", "regime",
    "opened_at", "closed_at", "status"
], final_tickets)

# ----------------------------------------------------------------------------
# fact_lsp_registry (snapshot 2026-12-15, 8 LSPs)
# ----------------------------------------------------------------------------
lsp_registry_rows = [
    ("LSP-01", AS_OF_DATE, 1, "VALID", date(2025, 3, 10), date(2027, 3, 9),
     "VERIFIED", "YES", date(2026, 11, 28), "YES", 0, 12450, "Compliant"),
    ("LSP-02", AS_OF_DATE, 1, "VALID", date(2025, 4, 2), date(2027, 4, 1),
     "VERIFIED", "YES", date(2026, 12, 2), "YES", 0, 9820, "Compliant"),
    ("LSP-03", AS_OF_DATE, 1, "VALID", date(2025, 5, 15), date(2027, 5, 14),
     "VERIFIED", "YES", date(2026, 11, 20), "YES", 0, 7640, "Compliant"),
    ("LSP-04", AS_OF_DATE, 1, "VALID", date(2025, 6, 20), date(2027, 6, 19),
     "VERIFIED", "YES", date(2026, 12, 5), "YES", 0, 6210, "Compliant"),
    ("LSP-05", AS_OF_DATE, 1, "VALID", date(2025, 7, 1), date(2027, 6, 30),
     "VERIFIED", "NO", date(2026, 9, 12), "YES", 0, 5380, "Published partner details stale (>7 days)"),
    ("LSP-06", AS_OF_DATE, 1, "EXPIRED", date(2025, 8, 12), date(2026, 10, 31),
     "VERIFIED", "YES", date(2026, 11, 15), "YES", 0, 4710, "DPA expired 2026-10-31"),
    ("LSP-07", AS_OF_DATE, 1, "VALID", date(2025, 9, 5), date(2027, 9, 4),
     "PENDING", "YES", date(2026, 11, 25), "YES", 0, 3120, "RE-submitted DLA reporting evidence pending verification"),
    ("LSP-08", AS_OF_DATE, 1, "VALID", date(2025, 10, 18), date(2027, 10, 17),
     "VERIFIED", "YES", date(2026, 12, 8), "YES", 0, 2870, "Compliant"),
]
write_csv("fact_lsp_registry", [
    "lsp_id", "snapshot_date", "active_flag", "dpa_status", "dpa_signed_date",
    "dpa_expiry_date", "dla_reporting_evidence", "published_details_current",
    "published_details_updated_date", "india_storage_attested",
    "banned_mobile_permissions_requested", "api_calls_last_30d", "notes"
], lsp_registry_rows)

# ----------------------------------------------------------------------------
# fact_breach_drills (tabletop drills, 6h / 72h clocks)
# ----------------------------------------------------------------------------
drill_rows = [
    ("DR-01", date(2026, 9, 18), "LSP webhook data exposure (simulated tabletop)", 1,
     3.5, 4.0, 41.0, 1, 1, "PASS",
     "CERT-In clock met; DPDP detailed information submitted within 41h"),
    ("DR-02", date(2026, 11, 20), "Lost branch tablet with masked KYC cache (simulated tabletop)", 1,
     4.8, 5.5, 64.5, 1, 1, "PASS",
     "CERT-In clock met; DPDP detailed information submitted within 64.5h"),
]
write_csv("fact_breach_drills", [
    "drill_id", "drill_date", "scenario", "cert_in_reportable",
    "detection_to_cert_in_report_hours", "detection_to_dpdp_intimation_hours",
    "detection_to_dpdp_detailed_info_hours", "cert_in_6h_met", "dpdp_72h_met",
    "overall_result", "notes"
], drill_rows)

# ----------------------------------------------------------------------------
# fact_incidents (supplemental breach-clock analysis)
# ----------------------------------------------------------------------------
def dt(s):
    return datetime.strptime(s, FMT_TS)

incident_rows = [
    ("INC-2026-001", dt("2026-02-18 09:15:00"), "MISCONFIGURED_SHARE", 1840, 1,
     dt("2026-02-18 12:40:00"), dt("2026-02-18 13:30:00"), dt("2026-02-20 10:00:00"),
     dt("2026-02-19 16:00:00"), "CLOSED", "Cloud object share exposure"),
    ("INC-2026-002", dt("2026-04-07 22:10:00"), "PHISHING", 12, 1,
     dt("2026-04-08 02:05:00"), dt("2026-04-08 02:45:00"), dt("2026-04-10 15:30:00"),
     dt("2026-04-09 11:00:00"), "CLOSED", "Credential phishing on partner portal"),
    ("INC-2026-003", dt("2026-06-21 11:00:00"), "LOST_DEVICE", 3, 1,
     dt("2026-06-21 13:50:00"), dt("2026-06-21 14:20:00"), dt("2026-06-23 18:00:00"),
     dt("2026-06-22 09:00:00"), "CLOSED", "Branch tablet with masked KYC cache"),
    ("INC-2026-004", dt("2026-08-05 16:30:00"), "VENDOR_BREACH", 420, 1,
     dt("2026-08-05 20:10:00"), dt("2026-08-05 21:00:00"), dt("2026-08-08 09:30:00"),
     dt("2026-08-07 12:00:00"), "CLOSED", "LSP webhook payload exposure"),
    ("INC-2026-005", dt("2026-10-12 03:20:00"), "UNAUTHORISED_ACCESS_ATTEMPT", 0, 0,
     None, None, None, dt("2026-10-12 04:10:00"), "CLOSED",
     "Blocked intrusion attempt; no personal data breach confirmed"),
    ("INC-2026-006", dt("2026-12-14 22:00:00"), "PHISHING", 5, 1,
     dt("2026-12-15 01:40:00"), dt("2026-12-15 02:15:00"), None,
     dt("2026-12-15 09:00:00"), "UNDER_REVIEW", "Open 72h detailed-information clock"),
]
write_csv("fact_incidents", [
    "incident_id", "detected_at", "incident_category", "affected_data_principals",
    "cert_in_reportable", "cert_in_reported_at", "dpdp_intimated_at",
    "dpdp_detailed_info_at", "contained_at", "status", "notes"
], incident_rows)

# summary stats for build logs
print("applications:", len(applications))
print("consent events:", len(consent_event_rows), "grants:", len(consent_events), "withdrawals:", len(withdrawal_rows))
print("withdrawal breaches:", [w["breach_type"] for w in withdrawals_detail if w["is_breach"]])
print("age gate rows:", len(age_gate_rows), "checks:", tot_checks, "minors rejected:", tot_minors)
print("leads:", len(lead_rows), "due:", due_count)
print("retention records:", len(retention_rows))
print("tickets:", len(final_tickets), "closed:", n_closed, "open:", n_open, "escalated:", n_escalated)

# Save a JSON snapshot of key build facts
meta = {
    "snapshot_date": ds(AS_OF_DATE),
    "snapshot_ts": ts(AS_OF_TS),
    "seed": SEED,
    "counts": {
        "applications": len(applications),
        "consent_events": len(consent_event_rows),
        "withdrawals": len(withdrawal_rows),
        "age_gate_rows": len(age_gate_rows),
        "leads": len(lead_rows),
        "retention_records": len(retention_rows),
        "tickets": len(final_tickets),
    },
}
meta["disclaimer"] = ("100% synthetic / fictional data. Not real borrower data and not evidence of any "
                      "real lender's compliance or performance. Retention periods are illustrative (LQ-03).")
os.makedirs(os.path.dirname(os.path.abspath(ARGS.manifest)), exist_ok=True)
with open(ARGS.manifest, "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=2)
print("manifest:", ARGS.manifest)
print("done")
