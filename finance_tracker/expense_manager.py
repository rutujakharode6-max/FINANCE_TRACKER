import datetime
from typing import List, Dict, Optional, Any
from finance_tracker.expense import Expense

class NotFoundError(Exception): pass

class ExpenseManager:
    def __init__(self): self.expenses: List[Expense] = []
        
    def add_expense(self, expense: Expense) -> None: self.expenses.append(expense)
        
    def remove_expense_by_id(self, expense_id: str) -> None:
        for idx, expense in enumerate(self.expenses):
            if expense.id == expense_id:
                del self.expenses[idx]
                return
        raise NotFoundError(f"Expense with id '{expense_id}' not found.")
        
    def search(self, text: str) -> List[Expense]:
        t = text.lower()
        return [e for e in self.expenses if t in e.category.lower() or t in e.description.lower() or any(t in tag.lower() for tag in e.tags)]
        
    def filter_by_date_range(self, start: str, end: str) -> List[Expense]:
        s, e = datetime.date.fromisoformat(start), datetime.date.fromisoformat(end)
        return [exp for exp in self.expenses if s <= datetime.date.fromisoformat(exp.date) <= e]
        
    def filter_by_category(self, category: str) -> List[Expense]:
        c = str(category).strip().title()
        return [exp for exp in self.expenses if exp.category == c]
        
    def filter_by_amount(self, min_amount: float, max_amount: float) -> List[Expense]:
        return [exp for exp in self.expenses if min_amount <= exp.amount <= max_amount]
        
    def monthly_grouping(self, year: int, month: int) -> List[Expense]:
        return [e for e in self.expenses if datetime.date.fromisoformat(e.date).year == year and datetime.date.fromisoformat(e.date).month == month]
        
    def category_totals(self, year: Optional[int] = None, month: Optional[int] = None) -> Dict[str, float]:
        t: Dict[str, float] = {}
        for exp in self.expenses:
            exp_date = datetime.date.fromisoformat(exp.date)
            if year is not None and exp_date.year != year: continue
            if month is not None and exp_date.month != month: continue
            t[exp.category] = t.get(exp.category, 0.0) + exp.amount
        return t
        
    def to_dict_list(self) -> List[Dict[str, Any]]: return [exp.to_dict() for exp in self.expenses]
        
    def from_dict_list(self, data: List[Dict[str, Any]]) -> None:
        self.expenses = []
        for item in data: self.expenses.append(Expense.from_dict(item))
