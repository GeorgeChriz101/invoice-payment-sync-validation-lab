# Data Dictionary

## invoices

| Field | Description |
|---|---|
| invoice_id | Unique invoice identifier |
| customer_id | Customer associated with invoice |
| service_amount | Pre-tax service charge |
| tax_code | Tax classification used by accounting integration |
| tax_amount | Calculated tax amount |
| invoice_total | Service amount plus tax |
| invoice_date | Invoice creation date |
| status | Current invoice status |

## payments

| Field | Description |
|---|---|
| payment_id | Unique payment identifier |
| invoice_id | Invoice associated with payment |
| payment_amount | Amount received |
| payment_date | Date payment was recorded |
| payment_method | Payment channel |

## customers

| Field | Description |
|---|---|
| customer_id | Unique customer identifier |
| customer_name | Simulated customer name |
| account_status | Customer account state |

## validation_exceptions

| Field | Description |
|---|---|
| issue_type | Validation rule that failed |
| record_id | Invoice or payment identifier |
| severity | Operational priority |
| description | Description of detected issue |
| likely_root_cause | Most likely source of failure |
| recommended_action | Suggested troubleshooting action |
