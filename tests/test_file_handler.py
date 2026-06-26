import unittest
import os
import tempfile
from finance_tracker import file_handler
from finance_tracker.expense_manager import ExpenseManager
from finance_tracker.expense import Expense

class TestFileHandler(unittest.TestCase):
    def test_save_and_load(self):
        manager = ExpenseManager()
        manager.add_expense(Expense("2023-10-15", 10.0, "Test"))
        
        with tempfile.TemporaryDirectory() as tmpdirname:
            filepath = os.path.join(tmpdirname, "expenses.json")
            file_handler.save_expenses_json(filepath, manager)
            
            self.assertTrue(os.path.exists(filepath))
            loaded = file_handler.load_expenses_json(filepath)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["amount"], 10.0)
