import csv

from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from models import Expense_data


def create_csv(db: Session):

    data = db.query(Expense_data).all()

    with open('expenses.csv', 'w', newline='') as file:

        writer = csv.writer(file)

        writer.writerow([
            'id',
            'title',
            'expense',
            'month',
            'date',
            'month_budget'
        ])

        for i in data:

            writer.writerow([
                i.id,
                i.title,
                i.expense,
                i.month,
                i.date,
                i.month_budget
            ])

    return 'expenses.csv'