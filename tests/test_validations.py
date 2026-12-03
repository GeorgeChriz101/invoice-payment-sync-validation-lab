import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path("database/fieldpulse_validation.db")
EXCEPTION_PATH = Path("data/processed/validation_exceptions.csv")


def test_database_exists():
    assert DB_PATH.exists()


def test_exception_file_exists():
    assert EXCEPTION_PATH.exists()


def test_invoice_count():
    conn = sqlite3.connect(DB_PATH)

    count = conn.execute(
        "SELECT COUNT(*) FROM invoices"
    ).fetchone()[0]

    conn.close()

    assert count == 200


def test_payment_count():
    conn = sqlite3.connect(DB_PATH)

    count = conn.execute(
        "SELECT COUNT(*) FROM payments"
    ).fetchone()[0]

    conn.close()

    assert count == 199


def test_customer_count():
    conn = sqlite3.connect(DB_PATH)

    count = conn.execute(
        "SELECT COUNT(*) FROM customers"
    ).fetchone()[0]

    conn.close()

    assert count == 60


def test_expected_issue_categories_detected():
    exceptions = pd.read_csv(EXCEPTION_PATH)

    expected = {
        "Duplicate Invoice ID",
        "Duplicate Payment ID",
        "Missing Payment",
        "Payment Amount Mismatch",
        "Invalid Customer Reference",
        "Invalid Payment Date",
        "Invalid Tax Code",
        "Incorrect Invoice Total",
    }

    detected = set(exceptions["issue_type"])

    assert expected.issubset(detected)


def test_no_missing_recommendations():
    exceptions = pd.read_csv(EXCEPTION_PATH)

    assert exceptions["recommended_action"].notna().all()
    assert exceptions["likely_root_cause"].notna().all()
