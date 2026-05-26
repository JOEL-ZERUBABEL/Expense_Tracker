from fastapi import FastAPI, Depends, HTTPException, Request, Form
from sqlalchemy.orm import Session
from logics import warning_logic
from database import session, Base, engine
from models import Expense_data

from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from ml import predict_expense_logic
from analytics import generate_graph
from fastapi.responses import FileResponse

from csv_support import create_csv
from schemas import (
    Tracker,
    Expense_Tracker,
    Create_Expense_Tracker
)

app = FastAPI()

templates = Jinja2Templates(directory="template")

app.mount("/static", StaticFiles(directory="static"), name="static")

Base.metadata.create_all(bind=engine)
def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

#creating data and sending
'''@app.post('/create expense',response_model=Tracker)
def create_expense(expense:Expense_Tracker,db:Session=Depends(get_db)):
    spending=Expense_data(**expense.dict())
    db.add(spending)
    db.commit()
    db.refresh(spending)
    return spending'''

@app.post('/create expense')
def create_expense(title:str=Form(...),expense:int=Form(...),
                   month:int=Form(...),date:int=Form(...),
                   month_budget:int=Form(...),db:Session=Depends(get_db)):

    spending=Expense_data(
        title=title,
        expense=expense,
        month=month,
        date=date,
        month_budget=month_budget
    )

    db.add(spending)
    db.commit()
    db.refresh(spending)
    return {
        'message':'expense created successfully'
    }

#getting data after sending
@app.get('/show data',response_model=list[Tracker])
def getting_expense(db:Session=Depends(get_db)):
    return db.query(Expense_data).all()


@app.get('/amount spend/{detail_of_expense}',response_model=Tracker)
def getting_amount(detail_of_expense:int,db:Session=Depends(get_db)):    
    spending=db.query(Expense_data).filter(Expense_data.id==detail_of_expense).first()
    if not spending:
        raise HTTPException(status_code=404,detail='value not found')
    return spending
    

@app.put('/update spend/{detail_of_expense}',response_model=Tracker)
def update_data(detail_of_expense:int,updated:Create_Expense_Tracker,db:Session=Depends(get_db)):
    spending=db.query(Expense_data).filter(Expense_data.id==detail_of_expense).first()
    
    if not spending:
        raise HTTPException(status_code=404,detail='value not found')
    
    for k,v in updated.dict().items():
        setattr(spending,k,v)
    db.commit()
    db.refresh(spending)
    return spending

@app.get('/show page',response_class=HTMLResponse)
def show_page(request:Request,db:Session=Depends(get_db)):
    data=db.query(Expense_data).all()
    return templates.TemplateResponse(request,
        'show_expense.html',
        {
            'request':request,
            'data':data
        })

@app.get('/create page',response_class=HTMLResponse)
def create_page(request:Request):

    return templates.TemplateResponse(request,
        'create_expense.html',
        {'request':request}
    )

@app.get('/login',response_class=HTMLResponse)
def login(request:Request):
    return templates.TemplateResponse(request,'login.html',{'request':request})

@app.post('/login')
def login_user(username:str=Form(...),password:str=Form(...)):
    if username=='admin' and password=='expense_tracker':
        
        return RedirectResponse(
            url='/dashboard',
            status_code=303
        )

    return {
        'message':'invalid credentials'
    }


@app.get('/dashboard',response_class=HTMLResponse)
def dashboard(
    request:Request,
    db:Session=Depends(get_db)
):

    data=db.query(Expense_data).all()

    total_expense=0

    total_budget=0

    monthly_count=0

    for i in data:

        total_expense+=i.expense

        total_budget=i.month_budget

        monthly_count+=1

    remaining=total_budget-total_expense

    return templates.TemplateResponse(request,
        'dashboard.html',
        {
            'request':request,
            'total_expense':total_expense,
            'total_budget':total_budget,
            'remaining':remaining,
            'monthly_count':monthly_count
        }
    )

@app.get('/search',response_class=HTMLResponse)
def search_expense(

    request:Request,

    keyword:str,

    db:Session=Depends(get_db)
):

    data=db.query(Expense_data).filter(
        Expense_data.title.contains(keyword)
    ).all()


    return templates.TemplateResponse(request,
        'show_expense.html',
        {
            'request':request,
            'data':data
        }
    )



@app.get('/',response_class=HTMLResponse)
def home(request:Request):

    return templates.TemplateResponse(request,
        "index.html",
        {"request":request}
    )

@app.get('/predict')
def predict(db:Session=Depends(get_db)):
    return predict_expense_logic(db)

@app.get('analytics')
def analytics(db:Session=Depends(get_db)):
    path = generate_graph(db)
    return FileResponse(path)

@app.get('/download csv')
def download_csv(db: Session = Depends(get_db)):

    path = create_csv(db)

    return FileResponse(
        path,
        filename='expenses.csv',
        media_type='text/csv'
    )

@app.get('/warning')
def warning(db: Session = Depends(get_db)):
    return warning_logic(db)