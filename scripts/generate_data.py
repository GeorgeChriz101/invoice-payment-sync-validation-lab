import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

NUM_TRANSACTIONS = 200

customers = [f"CUST-{i:03d}" for i in range(1, 61)]
tax_codes = {
    "TX_STD": 0.0825,
    "TX_RED": 0.0500,
    "TX_ZERO": 0.0000
}

start_date = datetime(2026, 1, 1)

invoice_rows = []
payment_rows = []

for i in range(1, NUM_TRANSACTIONS + 1):
    invoice_id = f"INV-{i:04d}"
    payment_id = f"PAY-{i:04d}"
    customer_id = random.choice(customers)

    service_amount = round(random.uniform(75, 2500), 2)

    tax_code = random.choice(list(tax_codes.keys()))
    tax_rate = tax_codes[tax_code]
    tax_amount = round(service_amount * tax_rate, 2)
    invoice_total = round(service_amount + tax_amount, 2)

    invoice_date = start_date + timedelta(days=random.randint(0, 240))
    payment_date = invoice_date + timedelta(days=random.randint(1, 30))

    invoice_rows.append({
        "invoice_id": invoice_id,
        "customer_id": customer_id,
        "service_amount": service_amount,
        "tax_code": tax_code,
        "tax_amount": tax_amount,
        "invoice_total": invoice_total,
        "invoice_date": invoice_date.strftime("%Y-%m-%d"),
        "status": "PAID"
    })

    payment_rows.append({
        "payment_id": payment_id,
        "invoice_id": invoice_id,
        "payment_amount": invoice_total,
        "payment_date": payment_date.strftime("%Y-%m-%d"),
        "payment_method": random.choice(
            ["ACH", "Credit Card", "Bank Transfer"]
        )
    })

invoices = pd.DataFrame(invoice_rows)
payments = pd.DataFrame(payment_rows)

# ---------------------------------------------------------
# Inject controlled data-quality issues
# ---------------------------------------------------------

# 1. Duplicate invoice ID
invoices.loc[26, "invoice_id"] = invoices.loc[25, "invoice_id"]

# 2. Missing payment
payments = payments[payments["invoice_id"] != "INV-0044"].copy()

# 3. Invalid tax code
invoices.loc[62, "tax_code"] = "TX_UNKNOWN"

# 4. Wrong invoice total
invoices.loc[80, "invoice_total"] = round(
    invoices.loc[80, "invoice_total"] + 35.00, 2
)

# 5. Payment amount mismatch
payments.loc[
    payments["invoice_id"] == "INV-0102",
    "payment_amount"
] = payments.loc[
    payments["invoice_id"] == "INV-0102",
    "payment_amount"
] - 20.00

# 6. Payment date before invoice date
invoice_126_date = pd.to_datetime(
    invoices.loc[invoices["invoice_id"] == "INV-0126", "invoice_date"].iloc[0]
)
payments.loc[
    payments["invoice_id"] == "INV-0126",
    "payment_date"
] = (invoice_126_date - timedelta(days=3)).strftime("%Y-%m-%d")

# 7. Invalid customer reference
invoices.loc[
    invoices["invoice_id"] == "INV-0154",
    "customer_id"
] = "CUST-999"

# 8. Duplicate payment ID
payment_183_index = payments.index[
    payments["invoice_id"] == "INV-0183"
][0]

previous_payment_index = payments.index[
    payments["invoice_id"] == "INV-0182"
][0]

payments.loc[
    payment_183_index,
    "payment_id"
] = payments.loc[
    previous_payment_index,
    "payment_id"
]

# ---------------------------------------------------------
# Create customer master
# ---------------------------------------------------------

customer_master = pd.DataFrame({
    "customer_id": customers,
    "customer_name": [f"Customer {i:03d}" for i in range(1, 61)],
    "account_status": [
        random.choice(["Active", "Active", "Active", "Review"])
        for _ in range(60)
    ]
})

# ---------------------------------------------------------
# Save files
# ---------------------------------------------------------

invoices.to_csv(
    "data/raw/invoices_raw.csv",
    index=False
)

payments.to_csv(
    "data/raw/payments_raw.csv",
    index=False
)

customer_master.to_csv(
    "data/raw/customers_master.csv",
    index=False
)

# Ground-truth file for validating our validator later
known_issues = pd.DataFrame([
    {
        "issue_id": "ISS-001",
        "record": "INV-0027",
        "issue_type": "Duplicate Invoice ID"
    },
    {
        "issue_id": "ISS-002",
        "record": "INV-0044",
        "issue_type": "Missing Payment"
    },
    {
        "issue_id": "ISS-003",
        "record": "INV-0063",
        "issue_type": "Invalid Tax Code"
    },
    {
        "issue_id": "ISS-004",
        "record": "INV-0081",
        "issue_type": "Incorrect Invoice Total"
    },
    {
        "issue_id": "ISS-005",
        "record": "INV-0102",
        "issue_type": "Payment Amount Mismatch"
    },
    {
        "issue_id": "ISS-006",
        "record": "INV-0126",
        "issue_type": "Payment Date Before Invoice Date"
    },
    {
        "issue_id": "ISS-007",
        "record": "INV-0154",
        "issue_type": "Invalid Customer Reference"
    },
    {
        "issue_id": "ISS-008",
        "record": "PAY-0182",
        "issue_type": "Duplicate Payment ID"
    }
])

known_issues.to_csv(
    "data/raw/known_issues.csv",
    index=False
)

print("Synthetic dataset created successfully.")
print()
print(f"Invoices: {len(invoices)}")
print(f"Payments: {len(payments)}")
print(f"Customers: {len(customer_master)}")
print(f"Known injected issues: {len(known_issues)}")
print()
print("Created:")
print("  data/raw/invoices_raw.csv")
print("  data/raw/payments_raw.csv")
print("  data/raw/customers_master.csv")
print("  data/raw/known_issues.csv")
