"""Build the two Excel deliverables for the Aarohan analytics workstream from data/csv/.

1) ../data/Aarohan_DPDP_Synthetic_Dataset.xlsx  (clean synthetic dataset workbook for dashboard / Power BI import)
2) ../excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx (formula-driven Excel analytical workbook + raw sheets)

Requires: openpyxl (pip install openpyxl). Run after scripts/generate_synthetic_data.py.
"""
import csv
import os
import shutil
import sys
from datetime import date, datetime

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

sys.path.insert(0, os.path.dirname(__file__))
from metadata import TABLE_ORDER, TABLES  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_DIR = os.path.join(REPO, "data", "csv")

# -----------------------------------------------------------------------------
# Styles
# -----------------------------------------------------------------------------
PRIMARY = "1F4E79"
ACCENT = "0F766E"
LIGHT_BLUE = "EAF1F8"
LIGHT_GREY = "F2F2F2"
LIGHT_TEAL = "E6F4F1"
BORDER_GREY = "BFBFBF"

F_TITLE = Font(name="Calibri", size=15, bold=True, color=PRIMARY)
F_SUBTITLE = Font(name="Calibri", size=10, italic=True, color="595959")
F_SECTION = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
F_HEADER = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
F_BODY = Font(name="Calibri", size=10)
F_BOLD = Font(name="Calibri", size=10, bold=True)
F_SMALL = Font(name="Calibri", size=9, italic=True, color="595959")

FILL_HEADER = PatternFill("solid", fgColor=PRIMARY)
FILL_SECTION = PatternFill("solid", fgColor=ACCENT)
FILL_LIGHT = PatternFill("solid", fgColor=LIGHT_BLUE)
FILL_GREY = PatternFill("solid", fgColor=LIGHT_GREY)
FILL_TEAL = PatternFill("solid", fgColor=LIGHT_TEAL)
FILL_MET = PatternFill("solid", fgColor="C6EFCE")
FILL_NOTMET = PatternFill("solid", fgColor="FFC7CE")
FILL_AMBER = PatternFill("solid", fgColor="FFEB9C")

FONT_MET = Font(name="Calibri", size=10, bold=True, color="006100")
FONT_NOTMET = Font(name="Calibri", size=10, bold=True, color="9C0006")
FONT_AMBER = Font(name="Calibri", size=10, bold=True, color="9C6500")

THIN = Side(style="thin", color=BORDER_GREY)
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")
CENTER = Alignment(horizontal="center", vertical="center")

# -----------------------------------------------------------------------------
# Load CSV data typed per metadata
# -----------------------------------------------------------------------------
ROWS = {}
for table in TABLE_ORDER:
    cpath = os.path.join(CSV_DIR, table + ".csv")
    with open(cpath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = []
        for raw in reader:
            rec = {}
            for col, typ, _ in TABLES[table]["columns"]:
                v = raw[col]
                if v == "":
                    rec[col] = None
                elif typ == "int":
                    rec[col] = int(v)
                elif typ == "float":
                    rec[col] = float(v)
                elif typ == "date":
                    rec[col] = datetime.strptime(v, "%Y-%m-%d").date()
                elif typ == "datetime":
                    rec[col] = datetime.strptime(v, "%Y-%m-%d %H:%M:%S")
                else:
                    rec[col] = v
            rows.append(rec)
        ROWS[table] = rows

N = {t: len(ROWS[t]) for t in TABLE_ORDER}


def rng(table, col):
    """Absolute range string for a data column (excluding header)."""
    n = N[table]
    return f"{table}!${col}$2:${col}${n + 1}"


def write_title(ws, text, ncols=8, subtitle=None):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncols)
    c = ws.cell(row=1, column=1, value=text)
    c.font = F_TITLE
    c.alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 22
    if subtitle:
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncols)
        c2 = ws.cell(row=2, column=1, value=subtitle)
        c2.font = F_SUBTITLE
        c2.alignment = WRAP
        ws.row_dimensions[2].height = 30


def write_section(ws, row, text, ncols=8):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=ncols)
    c = ws.cell(row=row, column=1, value=text)
    c.font = F_SECTION
    c.fill = FILL_SECTION
    c.alignment = Alignment(vertical="center")
    for col in range(1, ncols + 1):
        ws.cell(row=row, column=col).fill = FILL_SECTION
    ws.row_dimensions[row].height = 18


def write_header(ws, row, headers, start_col=1, fill=FILL_HEADER, font=F_HEADER):
    for i, h in enumerate(headers):
        c = ws.cell(row=row, column=start_col + i, value=h)
        c.font = font
        c.fill = fill
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BORDER
    ws.row_dimensions[row].height = 28


def write_row(ws, row, values, start_col=1, bold=False, fill=None, num_formats=None, border=True):
    for i, v in enumerate(values):
        c = ws.cell(row=row, column=start_col + i, value=v)
        c.font = F_BOLD if bold else F_BODY
        if fill:
            c.fill = fill
        if border:
            c.border = BORDER
        if num_formats and i < len(num_formats) and num_formats[i]:
            c.number_format = num_formats[i]
    return row


def auto_widths(ws, min_w=9, max_w=46, header_row=1, sample_rows=60):
    for col_cells in ws.columns:
        col_idx = col_cells[0].column
        col_letter = get_column_letter(col_idx)
        max_len = 0
        for i, cell in enumerate(col_cells):
            if i > sample_rows:
                break
            v = cell.value
            if v is None:
                continue
            if isinstance(v, (datetime, date)):
                s = "2026-01-01 00:00:00"
            elif isinstance(v, float):
                s = f"{v:.2f}"
            else:
                s = str(v)
            max_len = max(max_len, len(s))
        width = max(min_w, min(max_w, max_len + 2))
        ws.column_dimensions[col_letter].width = width


def add_status_cf(ws, cell_range):
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="equal", formula=['"MET"'], fill=FILL_MET, font=FONT_MET))
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="equal", formula=['"PASS"'], fill=FILL_MET, font=FONT_MET))
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="equal", formula=['"NOT MET"'], fill=FILL_NOTMET, font=FONT_NOTMET))
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="equal", formula=['"FAIL"'], fill=FILL_NOTMET, font=FONT_NOTMET))
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="equal", formula=['"BLOCKED"'], fill=FILL_NOTMET, font=FONT_NOTMET))
    ws.conditional_formatting.add(
        cell_range,
        CellIsRule(operator="equal", formula=['"PENDING_WITHIN_72H"'], fill=FILL_AMBER, font=FONT_AMBER))


def write_raw_sheet(wb, table):
    ws = wb.create_sheet(title=table)
    cols = TABLES[table]["columns"]
    headers = [c[0] for c in cols]
    ws.append(headers)
    for col_idx, (name, typ, _) in enumerate(cols, start=1):
        c = ws.cell(row=1, column=col_idx)
        c.font = F_HEADER
        c.fill = FILL_HEADER
        c.alignment = Alignment(wrap_text=True, vertical="center")
        c.border = BORDER
    for rec in ROWS[table]:
        ws.append([rec[c[0]] for c in cols])
    # formats
    for col_idx, (name, typ, _) in enumerate(cols, start=1):
        fmt = None
        if typ == "date":
            fmt = "yyyy-mm-dd"
        elif typ == "datetime":
            fmt = "yyyy-mm-dd hh:mm:ss"
        elif typ == "int":
            fmt = "0"
        elif typ == "float":
            fmt = "0.0"
        if fmt:
            for r in range(2, N[table] + 2):
                ws.cell(row=r, column=col_idx).number_format = fmt
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{N[table] + 1}"
    auto_widths(ws, max_w=44)
    # cap width for very long text columns
    for col_idx, (name, typ, _) in enumerate(cols, start=1):
        if name in ("notes", "scenario", "product", "purpose_name"):
            ws.column_dimensions[get_column_letter(col_idx)].width = 44
    ws.sheet_view.zoomScale = 90
    ws.sheet_properties.tabColor = "7F7F7F" if table.startswith("dim_") else ACCENT
    return ws


def write_dictionary_sheet(wb, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = "Data_Dictionary"
    ws.merge_cells("A1:D1")
    c = ws.cell(row=1, column=1, value="Data Dictionary — synthetic Aarohan DPDP analytics dataset")
    c.font = F_TITLE
    ws.merge_cells("A2:D2")
    c2 = ws.cell(row=2, column=1, value="All tables and values are synthetic / fictional. P01/P02 lawful ground remains pending legal validation (LQ-01); retention_months is illustrative configuration only (LQ-03).")
    c2.font = F_SUBTITLE
    write_header(ws, 4, ["Table", "Column", "Type", "Description"])
    r = 5
    for table in TABLE_ORDER:
        for name, typ, desc in TABLES[table]["columns"]:
            write_row(ws, r, [table, name, typ, desc])
            ws.cell(row=r, column=4).alignment = WRAP
            r += 1
    ws.freeze_panes = "A5"
    ws.auto_filter.ref = f"A4:D{r - 1}"
    ws.column_dimensions["A"].width = 24
    ws.column_dimensions["B"].width = 34
    ws.column_dimensions["C"].width = 11
    ws.column_dimensions["D"].width = 85
    ws.sheet_properties.tabColor = "7F7F7F"
    return ws


# =============================================================================
# 1) DATASET WORKBOOK
# =============================================================================
def build_dataset_workbook():
    wb = Workbook()
    ws = wb.active
    ws.title = "README"
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 100
    ws.column_dimensions["C"].width = 26
    ws.column_dimensions["D"].width = 60

    ws["A1"] = "Aarohan Finance DPDP Readiness — Synthetic Analytics Dataset"
    ws["A1"].font = F_TITLE
    ws.merge_cells("A1:D1")
    ws["A2"] = "Analytics Workstream (Phase A: Analytics) | Version 1.0 | Snapshot date: 2026-12-15 | Measurement window: 2026-01-01 to 2026-11-30"
    ws["A2"].font = F_SUBTITLE
    ws.merge_cells("A2:D2")

    notes = [
        ("PURPOSE", "Raw, dashboard-ready synthetic dataset supporting the Aarohan Finance DPDP Readiness BA case study analytics workstream. Companion deliverables: SQL scripts (../sql/), analytical workbook (../excel/Aarohan_DPDP_KPI_Analysis_Workbook.xlsx), CSV extracts (csv/)."),
        ("PROVENANCE / DISCLAIMER", "100% synthetic and fictional data generated programmatically with a fixed seed for a fictional Indian NBFC scenario. It contains no real borrower or customer data and does not represent any real lender's systems, compliance status or performance. Retention periods (retention_months) are illustrative configuration only and are not legal advice — exact periods remain subject to Legal review (LQ-03). P01/P02 lawful-ground decisions remain pending the purpose-wise matrix (LQ-01)."),
        ("SNAPSHOT & WINDOW", "KPI snapshot/as-of date: 2026-12-15 18:00. Onboarding facts cover 2026-01-01 to 2026-11-30. Archived retention records include legacy closed-loan vintages (2020-2026) to exercise category-based expiry logic. LSP registry is a point-in-time snapshot (2026-12-15). Incident INC-2026-006 is open as of snapshot to demonstrate a live 72-hour clock."),
        ("HOW TO USE", "Import fact_* tables with their related dim_* tables into Power BI / Excel (or load the CSV extracts into SQLite using ../sql/01_schema.sql). Build the Power BI dashboard from this dataset (dashboard itself is NOT included in Phase A — portfolio owner to build). KPI definitions and calculations are in ../sql/02_kpi_queries.sql and the Excel analytical workbook."),
        ("RELATED BA TRACEABILITY", "BR-01/BR-02 (KPI-01, KPI-02), BR-04/BR-05 (KPI-03), BR-06 (KPI-04), BR-03 (KPI-05), BR-08/BR-09 (KPI-06); business rules BRL-01..BRL-20; PDI-01..PDI-15; KPI definitions DOC-07-03."),
        ("DATA QUALITY", "24 structural / control validation checks in ../sql/03_data_quality_checks.sql — all PASS on the generated dataset. Age-gate data is stored as anonymised daily aggregates only (PDI-03 pattern); no minor or applicant identifiers exist in fact_age_gate_events."),
        ("REFRESH NOTE", "When importing into Power BI, set date columns to Date type and timestamp columns to Date/Time type. Use dim_date for time-intelligence and chart of accounts style grouping. No PII or secrets are present."),
    ]
    r = 4
    for k, v in notes:
        ws.cell(row=r, column=1, value=k).font = F_BOLD
        ws.cell(row=r, column=1).alignment = WRAP
        ws.cell(row=r, column=2, value=v).font = F_BODY
        ws.cell(row=r, column=2).alignment = WRAP
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=4)
        r += 1

    r += 1
    write_section(ws, r, "SHEET INDEX", 4)
    r += 1
    write_header(ws, r, ["Sheet / Table", "Rows", "Grain / Primary Key", "Description"])
    r += 1
    for t in TABLE_ORDER:
        meta = TABLES[t]
        write_row(ws, r, [t, N[t], meta["grain"], meta["desc"]])
        ws.cell(row=r, column=4).alignment = WRAP
        r += 1
    write_row(ws, r, ["Data_Dictionary", "", "—", "Column-level dictionary for every table (table, column, type, description)."])
    ws.freeze_panes = "A4"
    ws.sheet_view.zoomScale = 90

    write_dictionary_sheet(wb, first=False)
    # Raw table sheets follow the dictionary? Put README, dictionary, then raw sheets in TABLE_ORDER
    # Reorder: create raw sheets after; fine. Move Data_Dictionary after raw? keep README, Data_Dictionary, then tables
    for t in TABLE_ORDER:
        write_raw_sheet(wb, t)
    out = os.path.join(REPO, "data", "Aarohan_DPDP_Synthetic_Dataset.xlsx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.calculation.fullCalcOnLoad = True
    wb.save(out)
    print("saved", out)
    # copy CSV extracts (no-op when generator already wrote directly to data/csv)
    csv_out = os.path.join(REPO, "data", "csv")
    if os.path.abspath(CSV_DIR) != os.path.abspath(csv_out):
        if os.path.exists(csv_out):
            shutil.rmtree(csv_out)
        shutil.copytree(CSV_DIR, csv_out)
        print("copied CSV extracts to", csv_out)
    else:
        print("CSV extracts already in place:", csv_out)


# =============================================================================
# 2) ANALYTICAL WORKBOOK (formula driven)
# =============================================================================
def build_analysis_workbook():
    wb = Workbook()
    ws = wb.active
    ws.title = "README"
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 100

    ws["A1"] = "Aarohan Finance DPDP Readiness — KPI Analytical Workbook (Phase A: Excel + SQL)"
    ws["A1"].font = F_TITLE
    ws.merge_cells("A1:B1")
    ws["A2"] = "Version 1.0 | Snapshot: 2026-12-15 | Measurement window: 2026-01-01 to 2026-11-30 | Synthetic / simulated data only"
    ws["A2"].font = F_SUBTITLE
    ws.merge_cells("A2:B2")

    notes = [
        ("STATUS", "Phase A (analytical part) COMPLETE in Excel + SQL: synthetic dataset, SQL schema/KPI queries/data-quality checks, and this formula-driven Excel analytical workbook. OUT OF SCOPE / PENDING: Power BI dashboard — to be built separately by the portfolio owner from the dataset in this workbook or the dataset workbook."),
        ("WHAT IS IN THIS WORKBOOK", "KPI_Summary scorecard linking KPI-01..KPI-06 (definitions from DOC-07-03) plus detail calculation sheets, consent opt-in analysis, monthly volume trends, data dictionary and the raw synthetic data sheets used by the formulas."),
        ("HOW FORMULAS WORK", "All KPI results on KPI_Summary and detail sheets are live Excel formulas (COUNTIF/COUNTIFS, SUMIF/SUMIFS, SUMPRODUCT, AVERAGEIF/AVERAGEIFS, NETWORKDAYS, IF) calculated over the raw fact sheets at the bottom. Helper calculation tables on each detail sheet show row-level logic (latency seconds, business days to close, retention due flags, age-gate sums, LSP gate result). Recalculate with F9 / full recalc on open."),
        ("SQL EQUIVALENCE", "Every KPI has an equivalent SQL query in ../sql/02_kpi_queries.sql (SQLite 3). Structural/data-quality checks: ../sql/03_data_quality_checks.sql. SQL and Excel are expected to produce matching results on this dataset — both are provided as the Phase A analytical deliverables."),
        ("COLOUR LEGEND", "Green = MET / PASS; Red = NOT MET / FAIL / BLOCKED; Amber = pending within clock window. Status is evaluated against the simulated benchmark targets in DOC-07-03 (KPI-01: 100%; KPI-02: 99% within 60s; KPI-03: >=90% within 15 business days; KPI-04: 0 premature deletions; KPI-05: 0 minor PII rows; KPI-06: 100% active LSPs valid + drills pass)."),
        ("IMPORTANT CAVEATS", "All data is 100% synthetic and fictional (fixed-seed generated, no real borrower data). Simulated KPI results are NOT evidence of any real lender's compliance or business performance. Retention configuration is illustrative and not legal advice (LQ-03). P01/P02 lawful ground remains pending validation (LQ-01) so P01/P02 are NOT counted as consent receipts (FR-04). UAT is unexecuted; dashboard is not included."),
        ("SHEET INDEX", "SEE BELOW"),
    ]
    r = 4
    for k, v in notes:
        ws.cell(row=r, column=1, value=k).font = F_BOLD
        ws.cell(row=r, column=1).alignment = WRAP
        ws.cell(row=r, column=2, value=v).font = F_BODY
        ws.cell(row=r, column=2).alignment = WRAP
        r += 1

    r += 1
    write_header(ws, r, ["Sheet", "Purpose"])
    r += 1
    index_rows = [
        ("KPI_Summary", "Headline scorecard KPI-01..KPI-06 + supporting diagnostics (links to detail sheets)"),
        ("KPI-01_Notice_Consent", "Rule 3 notice & consent receipt coverage (overall, by channel, gap reasons)"),
        ("KPI-02_Withdrawal_Latency", "Opt-out propagation latency <=60s (summary, by purpose, latency buckets, row-level helper)"),
        ("KPI-03_DSAR_SLA", "DSAR & grievance 15-business-day internal target (summary, by regime, by type, backlog aging, row-level helper)"),
        ("KPI-04_Retention_Integrity", "Statutory retention & legal-hold integrity + CRM lead purge (records, by class, leads, row-level helpers)"),
        ("KPI-05_Age_Gate", "Adult-only eligibility gate effectiveness (overall, by channel)"),
        ("KPI-06_LSP_Breach", "LSP compliance gate snapshot & breach tabletop drill readiness (summary, drills, per-LSP gate calc)"),
        ("Consent_OptIn_Rates", "Optional consent opt-in / withdrawal rates for P03 & P04 (default OFF optional purposes)"),
        ("Monthly_Volume_Trends", "Jan-Nov 2026 monthly applications, approvals, consent grants/withdrawals, tickets opened/closed"),
        ("Data_Dictionary", "Table / column / type / description dictionary"),
        ("dim_* & fact_* sheets", "Raw synthetic data tables used by workbook formulas (14 tables)"),
    ]
    for name, purpose in index_rows:
        ws.cell(row=r, column=1, value=name).font = F_BOLD
        ws.cell(row=r, column=1).alignment = WRAP
        ws.cell(row=r, column=2, value=purpose).font = F_BODY
        ws.cell(row=r, column=2).alignment = WRAP
        r += 1
    ws.freeze_panes = "A4"
    ws.sheet_view.zoomScale = 90

    add_kpi_summary(wb)
    add_kpi_01(wb)
    add_kpi_02(wb)
    add_kpi_03(wb)
    add_kpi_04(wb)
    add_kpi_05(wb)
    add_kpi_06(wb)
    add_consent_optin(wb)
    add_monthly_trends(wb)
    write_dictionary_sheet(wb, first=False)
    for t in TABLE_ORDER:
        write_raw_sheet(wb, t)

    out = os.path.join(REPO, "excel", "Aarohan_DPDP_KPI_Analysis_Workbook.xlsx")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    wb.calculation.fullCalcOnLoad = True
    wb.save(out)
    print("saved", out)


# -----------------------------------------------------------------------------
# Analysis sheet builders
# -----------------------------------------------------------------------------
def setup_analysis_sheet(wb, name, title, subtitle, tab_color=PRIMARY):
    ws = wb.create_sheet(title=name)
    write_title(ws, title, 12, subtitle)
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.tabColor = tab_color
    return ws


def add_kpi_summary(wb):
    ws = setup_analysis_sheet(
        wb, "KPI_Summary",
        "Aarohan Finance DPDP Readiness — KPI Scorecard | Analytical Workbook (Phase A: Excel + SQL)",
        "SIMULATED / SYNTHETIC DATA ONLY — Snapshot 2026-12-15 | Measurement window 2026-01-01 to 2026-11-30 | "
        "Targets from DOC-07-03 (Post-Implementation Evaluation Plan) | Every result is a live Excel formula linking to its detail sheet. "
        "Power BI dashboard is NOT included (to be built by portfolio owner).",
        tab_color=PRIMARY)

    write_section(ws, 4, "HEADLINE KPI SCORECARD (KPI-01 to KPI-06)", 10)
    write_header(ws, 5, [
        "KPI ID", "KPI Name", "Metric Definition", "Result", "Target",
        "Status", "Variance vs Target", "Linked BR", "Owner Role", "Detail Sheet",
    ])
    kpis = [
        ("KPI-01", "Rule 3 Notice & Consent Receipt Coverage",
         "% onboarding flows with valid consent_id & notice_version_id shown before PII persistence",
         "='KPI-01_Notice_Consent'!B8", 100, "='KPI-01_Notice_Consent'!B10", "BR-01, BR-02", "STK-02",
         "KPI-01_Notice_Consent", "0.00"),
        ("KPI-02", "Opt-Out Propagation Latency",
         "% withdrawals propagated to CRM and LSP webhook acknowledgement within 60 seconds",
         "='KPI-02_Withdrawal_Latency'!B8", 99, "='KPI-02_Withdrawal_Latency'!B11", "BR-02", "STK-05",
         "KPI-02_Withdrawal_Latency", "0.00"),
        ("KPI-03", "DSAR & Grievance SLA Adherence",
         "% closed tickets resolved within the 15-business-day internal service target",
         "='KPI-03_DSAR_SLA'!B9", 90, "='KPI-03_DSAR_SLA'!B12", "BR-04, BR-05", "STK-08",
         "KPI-03_DSAR_SLA", "0.00"),
        ("KPI-04", "Statutory Retention Integrity",
         "Premature statutory / legal-hold deletions (count) — target zero",
         "='KPI-04_Retention_Integrity'!B6", 0, "='KPI-04_Retention_Integrity'!B7", "BR-06", "STK-03",
         "KPI-04_Retention_Integrity", "0"),
        ("KPI-05", "Adult-Only Eligibility Gate Effectiveness",
         "Minor PII records persisted to CRM/LOS (count) — target zero",
         "='KPI-05_Age_Gate'!B10", 0, "='KPI-05_Age_Gate'!B12", "BR-03", "STK-07",
         "KPI-05_Age_Gate", "0"),
        ("KPI-06", "LSP Gate & Breach Drill Readiness",
         "% active LSPs passing DPA / DLA evidence / published-details gate (drills: 2/2 PASS)",
         "='KPI-06_LSP_Breach'!B8", 100, "='KPI-06_LSP_Breach'!B18", "BR-08, BR-09", "STK-04, STK-10",
         "KPI-06_LSP_Breach", "0.00"),
    ]
    r = 6
    for kpi_id, name, definition, result_f, target, status_f, br, owner, sheet_name, fmt in kpis:
        variances = f"=D{r}-E{r}"
        write_row(ws, r, [kpi_id, name, definition, result_f, target, status_f, variances, br, owner, sheet_name],
                  num_formats=[None, None, None, fmt, "0", None, "+0.00;-0.00;0.00", None, None, None])
        ws.cell(row=r, column=3).alignment = WRAP
        r += 1
    add_status_cf(ws, "F6:F11")
    ws.cell(row=12, column=1, value="Legend: MET / NOT MET is calculated against simulated benchmark targets on synthetic data only. Variance shown in percentage points for % KPIs and count difference for count KPIs.").font = F_SMALL
    ws.merge_cells("A12:J12")

    write_section(ws, 14, "SUPPORTING DIAGNOSTICS (synthetic simulation — optional drill-down for dashboard design)", 10)
    write_header(ws, 15, ["Diagnostic", "Value", "Target / Reference", "Source Sheet"])
    diags = [
        ("Total onboarding applications (measurement window)", "='KPI-01_Notice_Consent'!B6", "2,600 synthetic journeys", "KPI-01_Notice_Consent"),
        ("Non-compliant onboarding flows (all gap types)", "='KPI-01_Notice_Consent'!B6-'KPI-01_Notice_Consent'!B7", "0 required (target 100% coverage)", "KPI-01_Notice_Consent"),
        ("Avg withdrawal propagation latency (seconds)", "='KPI-02_Withdrawal_Latency'!B12", "<= 60s per event", "KPI-02_Withdrawal_Latency"),
        ("Max withdrawal propagation latency (seconds)", "='KPI-02_Withdrawal_Latency'!B13", "<= 60s per event", "KPI-02_Withdrawal_Latency"),
        ("Closed DSAR / grievance tickets", "='KPI-03_DSAR_SLA'!B6", "Internal target 15 business days", "KPI-03_DSAR_SLA"),
        ("Open + escalated backlog tickets", "='KPI-03_DSAR_SLA'!B15", "Ageing risk review", "KPI-03_DSAR_SLA"),
        ("Backlog tickets over 15 business days", "='KPI-03_DSAR_SLA'!B16", "Escalation-risk cohort", "KPI-03_DSAR_SLA"),
        ("Retention timely purge % (expired non-hold records)", "='KPI-04_Retention_Integrity'!B10", "Diagnostic; headline target is 0 premature deletions", "KPI-04_Retention_Integrity"),
        ("Retention records overdue for purge", "='KPI-04_Retention_Integrity'!B11", "Purge backlog", "KPI-04_Retention_Integrity"),
        ("CRM lead purge % (180-day inactivity policy)", "='KPI-04_Retention_Integrity'!B19", "Diagnostic; target 100% timely within policy", "KPI-04_Retention_Integrity"),
        ("CRM leads overdue for purge", "='KPI-04_Retention_Integrity'!B20", "Purge backlog", "KPI-04_Retention_Integrity"),
        ("Minor age-gate attempts rejected pre-persistence", "='KPI-05_Age_Gate'!B8", "Control working: no minor PII persisted", "KPI-05_Age_Gate"),
        ("Breach tabletop drills passed (of total)", "='KPI-06_LSP_Breach'!B16&\" of \"&'KPI-06_LSP_Breach'!B15&\" PASS\"", "2/2 PASS", "KPI-06_LSP_Breach"),
        ("LSPs blocked at gate (remediation list)", "='KPI-06_LSP_Breach'!B12", "0 required", "KPI-06_LSP_Breach"),
    ]
    r = 16
    for label, formula, ref, src in diags:
        write_row(ws, r, [label, formula, ref, src])
        ws.cell(row=r, column=1).alignment = WRAP
        r += 1
    ws.column_dimensions["A"].width = 46
    ws.column_dimensions["B"].width = 30
    ws.column_dimensions["C"].width = 46
    ws.column_dimensions["D"].width = 14
    ws.column_dimensions["E"].width = 10
    ws.column_dimensions["F"].width = 12
    ws.column_dimensions["G"].width = 16
    ws.column_dimensions["H"].width = 15
    ws.column_dimensions["I"].width = 15
    ws.column_dimensions["J"].width = 24
    ws.freeze_panes = "A6"


def add_kpi_01(wb):
    ws = setup_analysis_sheet(
        wb, "KPI-01_Notice_Consent",
        "KPI-01 | Rule 3 Notice & Consent Receipt Coverage",
        "Definition: % of onboarding flows with valid consent_id & notice_version_id where the standalone Rule 3 notice was shown at or before application creation (PII persistence). "
        "Target: 100% of applicable flows. Linked BR-01, BR-02 / FR-01..FR-04 / BRL-01..BRL-03. Synthetic data only.")
    rE = rng("fact_applications", "E")
    rF = rng("fact_applications", "F")
    rG = rng("fact_applications", "G")
    rH = rng("fact_applications", "H")
    rC = rng("fact_applications", "C")
    comp = f'({rH}<>"")*({rG}<>"")*({rF}<>"")*({rF}<={rE})'

    write_section(ws, 4, "SUMMARY — RULE 3 NOTICE & CONSENT RECEIPT COVERAGE", 8)
    write_header(ws, 5, ["Metric", "Value", "Notes"])
    rows = [
        ("Total applications (onboarding flows)", f"=COUNTA({rng('fact_applications', 'A')})", "Measurement window 2026-01-01 to 2026-11-30"),
        ("Compliant applications", f"=SUMPRODUCT({comp})", "Valid consent_id + notice_version_id + notice shown <= application_created_at"),
        ("Coverage %", '=IF(B6=0,"",ROUND(B7/B6*100,2))', "Target = 100%"),
        ("Gap vs target (percentage points)", '=IF(B8="","",ROUND(B8-100,2))', ""),
        ("Status", '=IF(B8="","",IF(B8>=100,"MET","NOT MET"))', ""),
    ]
    r = 6
    for label, formula, note in rows:
        write_row(ws, r, [label, formula, note])
        r += 1
    ws["B8"].number_format = "0.00"
    ws["B9"].number_format = "+0.00;-0.00;0.00"
    add_status_cf(ws, "B10:B10")

    write_section(ws, 12, "COVERAGE BY CHANNEL", 8)
    write_header(ws, 13, ["Channel", "Channel Name", "Applications", "Compliant", "Coverage %", "Gap vs 100% (pp)", "Status"])
    ch_map = {row["channel_code"]: row["channel_name"] for row in ROWS["dim_channel"]}
    r = 14
    for code in ["APP", "WEB", "BRANCH", "LSP_DLA"]:
        write_row(ws, r, [
            code, ch_map[code],
            f"=COUNTIF({rC},$A{r})",
            f"=SUMPRODUCT(({rC}=$A{r})*{comp})",
            f'=IF(C{r}=0,"",ROUND(D{r}/C{r}*100,2))',
            f'=IF(E{r}="","",ROUND(E{r}-100,2))',
            f'=IF(E{r}="","",IF(E{r}>=100,"MET","NOT MET"))',
        ], num_formats=[None, None, "0", "0", "0.00", "+0.00;-0.00;0.00", None])
        r += 1
    add_status_cf(ws, "G14:G17")

    write_section(ws, 19, "NON-COMPLIANCE GAP REASONS", 8)
    write_header(ws, 20, ["Gap Reason", "Applications", "% of Total Applications"])
    gaps = [
        ("Missing consent_id", f'=COUNTIF({rH},"")'),
        ("Missing notice_version_id", f'=COUNTIF({rG},"")'),
        ("Standalone notice not shown", f'=COUNTIF({rF},"")'),
        ("Notice shown after application persistence", f'=SUMPRODUCT(({rF}<>"")*({rF}>{rE}))'),
    ]
    r = 21
    for label, formula in gaps:
        write_row(ws, r, [label, formula, f'=IF($B$6=0,"",ROUND(B{r}/$B$6*100,2))'],
                  num_formats=[None, "0", "0.00"])
        r += 1
    write_row(ws, r, ["Total non-compliant (sum of gap reasons)", "=SUM(B21:B24)", '=IF($B$6=0,"",ROUND(B25/$B$6*100,2))'],
              bold=True, num_formats=[None, "0", "0.00"])

    ws.cell(row=27, column=1, value="Note: P03/P04 consent receipts are counted only for consent-backed optional purposes (see Consent_OptIn_Rates). P01/P02 lawful ground is pending the purpose-wise matrix (LQ-01) and is not marked as a consent receipt.").font = F_SMALL
    ws.merge_cells("A27:G27")
    widths = {"A": 42, "B": 34, "C": 16, "D": 14, "E": 13, "F": 18, "G": 12}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A6"


def add_kpi_02(wb):
    ws = setup_analysis_sheet(
        wb, "KPI-02_Withdrawal_Latency",
        "KPI-02 | Opt-Out Propagation Latency (Withdrawal -> CRM & LSP webhook <= 60 seconds)",
        "Definition: % of withdrawal events where CRM suppression and (where required) LSP webhook acknowledgement complete within 60 seconds of the borrower withdrawal. "
        "Target: >= 99% of events. Linked BR-02 / FR-05 / BRL-03, BRL-04. Synthetic data only.")

    WD_FIRST = 35
    WD_LAST = WD_FIRST + N["fact_consent_withdrawals"] - 1  # 35..214
    ws_data = ws  # alias

    write_section(ws, 4, "SUMMARY — WITHDRAWAL PROPAGATION SLA", 8)
    write_header(ws, 5, ["Metric", "Value", "Notes"])
    summary = [
        ("Total withdrawals", f"=COUNTA($A${WD_FIRST}:$A${WD_LAST})", "Withdrawal events in measurement window"),
        ("SLA met (<= 60 seconds)", f"=SUM($K${WD_FIRST}:$K${WD_LAST})", "CRM suppressed + LSP ack (if required) within 60s"),
        ("SLA met %", '=IF(B6=0,"",ROUND(B7/B6*100,2))', "Target = 99%"),
        ("Target %", 99, ""),
        ("Variance vs target (pp)", '=IF(B8="","",ROUND(B8-B9,2))', ""),
        ("Status", '=IF(B8="","",IF(B8>=B9,"MET","NOT MET"))', ""),
        ("Avg end-to-end latency (seconds)", f'=ROUND(AVERAGE($J${WD_FIRST}:$J${WD_LAST}),1)', "Excludes pending acknowledgements"),
        ("Max end-to-end latency (seconds)", f"=MAX($J${WD_FIRST}:$J${WD_LAST})", ""),
        ("Breaches (SLA not met)", "=B6-B7", ""),
        ("Pending LSP acknowledgements", f'=SUMPRODUCT(($F${WD_FIRST}:$F${WD_LAST}=1)*($G${WD_FIRST}:$G${WD_LAST}=""))', "Linked to breach count"),
    ]
    r = 6
    for label, val, note in summary:
        write_row(ws, r, [label, val, note])
        r += 1
    ws["B8"].number_format = "0.00"
    ws["B10"].number_format = "+0.00;-0.00;0.00"
    ws["B12"].number_format = "0.0"
    ws["B13"].number_format = "0.0"
    add_status_cf(ws, "B11:B11")

    # By purpose (rows 18-21)
    write_section(ws, 18, "PROPAGATION SLA BY PURPOSE", 8)
    write_header(ws, 19, ["Purpose Code", "Purpose Name", "Withdrawals", "Met", "Met %", "Avg Latency (s)", "Breaches"])
    purpose_names = {row["purpose_code"]: row["purpose_name"] for row in ROWS["dim_purpose"]}
    r = 20
    for code in ["P03_MARKETING_PROMO", "P04_PARTNER_CROSS_SELL"]:
        write_row(ws, r, [
            code, purpose_names[code],
            f"=COUNTIF($B${WD_FIRST}:$B${WD_LAST},$A{r})",
            f"=SUMIF($B${WD_FIRST}:$B${WD_LAST},$A{r},$K${WD_FIRST}:$K${WD_LAST})",
            f'=IF(C{r}=0,"",ROUND(D{r}/C{r}*100,2))',
            f'=IF(C{r}=0,"",ROUND(AVERAGEIF($B${WD_FIRST}:$B${WD_LAST},$A{r},$J${WD_FIRST}:$J${WD_LAST}),1))',
            f"=C{r}-D{r}",
        ], num_formats=[None, None, "0", "0", "0.00", "0.0", "0"])
        r += 1

    # Latency buckets rows 24-31
    write_section(ws, 24, "END-TO-END LATENCY DISTRIBUTION", 8)
    write_header(ws, 25, ["Latency Bucket", "Withdrawals", "Share %"])
    buckets = [
        ("<= 10 sec", f'=COUNTIF($J${WD_FIRST}:$J${WD_LAST},"<=10")'),
        ("11-30 sec", f'=COUNTIFS($J${WD_FIRST}:$J${WD_LAST},">10",$J${WD_FIRST}:$J${WD_LAST},"<=30")'),
        ("31-60 sec", f'=COUNTIFS($J${WD_FIRST}:$J${WD_LAST},">30",$J${WD_FIRST}:$J${WD_LAST},"<=60")'),
        ("> 60 sec", f'=COUNTIF($J${WD_FIRST}:$J${WD_LAST},">60")'),
        ("Pending / no acknowledgement", f'=COUNTBLANK($J${WD_FIRST}:$J${WD_LAST})'),
    ]
    r = 26
    for label, formula in buckets:
        write_row(ws, r, [label, formula, f'=IF($B$6=0,"",ROUND(B{r}/$B$6*100,2))'], num_formats=[None, "0", "0.00"])
        r += 1
    write_row(ws, r, ["Total", "=SUM(B26:B30)", "=SUM(C26:C30)"], bold=True, num_formats=[None, "0", "0.00"])

    # Helper table at rows 33... (section 33, header 34, data 35..)
    write_section(ws, 33, "WITHDRAWAL-LEVEL PROPAGATION CALCULATION (helper calculations feeding the summary above)", 12)
    write_header(ws, 34, [
        "Withdrawal ID", "Purpose", "Initiation Channel", "Withdrawal Timestamp",
        "CRM Suppressed At", "LSP Webhook Required", "LSP Ack At",
        "CRM Latency (sec)", "LSP Ack Latency (sec)", "End-to-End Latency (sec)",
        "SLA <=60s Met", "Primary Breach Driver",
    ])
    r = WD_FIRST
    for rec in ROWS["fact_consent_withdrawals"]:
        write_row(ws, r, [
            rec["withdrawal_id"], rec["purpose_code"], rec["channel"],
            rec["withdrawal_timestamp"], rec["crm_suppressed_at"],
            rec["lsp_webhook_required"], rec["lsp_webhook_ack_at"],
            f'=IF(E{r}="","",ROUND((E{r}-D{r})*86400,1))',
            f'=IF(G{r}="","",ROUND((G{r}-D{r})*86400,1))',
            f'=IF(D{r}="","",IF(OR(E{r}="",AND(F{r}=1,G{r}="")),"",ROUND((IF(F{r}=1,MAX(E{r},G{r}),E{r})-D{r})*86400,1)))',
            f'=IF(D{r}="","",IF(AND(E{r}<>"",E{r}<=D{r}+TIME(0,1,0),OR(F{r}=0,AND(G{r}<>"",G{r}<=D{r}+TIME(0,1,0)))),1,0))',
            f'=IF(K{r}=1,"Within 60s SLA",IF(AND(F{r}=1,G{r}=""),"LSP acknowledgement pending",IF(AND(E{r}<>"",E{r}<=D{r}+TIME(0,1,0)),"LSP acknowledgement >60s","CRM suppression >60s")))',
        ])
        for col_letter in ("D", "E", "G"):
            ws[f"{col_letter}{r}"].number_format = "yyyy-mm-dd hh:mm:ss"
        for col_letter in ("H", "I", "J"):
            ws[f"{col_letter}{r}"].number_format = "0.0"
        r += 1

    widths = {"A": 30, "B": 28, "C": 18, "D": 21, "E": 21, "F": 14, "G": 21, "H": 15, "I": 15, "J": 18, "K": 11, "L": 28}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A6"


def add_kpi_03(wb):
    ws = setup_analysis_sheet(
        wb, "KPI-03_DSAR_SLA",
        "KPI-03 | DSAR & Grievance SLA Adherence (15-business-day internal service target)",
        "Definition: % of closed tickets resolved within 15 business days (internal service target per BRL-12; not a universal statutory deadline). "
        "Regimes tracked separately: DPDP_RULE14, RB_IOS_2026 (conditional), INTERNAL_GRIEVANCE. Target: >= 90% overall. Synthetic data only.")

    HS = 45
    HE = HS + N["fact_tickets"] - 1  # 1644
    closed_r = f"$H${HS}:$H${HE}"
    met_r = f"$I${HS}:$I${HE}"
    open_age_r = f"$J${HS}:$J${HE}"
    type_r = f"$B${HS}:$B${HE}"
    regime_r = f"$C${HS}:$C${HE}"
    status_r = f"$G${HS}:$G${HE}"

    write_section(ws, 4, "SUMMARY — DSAR & GRIEVANCE SLA ADHERENCE", 8)
    write_header(ws, 5, ["Metric", "Value", "Notes"])
    summary = [
        ("Closed tickets", f"=COUNT({closed_r})", "Tickets with closed_at populated"),
        ("Met within 15 business days", f"=SUM({met_r})", ""),
        ("Missed (> 15 business days)", "=B6-B7", ""),
        ("Adherence %", '=IF(B6=0,"",ROUND(B7/B6*100,2))', "Target >= 90%"),
        ("Target %", 90, ""),
        ("Variance vs target (pp)", '=IF(B9="","",ROUND(B9-B10,2))', ""),
        ("Status", '=IF(B9="","",IF(B9>=B10,"MET","NOT MET"))', ""),
        ("Avg business days to close", f'=ROUND(AVERAGE({closed_r}),1)', ""),
        ("Max business days to close", f"=MAX({closed_r})", ""),
        ("Open + escalated backlog", f'=COUNTIF({status_r},"OPEN")+COUNTIF({status_r},"ESCALATED")', "As of 2026-12-15"),
        ("Backlog over 15 business days", f'=COUNTIF({open_age_r},">15")', "Escalation-risk cohort"),
        ("Escalated tickets", f'=COUNTIF({status_r},"ESCALATED")', ""),
    ]
    r = 6
    for label, val, note in summary:
        write_row(ws, r, [label, val, note])
        r += 1
    ws["B9"].number_format = "0.00"
    ws["B11"].number_format = "+0.00;-0.00;0.00"
    ws["B13"].number_format = "0.0"
    add_status_cf(ws, "B12:B12")

    write_section(ws, 19, "ADHERENCE BY REGIME (segmented view; internal 15-business-day target applied consistently)", 8)
    write_header(ws, 20, ["Regime", "Closed", "Met", "Adherence %", "Avg BD", "Ref Target %", "Status"])
    r = 21
    for regime in ["DPDP_RULE14", "RB_IOS_2026", "INTERNAL_GRIEVANCE"]:
        write_row(ws, r, [
            regime,
            f'=COUNTIFS({regime_r},$A{r},{closed_r},"<>")',
            f'=COUNTIFS({regime_r},$A{r},{met_r},1)',
            f'=IF(B{r}=0,"",ROUND(C{r}/B{r}*100,2))',
            f'=IFERROR(ROUND(AVERAGEIFS({closed_r},{regime_r},$A{r}),1),"")',
            90,
            f'=IF(D{r}="","",IF(D{r}>=F{r},"MET","NOT MET"))',
        ], num_formats=[None, "0", "0", "0.00", "0.0", "0", None])
        r += 1
    add_status_cf(ws, "G21:G23")

    write_section(ws, 25, "ADHERENCE BY TICKET TYPE", 8)
    write_header(ws, 26, ["Ticket Type", "Regime", "Closed", "Met", "Adherence %", "Avg BD"])
    ttype_regime = {
        "ACCESS": "DPDP_RULE14", "CORRECTION": "DPDP_RULE14", "ERASURE": "DPDP_RULE14",
        "NOMINATION": "DPDP_RULE14", "GRIEVANCE_DPDP": "DPDP_RULE14",
        "GRIEVANCE_RBI": "RB_IOS_2026", "SERVICE_REQUEST": "INTERNAL_GRIEVANCE",
    }
    r = 27
    for ttype, regime in ttype_regime.items():
        write_row(ws, r, [
            ttype, regime,
            f'=COUNTIFS({type_r},$A{r},{closed_r},"<>")',
            f'=COUNTIFS({type_r},$A{r},{met_r},1)',
            f'=IF(C{r}=0,"",ROUND(D{r}/C{r}*100,2))',
            f'=IFERROR(ROUND(AVERAGEIFS({closed_r},{type_r},$A{r}),1),"")',
        ], num_formats=[None, None, "0", "0", "0.00", "0.0"])
        r += 1

    write_section(ws, 35, "OPEN BACKLOG AGING (as of 2026-12-15; elapsed business days)", 8)
    write_header(ws, 36, ["Aging Bucket", "Open Tickets", "Escalated"])
    aging = [
        ("0-5 bd", '">=0"', '"<=5"'),
        ("6-10 bd", '">5"', '"<=10"'),
        ("11-15 bd", '">10"', '"<=15"'),
        ("16-25 bd", '">15"', '"<=25"'),
        ("> 25 bd", '">25"', None),
    ]
    r = 37
    for label, lo, hi in aging:
        if hi:
            b_formula = f'=COUNTIFS({open_age_r},{lo},{open_age_r},{hi})'
            c_formula = f'=COUNTIFS({open_age_r},{lo},{open_age_r},{hi},{status_r},"ESCALATED")'
        else:
            b_formula = f'=COUNTIF({open_age_r},{lo})'
            c_formula = f'=COUNTIFS({open_age_r},{lo},{status_r},"ESCALATED")'
        write_row(ws, r, [label, b_formula, c_formula], num_formats=[None, "0", "0"])
        r += 1

    write_section(ws, 43, "TICKET-LEVEL BUSINESS-DAY CALCULATION (helper calculations feeding the summary above)", 10)
    write_header(ws, 44, [
        "Ticket ID", "Ticket Type", "Regime", "Channel", "Opened At", "Closed At",
        "Status", "Business Days to Close", "Within 15 BD (1/0)", "Elapsed BD (open backlog)",
    ])
    r = HS
    for rec in ROWS["fact_tickets"]:
        write_row(ws, r, [
            rec["ticket_id"], rec["ticket_type"], rec["regime"], rec["channel"],
            rec["opened_at"], rec["closed_at"], rec["status"],
            f'=IF(F{r}="","",NETWORKDAYS(INT(E{r}),INT(F{r}))-1)',
            f'=IF(H{r}="","",IF(H{r}<=15,1,0))',
            f'=IF(F{r}<>"","",MAX(0,NETWORKDAYS(INT(E{r}),DATE(2026,12,15))-1))',
        ])
        for col_letter in ("E", "F"):
            ws[f"{col_letter}{r}"].number_format = "yyyy-mm-dd hh:mm:ss"
        r += 1

    widths = {"A": 44, "B": 26, "C": 22, "D": 14, "E": 21, "F": 21, "G": 12, "H": 14, "I": 12, "J": 14}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A6"


def add_kpi_04(wb):
    ws = setup_analysis_sheet(
        wb, "KPI-04_Retention_Integrity",
        "KPI-04 | Statutory Retention Integrity & Lead Purge",
        "Headline target: 0 premature statutory / legal-hold deletions (BR-06 / FR-12..FR-14 / BRL-09..BRL-11). "
        "Retention configuration (retention_months) is ILLUSTRATIVE for the synthetic scenario and subject to Legal validation (LQ-03) — not legal advice. "
        "Snapshot 2026-12-15. Synthetic data only.", tab_color=ACCENT)

    RS = 33
    RE = RS + N["fact_retention_records"] - 1  # 2329
    r_class = f"$B${RS}:$B${RE}"
    r_hold = f"$F${RS}:$F${RE}"
    r_purged = f"$H${RS}:$H${RE}"
    r_due = f"$I${RS}:$I${RE}"
    r_prem = f"$J${RS}:$J${RE}"
    r_timely = f"$K${RS}:$K${RE}"
    r_overdue = f"$L${RS}:$L${RE}"

    LS = RE + 4  # 2333
    LE = LS + N["fact_leads"] - 1  # 3932
    l_due = f"$I${LS}:$I${LE}"
    l_timely = f"$J${LS}:$J${LE}"
    l_prem = f"$K${LS}:$K${LE}"
    l_over = f"$L${LS}:$L${LE}"

    write_section(ws, 4, "SUMMARY — ARCHIVED RECORD RETENTION & LEGAL HOLDS", 8)
    write_header(ws, 5, ["Metric", "Value", "Notes"])
    rec_summary = [
        ("Premature statutory / legal-hold deletions (headline KPI-04)", f"=SUM({r_prem})", "Target = 0 (MET if zero)"),
        ("Status", '=IF(B6=0,"MET","NOT MET")', ""),
        ("Expired non-hold records due for purge by snapshot", f"=SUM({r_due})", ""),
        ("Timely purged (within 30 days after expiry)", f"=SUM({r_timely})", "Purged on/after expiry and <= expiry + 30 days"),
        ("Timely purge %", '=IF(B8=0,"",ROUND(B9/B8*100,2))', "Diagnostic — backlog visibility"),
        ("Overdue not purged (backlog)", f"=SUM({r_overdue})", "Expired, no hold, not yet purged"),
        ("Legal-hold records retained (total)", f"=COUNTIF({r_hold},1)", "Documented hold basis with review date"),
        ("Legal-hold records purged (must be 0)", f'=COUNTIFS({r_hold},1,{r_purged},"<>")', "Hold integrity check"),
    ]
    r = 6
    for label, formula, note in rec_summary:
        write_row(ws, r, [label, formula, note])
        r += 1
    ws["B10"].number_format = "0.00"
    add_status_cf(ws, "B7:B7")

    write_section(ws, 15, "SUMMARY — CRM LEAD PURGE (180-day inactivity policy, BRL-11)", 8)
    write_header(ws, 16, ["Metric", "Value", "Notes"])
    lead_summary = [
        ("Leads due for purge by snapshot", f"=SUM({l_due})", "Unconverted leads with purge_due_date <= 2026-12-15"),
        ("Leads purged on time (within 30 days after due date)", f"=SUM({l_timely})", ""),
        ("Lead purge %", '=IF(B17=0,"",ROUND(B18/B17*100,2))', "Diagnostic — target 100% within policy"),
        ("Leads overdue not purged (backlog)", f"=SUM({l_over})", ""),
        ("Premature lead purges (before 180-day due date)", f"=SUM({l_prem})", "Must be 0"),
    ]
    r = 17
    for label, formula, note in lead_summary:
        write_row(ws, r, [label, formula, note])
        r += 1
    ws["B19"].number_format = "0.00"

    write_section(ws, 23, "RETENTION COMPLIANCE BY RECORD CLASS", 9)
    write_header(ws, 24, [
        "Record Class", "Retention Months (config)", "Expired Non-Hold Due", "Timely Purged",
        "Timely Purge %", "Overdue Not Purged", "Legal Hold Records", "Premature Deletions",
    ])
    class_cfg = {
        "COLLECTION_AUDIO": (24, 24), "CONTRACT_RECORD": (60, 60), "CREDIT_BUREAU_LINK": (36, 36),
        "KYC_IDENTITY": (60, 60), "TRANSACTION_LOG": (60, 60),
    }
    r = 25
    for cls, (months, _) in class_cfg.items():
        write_row(ws, r, [
            cls, months,
            f'=SUMIFS({r_due},{r_class},$A{r})',
            f'=SUMIFS({r_timely},{r_class},$A{r})',
            f'=IF(C{r}=0,"",ROUND(D{r}/C{r}*100,2))',
            f'=SUMIFS({r_overdue},{r_class},$A{r})',
            f'=SUMIFS({r_hold},{r_class},$A{r})',
            f'=SUMIFS({r_prem},{r_class},$A{r})',
        ], num_formats=[None, "0", "0", "0", "0.00", "0", "0", "0"])
        r += 1

    write_section(ws, 31, "RECORD-LEVEL RETENTION CALCULATION (helper calculations feeding the summary above)", 14)
    write_header(ws, 32, [
        "Record ID", "Record Class", "Trigger Date", "Retention Months", "Expiry Date",
        "Legal Hold Flag", "Hold Basis", "Purged Date", "Expired Non-Hold Due Flag",
        "Premature Deletion Flag", "Timely Purged Flag", "Overdue Not Purged Flag", "Purge Status",
    ])
    r = RS
    for rec in ROWS["fact_retention_records"]:
        write_row(ws, r, [
            rec["record_id"], rec["record_class"], rec["trigger_date"], rec["retention_months"],
            rec["expiry_date"], rec["legal_hold_flag"], rec["hold_basis"], rec["purged_date"],
            f'=IF(AND(F{r}=0,E{r}<=DATE(2026,12,15)),1,0)',
            f'=IF(AND(H{r}<>"",OR(H{r}<E{r},F{r}=1)),1,0)',
            f'=IF(AND(I{r}=1,H{r}<>"",H{r}>=E{r},H{r}<=E{r}+30),1,0)',
            f'=IF(AND(I{r}=1,H{r}=""),1,0)',
            f'=IF(H{r}="",IF(F{r}=1,"LEGAL_HOLD_RETAINED",IF(E{r}<=DATE(2026,12,15),"OVERDUE_NOT_PURGED","RETAINED_ACTIVE")),IF(J{r}=1,"PREMATURE_DELETION",IF(K{r}=1,"PURGED_TIMELY","PURGED_LATE")))',
        ])
        for col_letter in ("C", "E", "H"):
            ws[f"{col_letter}{r}"].number_format = "yyyy-mm-dd"
        r += 1

    write_section(ws, LS - 2, "LEAD-LEVEL PURGE CALCULATION (helper calculations feeding the lead purge summary above)", 13)
    write_header(ws, LS - 1, [
        "Lead ID", "Channel", "Created Date", "Last Activity Date", "Converted Flag",
        "Purge Due Date", "Purged Date", "Purge Outcome", "Due Flag", "Timely Purged Flag",
        "Premature Purge Flag", "Overdue Not Purged Flag",
    ])
    r = LS
    for rec in ROWS["fact_leads"]:
        write_row(ws, r, [
            rec["lead_id"], rec["channel"], rec["created_date"], rec["last_activity_date"],
            rec["converted_flag"], rec["purge_due_date"], rec["purged_date"], rec["purge_outcome"],
            f'=IF(AND(E{r}=0,F{r}<>"",F{r}<=DATE(2026,12,15)),1,0)',
            f'=IF(AND(I{r}=1,G{r}<>"",G{r}>=F{r},G{r}<=F{r}+30),1,0)',
            f'=IF(AND(G{r}<>"",F{r}<>"",G{r}<F{r}),1,0)',
            f'=IF(AND(I{r}=1,G{r}=""),1,0)',
        ])
        for col_letter in ("C", "D", "F", "G"):
            ws[f"{col_letter}{r}"].number_format = "yyyy-mm-dd"
        r += 1

    widths = {"A": 34, "B": 30, "C": 16, "D": 15, "E": 15, "F": 15, "G": 30, "H": 21,
              "I": 14, "J": 14, "K": 14, "L": 14, "M": 24}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A6"


def add_kpi_05(wb):
    ws = setup_analysis_sheet(
        wb, "KPI-05_Age_Gate",
        "KPI-05 | Adult-Only Product Eligibility Gate Effectiveness",
        "Definition: minor PII records persisted to CRM/LOS (target 0) and count of minor age-gate attempts rejected before persistence. "
        "Age-gate data is anonymised daily aggregates only (PDI-03 pattern) — no applicant identifiers. Linked BR-03 / FR-06 / BRL-14. Synthetic data only.")
    c_checks = rng("fact_age_gate_events", "C")
    c_adult = rng("fact_age_gate_events", "D")
    c_minor = rng("fact_age_gate_events", "E")
    c_persist = rng("fact_age_gate_events", "F")
    c_channel = rng("fact_age_gate_events", "B")

    write_section(ws, 4, "SUMMARY — AGE-GATE EFFECTIVENESS", 8)
    write_header(ws, 5, ["Metric", "Value", "Notes"])
    summary = [
        ("Total age-gate checks", f"=SUM({c_checks})", "Anonymised daily aggregates"),
        ("Adult passed", f"=SUM({c_adult})", ""),
        ("Minor attempts rejected pre-persistence", f"=SUM({c_minor})", "Rejected before any CRM/LOS write"),
        ("Minor reject rate % of checks", '=IF(B6=0,"",ROUND(B8/B6*100,2))', ""),
        ("Minor PII records persisted to CRM/LOS (headline KPI-05)", f"=SUM({c_persist})", "Target = 0 (MET if zero)"),
        ("Target max minor PII rows", 0, ""),
        ("Status", '=IF(B10=0,"MET","NOT MET")', ""),
    ]
    r = 6
    for label, val, note in summary:
        write_row(ws, r, [label, val, note])
        r += 1
    ws["B9"].number_format = "0.00"
    add_status_cf(ws, "B12:B12")

    write_section(ws, 14, "AGE-GATE PERFORMANCE BY CHANNEL", 8)
    write_header(ws, 15, ["Channel", "Checks", "Adult Passed", "Minor Rejected", "Minor % of Checks", "Minor PII Persisted"])
    r = 16
    for ch in ["APP", "WEB", "BRANCH", "LSP_DLA"]:
        write_row(ws, r, [
            ch,
            f"=SUMIF({c_channel},$A{r},{c_checks})",
            f"=SUMIF({c_channel},$A{r},{c_adult})",
            f"=SUMIF({c_channel},$A{r},{c_minor})",
            f'=IF(B{r}=0,"",ROUND(D{r}/B{r}*100,2))',
            f"=SUMIF({c_channel},$A{r},{c_persist})",
        ], num_formats=[None, "0", "0", "0", "0.00", "0"])
        r += 1
    write_row(ws, r, ["Total", "=SUM(B16:B19)", "=SUM(C16:C19)", "=SUM(D16:D19)",
                      '=IF(B20=0,"",ROUND(D20/B20*100,2))', "=SUM(F16:F19)"],
              bold=True, num_formats=[None, "0", "0", "0", "0.00", "0"])

    ws.cell(row=22, column=1, value="Note: only anonymised aggregate counts are stored for rejected minor attempts (no name, mobile, PAN or other identifiers) — aligned with PDI-03. Adult-passed checks may exceed application records because some adult applicants drop off before submission.").font = F_SMALL
    ws.merge_cells("A22:F22")
    widths = {"A": 46, "B": 14, "C": 14, "D": 14, "E": 16, "F": 16}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A6"


def add_kpi_06(wb):
    ws = setup_analysis_sheet(
        wb, "KPI-06_LSP_Breach",
        "KPI-06 | LSP Gate & Breach Drill Readiness",
        "Definition: % active LSPs with valid DPA + verified RE DLA reporting evidence + current published details (BRL-15 gate), and tabletop drill pass "
        "(CERT-In 6h where reportable / DPDP 72h detailed information). Target: 100% active LSPs valid; drills pass. Synthetic data only.")

    LSP_HS = 28
    LSP_HE = LSP_HS + N["fact_lsp_registry"] - 1  # 35

    write_section(ws, 4, "SUMMARY — LSP COMPLIANCE GATE (snapshot 2026-12-15)", 8)
    write_header(ws, 5, ["Metric", "Value", "Notes"])
    lsp_summary = [
        ("Active LSPs", f"=SUM($C${LSP_HS}:$C${LSP_HE})", ""),
        ("LSPs passing gate", f'=COUNTIF($K${LSP_HS}:$K${LSP_HE},"PASS")', "Valid DPA + verified DLA evidence + published details current"),
        ("Gate pass %", '=IF(B6=0,"",ROUND(B7/B6*100,2))', "Target = 100%"),
        ("Target %", 100, ""),
        ("Variance vs target (pp)", '=IF(B8="","",ROUND(B8-B9,2))', ""),
        ("LSP gate status", '=IF(B8="","",IF(B8>=B9,"MET","NOT MET"))', ""),
        ("Blocked LSPs (remediation list)", "=B6-B7", "See gate calculation below"),
    ]
    r = 6
    for label, val, note in lsp_summary:
        write_row(ws, r, [label, val, note])
        r += 1
    ws["B8"].number_format = "0.00"
    ws["B10"].number_format = "+0.00;-0.00;0.00"
    add_status_cf(ws, "B11:B11")

    write_section(ws, 13, "BREACH DRILL READINESS (tabletop; CERT-In 6h where reportable / DPDP 72h detailed information)", 8)
    write_header(ws, 14, ["Metric", "Value", "Notes"])
    drill_summary = [
        ("Drills completed", "=COUNTA($A$23:$A$24)", "Simulated tabletop drills in period"),
        ("Drills passed", '=COUNTIF($I$23:$I$24,"PASS")', "6h CERT-In + 72h DPDP detailed-info met"),
        ("Drill pass rate %", '=IF(B15=0,"",ROUND(B16/B15*100,2))', ""),
        ("Overall KPI-06 status", '=IF(AND(B8>=B9,B16=B15),"MET","NOT MET")', "LSP gate AND drill readiness"),
    ]
    r = 15
    for label, val, note in drill_summary:
        write_row(ws, r, [label, val, note])
        r += 1
    ws["B18"].number_format = "0.00"
    add_status_cf(ws, "B18:B18")

    write_section(ws, 21, "DRILL DETAIL", 9)
    write_header(ws, 22, [
        "Drill ID", "Drill Date", "Scenario", "CERT-In Reportable", "Hours to CERT-In",
        "CERT-In 6h Check", "Hours to DPDP Detailed Info", "DPDP 72h Check", "Overall Result",
    ])
    r = 23
    for rec in ROWS["fact_breach_drills"]:
        write_row(ws, r, [
            rec["drill_id"], rec["drill_date"], rec["scenario"], rec["cert_in_reportable"],
            rec["detection_to_cert_in_report_hours"],
            f'=IF(D{r}=1,IF(E{r}<=6,"MET","FAIL"),"N/A")',
            rec["detection_to_dpdp_detailed_info_hours"],
            f'=IF(G{r}<=72,"MET","FAIL")',
            rec["overall_result"],
        ])
        ws[f"B{r}"].number_format = "yyyy-mm-dd"
        r += 1

    write_section(ws, 26, "LSP GATE CALCULATION (helper calculations feeding the summary above)", 12)
    write_header(ws, 27, [
        "LSP ID", "LSP Name", "Active Flag", "DPA Status", "DLA Reporting Evidence",
        "Published Details Current", "India Storage Attested", "Banned Permissions Requested",
        "API Calls (30d)", "DPA Expiry Date", "Gate Result", "Gate Reason / Remediation",
    ])
    r = LSP_HS
    lsp_names = {row["lsp_id"]: row["lsp_name"] for row in ROWS["dim_lsp"]}
    for rec in ROWS["fact_lsp_registry"]:
        write_row(ws, r, [
            rec["lsp_id"], lsp_names[rec["lsp_id"]], rec["active_flag"], rec["dpa_status"],
            rec["dla_reporting_evidence"], rec["published_details_current"],
            rec["india_storage_attested"], rec["banned_mobile_permissions_requested"],
            rec["api_calls_last_30d"], rec["dpa_expiry_date"],
            f'=IF(AND(C{r}=1,D{r}="VALID",E{r}="VERIFIED",F{r}="YES"),"PASS","BLOCKED")',
            f'=IF(C{r}=0,"INACTIVE",IF(D{r}<>"VALID","DPA_NOT_VALID",IF(E{r}<>"VERIFIED","DLA_EVIDENCE_NOT_VERIFIED",IF(F{r}<>"YES","PUBLISHED_DETAILS_NOT_CURRENT",IF(G{r}<>"YES","INDIA_STORAGE_NOT_ATTESTED",IF(H{r}=1,"PROHIBITED_PERMISSIONS_REQUESTED","PASS"))))))',
        ])
        ws[f"J{r}"].number_format = "yyyy-mm-dd"
        r += 1
    add_status_cf(ws, f"K{LSP_HS}:K{LSP_HE}")
    add_status_cf(ws, "F23:H24")
    add_status_cf(ws, "I23:I24")

    widths = {"A": 22, "B": 26, "C": 48, "D": 16, "E": 16, "F": 18, "G": 20, "H": 18, "I": 14, "J": 14, "K": 14, "L": 34}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A6"


def add_consent_optin(wb):
    ws = setup_analysis_sheet(
        wb, "Consent_OptIn_Rates",
        "Consent Opt-In & Withdrawal Analysis — optional consent-backed purposes (P03 / P04)",
        "Optional purposes P03_MARKETING_PROMO and P04_PARTNER_CROSS_SELL default OFF; opt-in rate = grants / eligible applications (all applications had the default-OFF choice). "
        "P01/P02 are NOT counted as consent receipts (lawful ground pending LQ-01). Synthetic data only.", tab_color=ACCENT)
    rA = rng("fact_applications", "A")
    rChApps = rng("fact_applications", "C")
    ev_purpose = rng("fact_consent_events", "D")
    ev_type = rng("fact_consent_events", "E")
    ev_channel = rng("fact_consent_events", "G")
    wd_purpose = rng("fact_consent_withdrawals", "E")
    pname = {row["purpose_code"]: row["purpose_name"] for row in ROWS["dim_purpose"]}

    write_section(ws, 4, "OPT-IN & WITHDRAWAL RATES BY PURPOSE (consent-backed optional purposes)", 8)
    write_header(ws, 5, ["Purpose Code", "Purpose Name", "Eligible Applications", "Grants", "Opt-in Rate %", "Withdrawals", "Withdrawal Rate of Grants %"])
    r = 6
    for code in ["P03_MARKETING_PROMO", "P04_PARTNER_CROSS_SELL"]:
        write_row(ws, r, [
            code, pname[code], f"=COUNTA({rA})",
            f'=COUNTIFS({ev_purpose},$A{r},{ev_type},"GRANT")',
            f'=IF(C{r}=0,"",ROUND(D{r}/C{r}*100,2))',
            f"=COUNTIF({wd_purpose},$A{r})",
            f'=IF(D{r}=0,"",ROUND(F{r}/D{r}*100,2))',
        ], num_formats=[None, None, "0", "0", "0.00", "0", "0.00"])
        r += 1

    write_section(ws, 9, "OPT-IN RATE BY PURPOSE x CHANNEL", 8)
    write_header(ws, 10, ["Purpose Code", "Channel", "Eligible Applications (channel)", "Grants", "Opt-in Rate %"])
    r = 11
    for code in ["P03_MARKETING_PROMO", "P04_PARTNER_CROSS_SELL"]:
        for ch in ["APP", "WEB", "BRANCH", "LSP_DLA"]:
            write_row(ws, r, [
                code, ch,
                f"=COUNTIF({rChApps},$B{r})",
                f'=COUNTIFS({ev_channel},$B{r},{ev_purpose},$A{r},{ev_type},"GRANT")',
                f'=IF(C{r}=0,"",ROUND(D{r}/C{r}*100,2))',
            ], num_formats=[None, None, "0", "0", "0.00"])
            r += 1

    ws.cell(row=20, column=1, value="Note: opt-in rates are synthetic sample values for dashboard demonstration. Defaults are OFF for optional purposes; refusal does not affect loan eligibility (BRL-02/BRL-03).").font = F_SMALL
    ws.merge_cells("A20:G20")
    widths = {"A": 26, "B": 34, "C": 24, "D": 12, "E": 14, "F": 13, "G": 20}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A6"


def add_monthly_trends(wb):
    ws = setup_analysis_sheet(
        wb, "Monthly_Volume_Trends",
        "Monthly Volume Trends — onboarding, consent & grievance tickets (Jan-Nov 2026)",
        "Synthetic monthly volumes to support trend visuals; formulas use COUNTIFS with date bounds. Measurement window 2026-01-01 to 2026-11-30.", tab_color=ACCENT)
    app_ts = rng("fact_applications", "E")
    app_dec = rng("fact_applications", "J")
    ev_ts = rng("fact_consent_events", "F")
    ev_type = rng("fact_consent_events", "E")
    wd_ts = rng("fact_consent_withdrawals", "G")
    tk_open = rng("fact_tickets", "F")
    tk_close = rng("fact_tickets", "G")

    write_header(ws, 4, ["Month", "Applications", "Approved Applications", "Consent Grants", "Withdrawals", "Tickets Opened", "Tickets Closed"])
    r = 5
    for m in range(1, 12):
        write_row(ws, r, [
            date(2026, m, 1),
            f'=COUNTIFS({app_ts},">="&$A{r},{app_ts},"<"&EDATE($A{r},1))',
            f'=COUNTIFS({app_ts},">="&$A{r},{app_ts},"<"&EDATE($A{r},1),{app_dec},"APPROVED")',
            f'=COUNTIFS({ev_ts},">="&$A{r},{ev_ts},"<"&EDATE($A{r},1),{ev_type},"GRANT")',
            f'=COUNTIFS({wd_ts},">="&$A{r},{wd_ts},"<"&EDATE($A{r},1))',
            f'=COUNTIFS({tk_open},">="&$A{r},{tk_open},"<"&EDATE($A{r},1))',
            f'=COUNTIFS({tk_close},">="&$A{r},{tk_close},"<"&EDATE($A{r},1))',
        ], num_formats=["yyyy-mm", "0", "0", "0", "0", "0", "0"])
        r += 1
    write_row(ws, r, ["Total", "=SUM(B5:B15)", "=SUM(C5:C15)", "=SUM(D5:D15)",
                      "=SUM(E5:E15)", "=SUM(F5:F15)", "=SUM(G5:G15)"],
              bold=True, num_formats=[None, "0", "0", "0", "0", "0", "0"])
    ws.cell(row=18, column=1, value="Note: 46 tickets opened in December 2026 and closures in December 2026 fall outside this Jan-Nov trend but are included in the KPI-03 as-of 2026-12-15 snapshot. Open ticket counts are shown on KPI-03_DSAR_SLA.").font = F_SMALL
    ws.merge_cells("A18:G18")
    widths = {"A": 12, "B": 14, "C": 20, "D": 15, "E": 13, "F": 15, "G": 15}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A5"


if __name__ == "__main__":
    build_dataset_workbook()
    build_analysis_workbook()
    print("done")
