# Invoice and Payment Sync Troubleshooting Guide

## Purpose

This guide provides a repeatable process for investigating invoice and payment synchronization failures.

## Step 1 — Identify the Failed Record

Capture:

- Invoice ID
- Payment ID if available
- Customer ID
- Error message
- Timestamp
- Source system
- Destination system

Do not modify the record before collecting evidence.

## Step 2 — Verify Identifier Mapping

Confirm that:

- Invoice ID exists
- Customer ID exists
- Payment references the correct invoice
- IDs are not duplicated

If identifiers differ between systems, determine where the mapping changed.

## Step 3 — Validate Invoice Values

Confirm:

- Service amount
- Tax code
- Tax amount
- Invoice total

Expected calculation:

Invoice Total = Service Amount + Tax Amount

## Step 4 — Validate Payment Information

Check:

- Payment exists
- Payment amount matches invoice total
- Payment ID is unique
- Payment date is valid
- Payment method is recognized

## Step 5 — Review Tax Mapping

Confirm that the tax code is supported by the accounting integration.

Unsupported tax mappings should be corrected before attempting synchronization again.

## Step 6 — Review Dates

Check that:

- Invoice date is valid
- Payment date occurs after or on the invoice date
- No transformation or timezone issue changed the date

## Step 7 — Determine Root Cause

Common root causes include:

- Duplicate synchronization requests
- Invalid identifier mapping
- Missing source data
- Incorrect tax configuration
- Payment synchronization failure
- Calculation differences
- Incorrect timestamps

## Step 8 — Retry Only After Validation

Avoid repeatedly retrying a failed synchronization without identifying the root cause.

Repeated retries can create duplicate records.

## Step 9 — Escalate When Necessary

Escalate when:

- Data is correct but the integration continues to fail
- Multiple customers are affected
- Duplicate financial records were created
- Production financial values may be incorrect
- The issue requires source-code or infrastructure changes

Include reproducible evidence with the escalation.
