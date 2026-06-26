import datetime
from typing import List, Tuple

def ascii_bar_chart(items: List[Tuple[str, float]], width: int = 40) -> str:
    if not items: return "No data available."
    max_val = max((val for _, val in items), default=0.0)
    if max_val == 0: return "\n".join(f"{label}: 0.00 |" for label, _ in items)
    lines = []
    max_label_len = max((len(label) for label, _ in items), default=0)
    for label, val in items:
        bar_len = int((val / max_val) * width) if val > 0 else 0
        lines.append(f"{label:<{max_label_len}} | ${val:>9.2f} | " + "█" * bar_len)
    return "\n".join(lines)

def monthly_summary(manager, year: int, month: int) -> str:
    expenses = manager.monthly_grouping(year, month)
    h = f"--- Monthly Summary ({year}-{month:02d}) ---"
    if not expenses: return f"{h}\nNo expenses recorded."
    total = sum(e.amount for e in expenses)
    count = len(expenses)
    return f"{h}\nTotal: ${total:.2f}\nAvg: ${total/count:.2f}"

def category_breakdown(manager, year: int, month: int) -> str:
    h = f"--- Category Breakdown ({year}-{month:02d}) ---"
    totals = manager.category_totals(year=year, month=month)
    if not totals: return f"{h}\nNo expenses recorded."
    sorted_totals = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    return f"{h}\n{ascii_bar_chart(sorted_totals)}"

def _get_previous_month(year: int, month: int) -> Tuple[int, int]:
    return (year - 1, 12) if month == 1 else (year, month - 1)

def trend_last_n_months(manager, year: int, month: int, n: int = 6) -> str:
    h = f"--- Spending Trend (Last {n} Months) ---"
    current_year, current_month = year, month
    trend_data = []
    for _ in range(n):
        expenses = manager.monthly_grouping(current_year, current_month)
        trend_data.append((f"{current_year}-{current_month:02d}", sum(e.amount for e in expenses)))
        current_year, current_month = _get_previous_month(current_year, current_month)
    trend_data.reverse()
    return f"{h}\n{ascii_bar_chart(trend_data)}"
