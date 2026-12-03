# Validation Rules

## 1. Duplicate Invoice ID

Invoice identifiers should uniquely identify a single invoice.

Failure may indicate:
- Duplicate invoice creation
- Integration retry failure
- Source-system duplication

Severity: High

---

## 2. Duplicate Payment ID

Payment identifiers should uniquely identify a single payment.

Failure may indicate:
- Payment synchronization retry
- Duplicate ingestion
- Incorrect source mapping

Severity: High

---

## 3. Missing Payment

An invoice marked as paid should have a matching payment record.

Failure may indicate:
- Failed payment synchronization
- Incomplete accounting-system import
- Missing upstream record

Severity: High

---

## 4. Payment Amount Mismatch

The payment amount should match the invoice total for fully paid invoices.

Failure may indicate:
- Partial payment
- Incorrect invoice amount
- Payment-provider mismatch
- Synchronization failure

Severity: High

---

## 5. Invalid Customer Reference

The invoice customer identifier must exist in the customer master.

Failure may indicate:
- Stale customer reference
- Identifier mapping issue
- Incorrect migration or integration configuration

Severity: Medium

---

## 6. Invalid Payment Date

A payment date should not occur before the invoice date.

Failure may indicate:
- Timestamp mapping issue
- Incorrect timezone/date transformation
- Invalid source data

Severity: Medium

---

## 7. Invalid Tax Code

Tax codes must match supported accounting mappings.

Accepted values:

- TX_STD
- TX_RED
- TX_ZERO

Severity: Medium

---

## 8. Incorrect Invoice Total

Invoice total must equal:

service_amount + tax_amount

Severity: High
