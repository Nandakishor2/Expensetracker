import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
# from modules.pubsub.connection import connect_pubsub,disconnect_pubsub

from connections.postgres import close_database, ping_database
from exceptions.base import Base_Application_Exception
from modules.accounts.api import account_router
from modules.counter_party.api import counter_party_router
from modules.credit_cards.api import credit_card_router
from modules.gmail_transaction.api import gmail_transaction_router
from modules.investments.api import investment_router
from modules.journal_entries.api import journal_entry_router
from modules.ledger.api import ledger_account_router
from modules.loans.api import loan_router
from modules.postings.api import posting_router
from modules.raw_transactions.api import raw_transaction_router

# Configure logging format and level so DB ping and app logs are cleanly visible in console
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("main")


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting application lifespan...")
    subscriber = None
    streaming_pull_future = None
    try:
        await ping_database()
        # subscriber, streaming_pull_future = connect_pubsub()
        # logger.info("Startup checks passed. Ready to serve requests.")
        yield
    finally:
        logger.info("Application shutdown initiated...")
        # if subscriber is not None and streaming_pull_future is not None:
        #     disconnect_pubsub(subscriber, streaming_pull_future)
        # close_worker_database()
        await close_database()
        logger.info("Application shutdown completed.")


app = FastAPI(title="Expense Tracker API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(Base_Application_Exception)
async def application_exception_handler(
    request: Request, exc: Base_Application_Exception
) -> JSONResponse:
    return JSONResponse(
        status_code=int(exc.status_code),
        content={
            "message": exc.fe_message,
            "status_code": int(exc.status_code),
            "error_type": exc.error_type.value,
            "details": exc.details,
        },
    )


@app.get("/")
def default():
    return {"message": "Welcome to Expense Tracker API"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


app.include_router(account_router)
app.include_router(credit_card_router)
app.include_router(loan_router)
app.include_router(investment_router)
app.include_router(ledger_account_router)
app.include_router(counter_party_router)
app.include_router(journal_entry_router)
app.include_router(posting_router)
app.include_router(gmail_transaction_router)
app.include_router(raw_transaction_router)
