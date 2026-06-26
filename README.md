# Personal Finance Tracker

A robust, terminal-based Personal Finance Tracker written completely in Python using only the standard library.

## Project Structure
```
week4-finance-tracker/
│── finance_tracker/        # Core package
│ ├── expense.py            # Expense dataclass and validation
│ ├── expense_manager.py    # Logic for managing, filtering, and searching expenses
│ ├── file_handler.py       # Atomic file operations and backups
│ ├── reports.py            # ASCII chart generation and monthly analytics
│ ├── main.py               # CLI Application
│ └── utils.py              # Shared utilities
│── data/                   # Storage for JSON and CSV exports
│── tests/                  # Unit tests for the application
│── requirements.txt        # Dependencies
│── README.md               # Documentation
│── .gitignore              # Git ignore rules
└── run.py                  # Entry point to run the application
```

## Features
- **Add Expenses**: Track date, amount, category, description, and custom tags.
- **Robust Validation**: Ensures positive amounts, valid dates, and length constraints.
- **Reporting**: Generates beautiful ASCII bar charts for category breakdowns and trends.
- **Backups**: Automatically backup your JSON storage locally.
- **No Dependencies**: Relies solely on Python's built-in standard libraries.

## How to Run

1. Ensure you have Python 3.9+ installed.
2. From the root directory (`week4-finance-tracker`), simply run:

```bash
python run.py
```

## Running Tests

To verify the integrity of the core logic, you can run the suite of automated unit tests:

```bash
python -m unittest discover tests
```
