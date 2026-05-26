import matplotlib.pyplot as plt
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from models import Expense_data

def generate_graph(db: Session):

    data = db.query(Expense_data).all()

    months = []
    expenses = []

    for i in data:
        months.append(i.month)
        expenses.append(i.expense)

    plt.figure(figsize=(8,5))
    plt.plot(months, expenses, marker='o')

    plt.title('Expense Details')
    plt.xlabel('Months')
    plt.ylabel('Expenses')

    plt.savefig('static/expense_chart.png')

    return 'static/expense_chart.png'