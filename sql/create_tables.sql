DROP TABLE IF EXISTS invoices;
DROP TABLE IF EXISTS payments;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id TEXT,
    customer_name TEXT,
    account_status TEXT
);

CREATE TABLE invoices (
    invoice_id TEXT,
    customer_id TEXT,
    service_amount REAL,
    tax_code TEXT,
    tax_amount REAL,
    invoice_total REAL,
    invoice_date TEXT,
    status TEXT
);

CREATE TABLE payments (
    payment_id TEXT,
    invoice_id TEXT,
    payment_amount REAL,
    payment_date TEXT,
    payment_method TEXT
);
