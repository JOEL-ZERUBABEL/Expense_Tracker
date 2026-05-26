from fastapi import Depends
from sqlalchemy.orm import Session
from sklearn.linear_model import LinearRegression
import numpy as np

from database import session
from models import Expense_data

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def predict_expense_logic(db: Session):

    data = db.query(Expense_data).all()

    if len(data) < 2:
        return {
            "message": "not enough data"
        }

    months = []
    expenses = []

    for i in data:
        months.append([i.month])
        expenses.append(i.expense)

    x = np.array(months)
    y = np.array(expenses)

    model = LinearRegression()
    model.fit(x, y)

    next_month = max([i.month for i in data]) + 1

    prediction = model.predict([[next_month]])

    return {
        "next_month": next_month,
        "predicted_expense": round(prediction[0], 2),
        "message": "prediction generated successfully"
    }