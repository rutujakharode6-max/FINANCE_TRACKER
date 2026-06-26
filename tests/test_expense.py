import unittest
from finance_tracker.expense import Expense, ValidationError

class TestExpense(unittest.TestCase):
    def test_valid_expense(self):
        exp = Expense(date="2023-10-15", amount=150.50, category="Groceries", description="Test")
        self.assertEqual(exp.amount, 150.50)
        self.assertEqual(exp.category, "Groceries")
        self.assertEqual(exp.date, "2023-10-15")
        
    def test_invalid_amount(self):
        with self.assertRaises(ValidationError):
            Expense(date="2023-10-15", amount=-50.0, category="Food")
            
    def test_invalid_date(self):
        with self.assertRaises(ValidationError):
            Expense(date="2023/10/15", amount=50.0, category="Food")
