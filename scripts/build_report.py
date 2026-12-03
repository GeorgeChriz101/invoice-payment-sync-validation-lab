from pathlib import Path
import sqlite3
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

DB_PATH = Path("database/fieldpulse_validation.db")
EXCEPTION_PATH = Path("data/processed/validation_exceptions.csv")
OUTPUT_PATH = Path("reports/invoice_payment_sync_validation_report.xlsx")

conn = sqlite3.connect(DB_PATH)

invoices = pd.read_sql_query("SELECT * FROM invoices", conn)
payments = pd.read_sql_query("SELECT * FROM payments", conn)
customers = pd.read_sql_query("SELECT * FROM customers", conn)
conn.close()

exceptions = pd.read_csv(EXCEPTION_PATH)

summary = pd.DataFrame([
    ["Invoices Reviewed", len(invoices)],
    ["Payments Reviewed", len(payments)],
    ["Customers Reviewed", len(customers)],
    ["Exceptions Detected", len(exceptions)],
    ["High Severity", int((exceptions["severity"] == "High").sum())],
    ["Medium Severity", int((exceptions["severity"] == "Medium").sum())],
    ["Low Severity", int((exceptions["severity"] == "Low").sum())],
])

issue_summary = (
    exceptions.groupby(["issue_type", "severity"])
    .size()
    .reset_index(name="count")
    .sort_values(["severity", "count"], ascending=[True, False])
)

with pd.ExcelWriter(OUTPUT_PATH, engine="openpyxl") as writer:
    summary.to_excel(
        writer,
        sheet_name="Executive Summary",
        index=False,
        header=["Metric", "Value"]
    )

    issue_summary.to_excel(
        writer,
        sheet_name="Issue Summary",
        index=False
    )

    exceptions.to_excel(
        writer,
        sheet_name="Validation Exceptions",
        index=False
    )

    invoices.to_excel(
        writer,
        sheet_name="Invoices",
        index=False
    )

    payments.to_excel(
        writer,
        sheet_name="Payments",
        index=False
    )

    customers.to_excel(
        writer,
        sheet_name="Customers",
        index=False
    )

wb = load_workbook(OUTPUT_PATH)

header_fill = PatternFill("solid", fgColor="1F4E78")
header_font = Font(color="FFFFFF", bold=True)

severity_fills = {
    "High": PatternFill("solid", fgColor="F4CCCC"),
    "Medium": PatternFill("solid", fgColor="FFF2CC"),
    "Low": PatternFill("solid", fgColor="D9EAD3"),
}

for ws in wb.worksheets:
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for column_cells in ws.columns:
        max_length = 0
        column_letter = get_column_letter(column_cells[0].column)

        for cell in column_cells:
            if cell.value is not None:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        ws.column_dimensions[column_letter].width = min(
            max(max_length + 2, 12),
            55
        )

# Severity highlighting
ws = wb["Validation Exceptions"]

severity_col = None

for cell in ws[1]:
    if cell.value == "severity":
        severity_col = cell.column
        break

if severity_col:
    for row in range(2, ws.max_row + 1):
        cell = ws.cell(row=row, column=severity_col)

        if cell.value in severity_fills:
            cell.fill = severity_fills[cell.value]
            cell.font = Font(bold=True)

# Make summary easier to read
summary_ws = wb["Executive Summary"]
summary_ws.column_dimensions["A"].width = 28
summary_ws.column_dimensions["B"].width = 18

wb.save(OUTPUT_PATH)

print(f"Excel report created: {OUTPUT_PATH}")
