# 💰 Personal Finance Tracker

A comprehensive, robust, and beautifully designed personal finance tracking application built completely in Python using only the standard library. This project focuses on deep architectural organization, atomic file handling, and comprehensive reporting.

---

## 📖 Project Overview

The **Personal Finance Tracker** is designed to empower users to take control of their finances through a rich Command Line Interface (CLI). It helps users meticulously manage their expenses, categorize spending, establish budgets, and generate insightful statistical reports.

Built with clean code principles in mind, the application features a modular architecture that cleanly separates data handling, business logic, user interface, and analytics.

---

## ✨ Features

- **Full CRUD Operations:** Add, view, edit (remove), and search expenses with comprehensive data validation.
- **Categorization:** Categorize your expenses (e.g., Food, Transport, Entertainment, Bills) to understand where your money goes.
- **Smart Budgets:** Set and track monthly budgets per category, and view real-time remaining balances.
- **Recurring Expenses:** Define recurring rules (e.g., "Rent on the 1st of every month") and automatically apply them.
- **Atomic File Handling & Backups:** 
  - Uses atomic file replacement techniques to prevent data corruption during unexpected crashes.
  - Automatically creates timestamped backups in the `data/backup/` directory.
- **Resilient Error Recovery:** Gracefully handles missing files, permission errors, and corrupted JSON payloads without crashing.
- **Advanced Reporting:** Generate monthly summaries and beautiful ASCII bar charts visualizing category-wise spending and trend analysis across multiple months.
- **Data Portability:** Export your entire database to CSV format for external analysis in Excel or Google Sheets, and import data seamlessly.

---

## 🚀 Setup Instructions

### Prerequisites
- Python 3.9 or higher is required.
- No external dependencies are needed (`requirements.txt` is empty because we rely 100% on Python's robust standard library).

### Installation & Execution
1. **Clone the repository:**
   ```bash
   git clone https://github.com/rutujakharode6-max/FINANCE_TRACKER.git
   cd week4-finance-tracker
   ```
2. **Run the Application:**
   Execute the entry point script from the root directory:
   ```bash
   python run.py
   ```
3. **Run the Automated Tests:**
   Validate the integrity of the core logic by running the test suite:
   ```bash
   python -m unittest discover tests
   ```

---

## 🏗️ Code Structure & Architecture

The application relies on a strictly modular architecture to separate concerns, making the code highly maintainable and scalable.

```text
week4-finance-tracker/
│── finance_tracker/        # Core Package Module
│ ├── __init__.py           # Package marker
│ ├── expense.py            # Data Model: @dataclass for Expense, featuring built-in validation
│ ├── expense_manager.py    # Business Logic: In-memory state management, searching, and filtering
│ ├── file_handler.py       # Persistence Layer: Atomic JSON saves, backups, and CSV operations
│ ├── reports.py            # Analytics Layer: Statistical calculations and ASCII chart rendering
│ ├── main.py               # Presentation Layer: CLI menus and user interactions
│ └── utils.py              # Shared helper functions
│── data/                   # Data Storage Layer
│ ├── expenses.json         # Primary NoSQL JSON database
│ ├── backup/               # Timestamped automatic JSON backups
│ └── exports/              # Location for generated CSV exports
│── tests/                  # Automated Testing Suite
│ ├── test_expense.py       # Validates instantiation and edge-cases of data models
│ ├── test_file_handler.py  # Validates disk I/O, error handling, and serialization
│ └── test_reports.py       # Validates algorithmic correctness of reporting math
│── requirements.txt        # Empty (Standard Library only)
│── README.md               # You are here!
│── .gitignore              # Ignores sensitive cache and local database files
└── run.py                  # Standard Entry Point
```

---

## 🧠 Technical Details

### Algorithms & Data Structures
- **Data Models:** The application leverages Python's `@dataclass` combined with `__post_init__` hooks to enforce strict schema validation right at the point of instantiation (e.g., verifying dates via `datetime.date.fromisoformat` and ensuring positive float amounts).
- **In-Memory Store:** The `ExpenseManager` acts as an active record collection using `List[Expense]`. It provides fast, Pythonic list comprehensions for searching strings across categories, tags, and descriptions simultaneously.
- **Algorithmic Reporting:** Spending trends and category breakdowns utilize dictionaries (`Dict[str, float]`) for $O(N)$ accumulation of totals, followed by Python's Timsort (`O(N log N)`) to order categories descendingly by spending weight. 
- **ASCII Rendering:** Charting dynamically calculates proportional string lengths relative to a predefined `width` parameter, scaling the `█` character based on `(value / max_value) * width`.

### Atomic Operations & Reliability
- **Atomic Saves:** When persisting data to `expenses.json`, the app writes to a temporary file created via `tempfile.NamedTemporaryFile`, ensuring the write completes entirely before using `shutil.move` to overwrite the live database. This guarantees that power failures do not result in a corrupted JSON payload.

---

## 🧪 Testing Evidence

The project includes an extensive unit test suite built using Python's built-in `unittest` framework.

**Validation Evidence:**
- **Data Integrity:** `test_expense.py` asserts that passing invalid date strings (`"2023/10/15"`) or negative amounts (`-50.0`) correctly triggers a custom `ValidationError`.
- **I/O Safety:** `test_file_handler.py` spins up mock temporary directories to simulate realistic file system constraints, verifying that backups are generated successfully and JSON encodes without issue.
- **Math Verification:** `test_reports.py` initializes mock `ExpenseManager` states to guarantee that averaging, summing, and counting algorithms yield pixel-perfect results before they are ever presented to the user.

---

*Built with ❤️ for the Developers Arena Internship.*
