import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path("database/fieldpulse_validation.db")

DB_PATH.parent.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(DB_PATH)

with open("sql/create_tables.sql", "r") as file:
    schema = file.read()

connection.executescript(schema)

customers = pd.read_csv("data/raw/customers_master.csv")
invoices = pd.read_csv("data/raw/invoices_raw.csv")
payments = pd.read_csv("data/raw/payments_raw.csv")

customers.to_sql(
    "customers",
    connection,
    if_exists="append",
    index=False
)

invoices.to_sql(
    "invoices",
    connection,
    if_exists="append",
    index=False
)

payments.to_sql(
    "payments",
    connection,
    if_exists="append",
    index=False
)

cursor = connection.cursor()

print("Database loaded successfully.")
print()

for table in ["customers", "invoices", "payments"]:
    count = cursor.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} rows")

connection.commit()
connection.close()

print()
print(f"Database created: {DB_PATH}")
