from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from Exceptions.handlers import expenseExceptionHandler,genericExceptionHandler
from Exceptions.Base import ExpenseTrackerException
from API.Accounts import accountRouter
from API.People import peopleRouter
from API.CreditHistory import creditHistoryRouter
from API.Bills import billRouter
from API.IncomeSource import incomeSourceRouter
from API.Schedules import scheduleRouter
from API.Transactions import transactionRouter

from Connections.MongoDB import getMongoDBConnection,initializeConnection,closeConnection
from API.Loans import loanRouter
from API.Categories import categoryRouter

from typing import AsyncGenerator
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app :FastAPI):
    await initializeConnection()

    yield

    await closeConnection()


app = FastAPI(lifespan=lifespan)

app.add_exception_handler(ExpenseTrackerException , expenseExceptionHandler)
app.add_exception_handler(Exception , genericExceptionHandler)

orgins = [
    "http://localhost:5173"
]



app.add_middleware(
    CORSMiddleware,
    allow_origins = orgins,
    allow_methods = ["*"],
    allow_headers = ["*"],
    allow_credentials = True,
)


@app.get("/")
def default():
    return{
        "message" : "Welcome to Expense Tracker"
    }
    
@app.get("/healthCheck")
def healthCheck():
    return{
        "status" : "OK"
    }

app.include_router(accountRouter)
app.include_router(peopleRouter)
app.include_router(loanRouter)
app.include_router(categoryRouter)
app.include_router(creditHistoryRouter)
app.include_router(incomeSourceRouter)
app.include_router(billRouter)
app.include_router(scheduleRouter)
app.include_router(transactionRouter)