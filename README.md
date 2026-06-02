# E-commerce Returns & Refund Processing Engine

## Overview

This project is a Python-based refund processing system that validates return requests, calculates refund amounts according to business rules, and generates reports for return management.

The application processes order and return transaction data from CSV files and determines whether returns are approved, rejected, or late.

---

## Objective

Build a system to:

- Process return requests
- Validate return records
- Calculate refunds
- Generate reports
- Handle invalid orders and dates
- Produce summary statistics

---

## Input Files

### orders.csv

Contains order information.

| Column | Description |
|----------|-------------|
| order_id | Unique order identifier |
| customer_id | Customer identifier |
| order_date | Date order was placed |
| order_amount | Order value |

### returns.csv

Contains return requests.

| Column | Description |
|----------|-------------|
| return_id | Return transaction ID |
| order_id | Associated order |
| return_date | Return request date |
| reason | Return reason |

---

## Business Rules

### Return Window

- Returns within 7 days of order date → FULL REFUND
- Returns after 7 days → NO REFUND

### Damaged Products

- DAMAGED products receive FULL REFUND regardless of return date

### Validation Rules

- Invalid order_id → REJECTED
- Invalid return_date → REJECTED

### Status Values

| Status | Description |
|----------|-------------|
| APPROVED | Refund approved |
| REJECTED | Invalid order/date |
| LATE | Return after allowed window |

---

## Project Structure

```text
ecommerce-returns-refund-engine/
│
├── data/
│   ├── orders.csv
│   └── returns.csv
│
├── outputs/
│   ├── refund_report.csv
│   └── return_summary.json
│
├── src/
│   └── refund_engine.py
│
├── tests/
│   └── test_refund_engine.py
│
├── requirements.txt
└── README.md
```

---

## Installation

Clone repository:

```bash
git clone <repository-url>
cd ecommerce-returns-refund-engine
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

Execute:

```bash
python src/refund_engine.py
```

The application will:

1. Read orders.csv
2. Read returns.csv
3. Validate return requests
4. Calculate refunds
5. Generate output reports

---

## Generated Outputs

### refund_report.csv

Contains processed return records.

Example:

| return_id | order_id | reason | order_amount | refund_amount | status |
|------------|-----------|---------|---------------|---------------|---------|
| R001 | O001 | DAMAGED | 1200 | 1200 | APPROVED |
| R002 | O002 | SIZE_ISSUE | 900 | 0 | LATE |

---

### return_summary.json

Example:

```json
{
    "approved_returns": 3,
    "rejected_returns": 2,
    "late_returns": 1,
    "total_refund_amount": 4200
}
```

---

## Running Unit Tests

Run all tests:

```bash
python -m unittest discover tests
```

---

## Test Cases Covered

### test_invalid_order_rejected

Verifies invalid orders are rejected.

### test_invalid_date_rejected

Verifies invalid return dates are rejected.

### test_full_refund_within_window

Checks full refund is provided within return window.

### test_late_return_no_refund

Ensures late returns receive no refund.

### test_damaged_full_refund

Ensures damaged products always receive full refund.

### test_refund_calculation

Validates refund amount calculation.

---

## Coverage Report

Generate coverage:

```bash
coverage run -m unittest discover tests
coverage report -m
```

Generate HTML report:

```bash
coverage html
```

Open:

```text
htmlcov/index.html
```

Expected Coverage:

```text
95% - 100%
```

---

## Technologies Used

- Python 3.x
- Pandas
- JSON
- unittest
- coverage.py

---

## Sample Workflow

```text
Orders CSV
      │
      ▼
Returns CSV
      │
      ▼
Validation
      │
      ▼
Refund Calculation
      │
      ▼
Status Assignment
(APPROVED / REJECTED / LATE)
      │
      ▼
Generate Reports
```

---

## Author

Mayank K

User Story 17 – E-commerce Returns & Refund Processing Engine