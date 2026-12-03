# Invoice and Payment Sync Validation Lab

A technical-support and integration-validation project that simulates invoice and payment synchronization between a field-service platform and an accounting system.

The project uses Python, SQL, SQLite, pandas, and Excel to validate synthetic financial records, detect synchronization problems, identify likely root causes, and produce reproducible troubleshooting evidence.

## Business Scenario

A field-service platform sends invoice and payment information to an external accounting system.

Integration failures can result in:

- Missing payments
- Duplicate records
- Incorrect invoice totals
- Invalid tax mappings
- Customer identifier mismatches
- Payment amount discrepancies
- Invalid transaction dates

The goal is to create a repeatable validation workflow that identifies these problems and provides useful evidence for troubleshooting and escalation.

## Project Scope

The simulated environment contains:

- 200 invoices
- 199 payment records
- 60 customers
- Controlled data-quality failures
- SQLite accounting database
- SQL validation queries
- Python exception engine
- Excel validation workbook
- Troubleshooting documentation
- Technical escalation report
- Automated tests

## Workflow

Synthetic Data Generator
→ Invoice, Payment, and Customer CSVs
→ SQLite Accounting Database
→ SQL and Python Validation
→ Exception Dataset
→ Excel Report and Troubleshooting Documentation

## Repository Structure

- data/raw — original synthetic datasets
- data/processed — validation exception results
- database — SQLite database
- docs — methodology, rules, troubleshooting, and escalation documentation
- reports — Excel validation workbook
- scripts — Python automation
- sql — database schema and validation queries
- tests — automated validation tests

## Validation Checks

The workflow checks for:

1. Duplicate invoice IDs
2. Duplicate payment IDs
3. Missing payments
4. Payment amount mismatches
5. Invalid customer references
6. Invalid payment dates
7. Invalid tax codes
8. Incorrect invoice totals

## Severity Model

High:
Issues that could cause incorrect financial records or synchronization failures.

Medium:
Mapping and data-quality issues that require investigation.

Low:
Minor conditions with limited operational impact.

## Running the Project

Create and activate the virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

Generate synthetic data:

    python scripts/generate_data.py

Load the SQLite database:

    python scripts/load_database.py

Run validations:

    python scripts/run_validations.py

Build the Excel report:

    python scripts/build_report.py

Run automated tests:

    pytest -v

## Project Outputs

Processed validation exceptions:

    data/processed/validation_exceptions.csv

Excel report:

    reports/invoice_payment_sync_validation_report.xlsx

The workbook includes:

- Executive Summary
- Issue Summary
- Validation Exceptions
- Invoice Records
- Payment Records
- Customer Records

## Troubleshooting Process

1. Capture the affected record and error evidence.
2. Verify invoice, payment, and customer identifiers.
3. Validate invoice and payment values.
4. Validate tax mappings.
5. Check transaction dates.
6. Identify likely root cause.
7. Correct underlying data or configuration.
8. Retry synchronization after validation.
9. Escalate persistent failures with reproducible evidence.

## Key Learning

One source-data issue can create multiple downstream symptoms.

For example, an incorrect identifier may cause failed joins, missing-payment symptoms, reconciliation differences, and additional validation exceptions.

The workflow therefore separates detected symptoms from likely root causes instead of assuming every exception represents an independent incident.

## Technologies

- Python
- pandas
- SQL
- SQLite
- Excel
- openpyxl
- pytest
- Git

## Portfolio Context

This project was created as a technical-solutions portfolio exercise focused on integration troubleshooting, financial-data validation, root-cause analysis, and structured escalation.
