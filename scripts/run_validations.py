import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path("database/fieldpulse_validation.db")
OUTPUT_PATH = Path("data/processed/validation_exceptions.csv")

connection = sqlite3.connect(DB_PATH)

exceptions = []


def add_exception(
    issue_type,
    record_id,
    severity,
    description,
    likely_root_cause,
    recommended_action
):
    exceptions.append({
        "issue_type": issue_type,
        "record_id": record_id,
        "severity": severity,
        "description": description,
        "likely_root_cause": likely_root_cause,
        "recommended_action": recommended_action
    })


# ---------------------------------------------------------
# Duplicate invoices
# ---------------------------------------------------------

query = """
SELECT invoice_id, COUNT(*) AS occurrence_count
FROM invoices
GROUP BY invoice_id
HAVING COUNT(*) > 1
"""

for row in connection.execute(query):
    add_exception(
        "Duplicate Invoice ID",
        row[0],
        "High",
        f"Invoice identifier appears {row[1]} times.",
        "Duplicate invoice creation or failed synchronization retry.",
        "Review source records and retain only the valid invoice."
    )


# ---------------------------------------------------------
# Duplicate payments
# ---------------------------------------------------------

query = """
SELECT payment_id, COUNT(*) AS occurrence_count
FROM payments
GROUP BY payment_id
HAVING COUNT(*) > 1
"""

for row in connection.execute(query):
    add_exception(
        "Duplicate Payment ID",
        row[0],
        "High",
        f"Payment identifier appears {row[1]} times.",
        "Duplicate payment sync or retry process.",
        "Verify payment processor record and remove duplicate entry."
    )


# ---------------------------------------------------------
# Missing payments
# ---------------------------------------------------------

query = """
SELECT i.invoice_id
FROM invoices i
LEFT JOIN payments p
    ON i.invoice_id = p.invoice_id
WHERE p.invoice_id IS NULL
"""

for row in connection.execute(query):
    add_exception(
        "Missing Payment",
        row[0],
        "High",
        "Paid invoice has no matching payment record.",
        "Payment sync failure or incomplete accounting integration.",
        "Check payment provider and reprocess synchronization."
    )


# ---------------------------------------------------------
# Payment mismatches
# ---------------------------------------------------------

query = """
SELECT
    i.invoice_id,
    i.invoice_total,
    p.payment_amount
FROM invoices i
JOIN payments p
    ON i.invoice_id = p.invoice_id
WHERE ABS(i.invoice_total - p.payment_amount) > 0.01
"""

for row in connection.execute(query):
    difference = round(row[1] - row[2], 2)

    add_exception(
        "Payment Amount Mismatch",
        row[0],
        "High",
        f"Invoice and payment differ by ${difference}.",
        "Partial payment, incorrect amount, or synchronization error.",
        "Verify payment processor amount against invoice total."
    )


# ---------------------------------------------------------
# Invalid customer reference
# ---------------------------------------------------------

query = """
SELECT
    i.invoice_id,
    i.customer_id
FROM invoices i
LEFT JOIN customers c
    ON i.customer_id = c.customer_id
WHERE c.customer_id IS NULL
"""

for row in connection.execute(query):
    add_exception(
        "Invalid Customer Reference",
        row[0],
        "Medium",
        f"Customer {row[1]} does not exist in customer master.",
        "Invalid identifier mapping or stale customer reference.",
        "Validate customer mapping and update source record."
    )


# ---------------------------------------------------------
# Date issues
# ---------------------------------------------------------

query = """
SELECT
    i.invoice_id,
    i.invoice_date,
    p.payment_date
FROM invoices i
JOIN payments p
    ON i.invoice_id = p.invoice_id
WHERE DATE(p.payment_date) < DATE(i.invoice_date)
"""

for row in connection.execute(query):
    add_exception(
        "Invalid Payment Date",
        row[0],
        "Medium",
        f"Payment date {row[2]} occurs before invoice date {row[1]}.",
        "Incorrect timestamp mapping or source system date issue.",
        "Verify timestamps in both systems and correct invalid date."
    )


# ---------------------------------------------------------
# Tax codes
# ---------------------------------------------------------

query = """
SELECT invoice_id, tax_code
FROM invoices
WHERE tax_code NOT IN (
    'TX_STD',
    'TX_RED',
    'TX_ZERO'
)
"""

for row in connection.execute(query):
    add_exception(
        "Invalid Tax Code",
        row[0],
        "Medium",
        f"Unsupported tax code: {row[1]}.",
        "Tax mapping configuration error.",
        "Review tax-code mapping and replace with valid configuration."
    )


# ---------------------------------------------------------
# Invoice-total errors
# ---------------------------------------------------------

query = """
SELECT
    invoice_id,
    service_amount,
    tax_amount,
    invoice_total,
    ROUND(service_amount + tax_amount, 2)
FROM invoices
WHERE ABS(
    invoice_total -
    ROUND(service_amount + tax_amount, 2)
) > 0.01
"""

for row in connection.execute(query):
    add_exception(
        "Incorrect Invoice Total",
        row[0],
        "High",
        (
            f"Stored total ${row[3]:.2f}; "
            f"expected ${row[4]:.2f}."
        ),
        "Calculation error or modified transaction value.",
        "Recalculate invoice total and verify accounting sync."
    )


connection.close()

results = pd.DataFrame(exceptions)

severity_order = {
    "High": 1,
    "Medium": 2,
    "Low": 3
}

if not results.empty:
    results["severity_rank"] = results["severity"].map(severity_order)

    results = (
        results
        .sort_values(["severity_rank", "issue_type", "record_id"])
        .drop(columns=["severity_rank"])
    )

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
results.to_csv(OUTPUT_PATH, index=False)

print("Validation complete.")
print()
print(f"Exceptions detected: {len(results)}")
print()

if not results.empty:
    print(results[[
        "issue_type",
        "record_id",
        "severity"
    ]].to_string(index=False))

print()
print(f"Saved: {OUTPUT_PATH}")
