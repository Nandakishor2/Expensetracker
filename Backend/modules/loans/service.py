import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Loans
from .repository import Loan_Repository
from .responses import (
    Create_Loan_Response,
    Delete_Loan_Response,
    Get_Loan_Details_Response,
    Update_Loan_Status_Response,
)
from .schema import Create_Loan, Update_Loan


async def handle_get_loans(
    request: PaginationParameters, db: AsyncSession
) -> Get_Loan_Details_Response:
    try:
        repository = Loan_Repository(db=db)
        items = await repository.get_loans(request=request)
        return Get_Loan_Details_Response(
            message="Loan details fetched.",
            status_code=200,
            loans=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching loans: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching loans: %s", request)
        raise


async def handle_get_loan_by_id(
    loan_id: UUID, db: AsyncSession
) -> Get_Loan_Details_Response:
    try:
        repository = Loan_Repository(db=db)
        item = await repository.get_loan_by_id(loan_id=loan_id)
        return Get_Loan_Details_Response(
            message="Loan details fetched.",
            status_code=200,
            loan=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching loan with id %s", loan_id)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching loan with id %s", loan_id)
        raise


async def handle_create_loan(
    request_body: Create_Loan, db: AsyncSession
) -> Create_Loan_Response:
    try:
        repository = Loan_Repository(db=db)
        entity_instance = Loans(**request_body.model_dump())
        item = await repository.create_loan(request=entity_instance)
        return Create_Loan_Response(
            message="Loan created successfully.",
            status_code=200,
            loan=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while creating loan with body: %s", request_body)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while creating loan with body: %s", request_body)
        raise


async def handle_update_loan(
    loan_id: UUID, request_body: Update_Loan, db: AsyncSession
) -> Update_Loan_Status_Response:
    try:
        repository = Loan_Repository(db=db)
        item = await repository.update_loan(loan_id, request_body)
        return Update_Loan_Status_Response(
            message="Loan is updated",
            status_code=200,
            loan=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while updating loan with id %s: %s", loan_id, request_body)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating loan with id %s: %s", loan_id, request_body
        )
        raise


async def handle_delete_loan(
    loan_id: UUID, db: AsyncSession
) -> Delete_Loan_Response:
    try:
        repository = Loan_Repository(db=db)
        await repository.delete_loan(loan_id)
        return Delete_Loan_Response(
            message="Loan is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error("Database error while deleting loan with id %s", loan_id)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while deleting loan with id %s", loan_id)
        raise
