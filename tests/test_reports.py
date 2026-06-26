import unittest
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.expense import Expense
from finance_tracker import reports

class TestReports(unittest.TestCase):
    def test_monthly_summary(self):
        manager = ExpenseManager()
        manager.add_expense(Expense("2023-10-15", 10.0, "Test"))
        manager.add_expense(Expense("2023-10-16", 20.0, "Test"))
        
        summary = reports.monthly_summary(manager, 2023, 10)
        self.assertIn("Total: $30.00", summary)
