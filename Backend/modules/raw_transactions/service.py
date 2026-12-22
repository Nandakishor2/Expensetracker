import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Raw_Transactions
from .repository import Raw_Transaction_Repository
from .responses import (
    Create_Raw_Transaction_Response,
    Delete_Raw_Transaction_Response,
    Get_Raw_Transaction_Details_Response,
    Update_Raw_Transaction_Status_Response,
)
from .schema import Create_Raw_Transaction, Update_Raw_Transaction


async def handle_get_raw_transactions(
    request: PaginationParameters, db: AsyncSession
) -> Get_Raw_Transaction_Details_Response:
    try:
        repository = Raw_Transaction_Repository(db=db)
        items = await repository.get_raw_transactions(request=request)
        return Get_Raw_Transaction_Details_Response(
            message="Raw transaction details fetched.",
            status_code=200,
            raw_transactions=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching raw transactions: %s", request)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching raw transactions: %s", request
        )
        raise


async def handle_get_raw_transaction_by_id(
    raw_transaction_id: UUID, db: AsyncSession
) -> Get_Raw_Transaction_Details_Response:
    try:
        repository = Raw_Transaction_Repository(db=db)
        item = await repository.get_raw_transaction_by_id(
            raw_transaction_id=raw_transaction_id
        )
        return Get_Raw_Transaction_Details_Response(
            message="Raw transaction details fetched.",
            status_code=200,
            raw_transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching raw transaction with id %s",
            raw_transaction_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching raw transaction with id %s",
            raw_transaction_id,
        )
        raise


async def handle_create_raw_transaction(
    request_body: Create_Raw_Transaction, db: AsyncSession
) -> Create_Raw_Transaction_Response:
    try:
        repository = Raw_Transaction_Repository(db=db)
        entity_instance = Raw_Transactions(**request_body.model_dump())
        item = await repository.create_raw_transaction(request=entity_instance)
        return Create_Raw_Transaction_Response(
            message="Raw transaction created successfully.",
            status_code=200,
            raw_transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating raw transaction with body: %s",
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating raw transaction with body: %s",
            request_body,
        )
        raise


async def handle_update_raw_transaction(
    raw_transaction_id: UUID,
    request_body: Update_Raw_Transaction,
    db: AsyncSession,
) -> Update_Raw_Transaction_Status_Response:
    try:
        repository = Raw_Transaction_Repository(db=db)
        item = await repository.update_raw_transaction(
            raw_transaction_id, request_body
        )
        return Update_Raw_Transaction_Status_Response(
            message="Raw transaction is updated",
            status_code=200,
            raw_transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating raw transaction with id %s: %s",
            raw_transaction_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating raw transaction with id %s: %s",
            raw_transaction_id,
            request_body,
        )
        raise


async def handle_delete_raw_transaction(
    raw_transaction_id: UUID, db: AsyncSession
) -> Delete_Raw_Transaction_Response:
    try:
        repository = Raw_Transaction_Repository(db=db)
        await repository.delete_raw_transaction(raw_transaction_id)
        return Delete_Raw_Transaction_Response(
            message="Raw transaction is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting raw transaction with id %s",
            raw_transaction_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting raw transaction with id %s",
            raw_transaction_id,
        )
        raise
