from pydantic import BaseModel

class Expense_Tracker(BaseModel):
    title:str
    expense:int
    month:int 
    date:int
    month_budget:int    
class Create_Expense_Tracker(Expense_Tracker):
    pass 

class Tracker(Expense_Tracker):
    id:int
    class Config:
        class Config:
            from_attributes=True
