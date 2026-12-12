import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Gmail_Transaction
from .repository import Gmail_Transaction_Repository
from .responses import (
    Create_Gmail_Transaction_Response,
    Delete_Gmail_Transaction_Response,
    Get_Gmail_Transaction_Details_Response,
    Update_Gmail_Transaction_Status_Response,
)
from .schema import Create_Gmail_Transaction, Update_Gmail_Transaction


async def handle_get_gmail_transactions(
    request: PaginationParameters, db: AsyncSession
) -> Get_Gmail_Transaction_Details_Response:
    try:
        repository = Gmail_Transaction_Repository(db=db)
        items = await repository.get_gmail_transactions(request=request)
        return Get_Gmail_Transaction_Details_Response(
            message="Gmail transaction details fetched.",
            status_code=200,
            gmail_transactions=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching gmail transactions: %s", request)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching gmail transactions: %s", request
        )
        raise


async def handle_get_gmail_transaction_by_id(
    gmail_transaction_id: UUID, db: AsyncSession
) -> Get_Gmail_Transaction_Details_Response:
    try:
        repository = Gmail_Transaction_Repository(db=db)
        item = await repository.get_gmail_transaction_by_id(
            gmail_transaction_id=gmail_transaction_id
        )
        return Get_Gmail_Transaction_Details_Response(
            message="Gmail transaction details fetched.",
            status_code=200,
            gmail_transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching gmail transaction with id %s",
            gmail_transaction_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching gmail transaction with id %s",
            gmail_transaction_id,
        )
        raise


async def handle_create_gmail_transaction(
    request_body: Create_Gmail_Transaction, db: AsyncSession
) -> Create_Gmail_Transaction_Response:
    try:
        repository = Gmail_Transaction_Repository(db=db)
        entity_instance = Gmail_Transaction(**request_body.model_dump())
        item = await repository.create_gmail_transaction(request=entity_instance)
        return Create_Gmail_Transaction_Response(
            message="Gmail transaction created successfully.",
            status_code=200,
            gmail_transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating gmail transaction with body: %s",
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating gmail transaction with body: %s",
            request_body,
        )
        raise


async def handle_update_gmail_transaction(
    gmail_transaction_id: UUID,
    request_body: Update_Gmail_Transaction,
    db: AsyncSession,
) -> Update_Gmail_Transaction_Status_Response:
    try:
        repository = Gmail_Transaction_Repository(db=db)
        item = await repository.update_gmail_transaction(
            gmail_transaction_id, request_body
        )
        return Update_Gmail_Transaction_Status_Response(
            message="Gmail transaction is updated",
            status_code=200,
            gmail_transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating gmail transaction with id %s: %s",
            gmail_transaction_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating gmail transaction with id %s: %s",
            gmail_transaction_id,
            request_body,
        )
        raise


async def handle_delete_gmail_transaction(
    gmail_transaction_id: UUID, db: AsyncSession
) -> Delete_Gmail_Transaction_Response:
    try:
        repository = Gmail_Transaction_Repository(db=db)
        await repository.delete_gmail_transaction(gmail_transaction_id)
        return Delete_Gmail_Transaction_Response(
            message="Gmail transaction is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting gmail transaction with id %s",
            gmail_transaction_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting gmail transaction with id %s",
            gmail_transaction_id,
        )
        raise
