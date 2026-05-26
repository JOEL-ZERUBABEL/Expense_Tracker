from sqlalchemy.orm import Session
from models import Expense_data


def warning_logic(db: Session):

    data = db.query(Expense_data).all()

    total_expense = 0
    total_budget = 0

    for i in data:

        total_expense += i.expense
        total_budget = i.month_budget

    percentage = 0

    if total_budget > 0:
        percentage = (total_expense / total_budget) * 100

    return {
        "total_expense": total_expense,
        "total_budget": total_budget,
        "used_percentage": round(percentage, 2)
    }