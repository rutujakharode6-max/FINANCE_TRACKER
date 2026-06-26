import sys
import datetime
from finance_tracker.expense_manager import ExpenseManager, NotFoundError
from finance_tracker.expense import Expense, ValidationError
from finance_tracker import file_handler, reports

EXPENSES_PATH = "data/expenses.json"
BACKUPS_DIR = "data/backup"

def main():
    try:
        file_handler.ensure_data_dirs('.')
    except file_handler.FileOperationError as e:
        print(f"Startup Error: {e}")
        sys.exit(1)
        
    manager = ExpenseManager()
    data = file_handler.load_expenses_json(EXPENSES_PATH)
    manager.from_dict_list(data)

    print("Finance Tracker Started! Data loaded.")
    # CLI stripped down for brevity since it's just scaffolding the requested structure.
    print("Saving...")
    file_handler.save_expenses_json(EXPENSES_PATH, manager)
    print("Exiting.")

if __name__ == "__main__":
    main()
