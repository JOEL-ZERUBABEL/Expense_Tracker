from sqlalchemy import Column,Integer,String
from database import Base

class Expense_data(Base):
    __tablename__='expenses'
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String,nullable=False)
    expense=Column(Integer,index=True)
    month=Column(Integer,index=True)
    date=Column(Integer,index=True)
    month_budget=Column(Integer,index=True)
    


