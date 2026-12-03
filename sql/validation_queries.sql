-- ============================================================
-- 1. DUPLICATE INVOICE IDS
-- ============================================================

SELECT
    invoice_id,
    COUNT(*) AS occurrence_count
FROM invoices
GROUP BY invoice_id
HAVING COUNT(*) > 1;


-- ============================================================
-- 2. DUPLICATE PAYMENT IDS
-- ============================================================

SELECT
    payment_id,
    COUNT(*) AS occurrence_count
FROM payments
GROUP BY payment_id
HAVING COUNT(*) > 1;


-- ============================================================
-- 3. MISSING PAYMENTS
-- ============================================================

SELECT
    i.invoice_id,
    i.customer_id,
    i.invoice_total
FROM invoices i
LEFT JOIN payments p
    ON i.invoice_id = p.invoice_id
WHERE p.invoice_id IS NULL;


-- ============================================================
-- 4. PAYMENT AMOUNT MISMATCHES
-- ============================================================

SELECT
    i.invoice_id,
    i.invoice_total,
    p.payment_amount,
    ROUND(i.invoice_total - p.payment_amount, 2) AS difference
FROM invoices i
JOIN payments p
    ON i.invoice_id = p.invoice_id
WHERE ABS(i.invoice_total - p.payment_amount) > 0.01;


-- ============================================================
-- 5. INVALID CUSTOMER REFERENCES
-- ============================================================

SELECT
    i.invoice_id,
    i.customer_id
FROM invoices i
LEFT JOIN customers c
    ON i.customer_id = c.customer_id
WHERE c.customer_id IS NULL;


-- ============================================================
-- 6. PAYMENT DATE BEFORE INVOICE DATE
-- ============================================================

SELECT
    i.invoice_id,
    i.invoice_date,
    p.payment_date
FROM invoices i
JOIN payments p
    ON i.invoice_id = p.invoice_id
WHERE DATE(p.payment_date) < DATE(i.invoice_date);


-- ============================================================
-- 7. INVALID TAX CODES
-- ============================================================

SELECT
    invoice_id,
    tax_code
FROM invoices
WHERE tax_code NOT IN (
    'TX_STD',
    'TX_RED',
    'TX_ZERO'
);


-- ============================================================
-- 8. INVOICE TOTAL MISMATCHES
-- ============================================================

SELECT
    invoice_id,
    service_amount,
    tax_amount,
    invoice_total,
    ROUND(service_amount + tax_amount, 2) AS expected_total
FROM invoices
WHERE ABS(
    invoice_total - ROUND(service_amount + tax_amount, 2)
) > 0.01;
