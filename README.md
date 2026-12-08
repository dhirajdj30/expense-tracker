# Personal Expense & Budget Analyzer

MCA Semester I Mini-Project built as a modular Python package using only the Python Standard Library.

## Overview

The **Personal Expense & Budget Analyzer** is a command-line application for recording daily expenses, setting monthly category budgets, monitoring overspending alerts, and generating summary reports. All data is persisted locally as JSON files, with support for exporting CSV spreadsheets and formatted text reports.

### Key Features
* **Expense Management:** Add, view (with category filtering), and delete expenses by ID.
* **Input Validation:** Validates positive numeric amounts, `YYYY-MM-DD` dates, and non-empty categories via custom exceptions.
* **Category Budgets & Alerts:** Configure monthly spending limits per category; automatically warns at >= 80% usage and alerts when over budget.
* **Analytics & Reporting:** Calculates total spend, category-wise breakdown with percentage shares, and top expenses (filterable by `YYYY-MM`).
* **Persistent Storage & Exports:** Saves data to `data/expenses.json` and `data/budgets.json`, and exports `data/expenses.csv` and `data/summary_report.txt`.

## Project Structure

```text
expense-tracker/
├── main.py                  # Application entry point
├── README.md                # Setup and usage guide
├── expense_tracker/
│   ├── __init__.py          # Package exports
│   ├── exceptions.py        # Custom validation & budget exceptions
│   ├── models.py            # Expense model & input validators
│   ├── storage.py           # JSON/CSV persistence & report export
│   ├── analytics.py         # Category totals, top expenses & budget alerts
│   └── cli.py               # Dictionary-dispatch CLI menu
└── tests/
    ├── __init__.py
    └── test_tracker.py      # Unit tests
```

## Setup Instructions

### Prerequisites
* **Python 3.10+** installed and available on your PATH (`python3 --version`).
* **Git** installed (`git --version`) if cloning from a repository.
* No external third-party packages are required; the project uses only the Python Standard Library.

### 1. Clone the Repository & Enter the Project Directory
```bash
git clone https://github.com/dhirajdj30/expense-tracker.git
cd expense-tracker
```

### 2. Create and Activate a Virtual Environment (`venv`)
Using a virtual environment keeps your workspace isolated and ready if you extend the project later.

**On macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**On Windows (Command Prompt / PowerShell):**
```bash
python -m venv .venv
.venv\Scripts\activate
```

Once activated, your terminal prompt will show `(.venv)`. To deactivate later, run:
```bash
deactivate
```

## How to Use

Start the application:
```bash
python main.py
```
*(Or `python3 main.py` if outside a virtual environment.)*

You will see the interactive menu:
```text
Personal Expense and Budget Analyzer

--- Menu ---
1. Add Expense
2. View Expenses
3. Delete Expense
4. Set Category Budget
5. View Monthly Summary & Alerts
6. Export CSV & Summary Report
0. Exit
```

### Menu Walkthrough

1. **Add Expense (`1`)**
   * Enter a category (e.g., `Food`, `Travel`, `Bills`). Categories are normalized to Title Case.
   * Enter a positive numeric amount (e.g., `250.50`).
   * Enter a date in `YYYY-MM-DD` format, or press **Enter** to use today's date.
   * Optionally enter a short description.
   * If a budget is set for that category and spending reaches 80% or exceeds 100%, an alert is shown immediately.

2. **View Expenses (`2`)**
   * Press **Enter** to list all recorded expenses sorted by date (newest first), or type a category name to filter.
   * Each entry prints with its 8-character ID (needed if you want to delete it), e.g.:
     `[a1b2c3d4] 2026-12-08 | Food         |   250.50 | Lunch`

3. **Delete Expense (`3`)**
   * Enter the 8-character expense ID shown in **View Expenses** to remove that entry.

4. **Set Category Budget (`4`)**
   * Enter a category name and a positive monthly spending limit (e.g., `Food` -> `3000`).

5. **View Monthly Summary & Alerts (`5`)**
   * Enter a month in `YYYY-MM` format (e.g., `2026-12`), or press **Enter** for an all-time summary.
   * Displays total entries, total spend, category-wise totals with percentage breakdown, active budget alerts, and the top 3 expenses.

6. **Export CSV & Summary Report (`6`)**
   * Generates `data/expenses.csv` (for Excel/Google Sheets) and `data/summary_report.txt`.

7. **Exit (`0`)**
   * Cleanly exits the application. All changes are already saved automatically in `data/`.

## Data Files

When you add expenses, set budgets, or export reports, a `data/` directory is created automatically inside `expense-tracker/`:
* `data/expenses.json` — Persistent expense records
* `data/budgets.json` — Configured category budget limits
* `data/expenses.csv` — Exported CSV table
* `data/summary_report.txt` — Exported text summary report

## Running Unit Tests

Run the test suite using Python's built-in `unittest` runner:
```bash
python -m unittest discover -s tests -v
```
