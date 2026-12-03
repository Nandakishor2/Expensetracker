import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Transactions
from .repository import Transaction_Repository
from .responses import (
    Create_Transaction_Response,
    Delete_Transaction_Response,
    Get_Transaction_Details_Response,
    Update_Transaction_Status_Response,
    Create_Multiple_Transaction_Response
)
from .schema import Create_Transaction, Update_Transaction , Create_Multiple_Transaction


async def handle_get_transactions(
    request: PaginationParameters, db: AsyncSession
) -> Get_Transaction_Details_Response:
    try:
        repository = Transaction_Repository(db=db)
        items = await repository.get_transactions(request=request)
        return Get_Transaction_Details_Response(
            message="Transaction details fetched.",
            status_code=200,
            transactions=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching transactions: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching transactions: %s", request)
        raise


async def handle_get_transaction_by_id(
    transaction_id: UUID, db: AsyncSession
) -> Get_Transaction_Details_Response:
    try:
        repository = Transaction_Repository(db=db)
        item = await repository.get_transaction_by_id(transaction_id=transaction_id)
        return Get_Transaction_Details_Response(
            message="Transaction details fetched.",
            status_code=200,
            transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching transaction with id %s", transaction_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching transaction with id %s", transaction_id
        )
        raise


async def handle_create_transaction(
    request_body: Create_Transaction, db: AsyncSession
) -> Create_Transaction_Response:
    try:
        repository = Transaction_Repository(db=db)
        entity_instance = Transactions(**request_body.model_dump())
        item = await repository.create_transaction(request=entity_instance)
        return Create_Transaction_Response(
            message="Transaction created successfully.",
            status_code=200,
            transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating transaction with body: %s", request_body
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating transaction with body: %s", request_body
        )
        raise


async def handle_multiple_create_transaction(
    request_body: Create_Multiple_Transaction, db: AsyncSession
) -> Create_Multiple_Transaction_Response:
    try:
        repository = Transaction_Repository(db=db)
        entities = [
            Transactions(**tx.model_dump())
            for tx in request_body.transaction_list
        ]
        items = await repository.create_multiple_transaction(request=entities)
        return Create_Multiple_Transaction_Response(
            message="Transactions created successfully.",
            status_code=200,
            transactions=items,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating multiple transactions with body: %s",
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating multiple transactions with body: %s",
            request_body,
        )
        raise


async def handle_update_transaction(
    transaction_id: UUID,
    request_body: Update_Transaction,
    db: AsyncSession,
) -> Update_Transaction_Status_Response:
    try:
        repository = Transaction_Repository(db=db)
        item = await repository.update_transaction(transaction_id, request_body)
        return Update_Transaction_Status_Response(
            message="Transaction is updated",
            status_code=200,
            transaction=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating transaction with id %s: %s",
            transaction_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating transaction with id %s: %s",
            transaction_id,
            request_body,
        )
        raise


async def handle_delete_transaction(
    transaction_id: UUID, db: AsyncSession
) -> Delete_Transaction_Response:
    try:
        repository = Transaction_Repository(db=db)
        await repository.delete_transaction(transaction_id)
        return Delete_Transaction_Response(
            message="Transaction is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting transaction with id %s", transaction_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting transaction with id %s", transaction_id
        )
        raise
