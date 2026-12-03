import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Account
from .repository import Account_Repository
from .responses import (
    Create_Account_Response,
    Delete_Account_Response,
    Get_Account_Details_Response,
    Update_Account_Status_Response,
)
from .schema import Create_Account, Update_Account


async def handle_get_accounts(
    request: PaginationParameters, db: AsyncSession
) -> Get_Account_Details_Response:
    try:
        repository = Account_Repository(db=db)
        items = await repository.get_accounts(request=request)
        return Get_Account_Details_Response(
            message="Account details fetched.",
            status_code=200,
            accounts=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching accounts: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching accounts: %s", request)
        raise


async def handle_get_account_by_id(
    account_id: UUID, db: AsyncSession
) -> Get_Account_Details_Response:
    try:
        repository = Account_Repository(db=db)
        item = await repository.get_account_by_id(account_id=account_id)
        return Get_Account_Details_Response(
            message="Account details fetched.",
            status_code=200,
            account=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching account with id %s", account_id)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching account with id %s", account_id)
        raise


async def handle_create_account(
    request_body: Create_Account, db: AsyncSession
) -> Create_Account_Response:
    try:
        repository = Account_Repository(db=db)
        entity_instance = Account(**request_body.model_dump())
        item = await repository.create_account(request=entity_instance)
        return Create_Account_Response(
            message="Account created successfully.",
            status_code=200,
            account=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while creating account with body: %s", request_body)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while creating account with body: %s", request_body)
        raise


async def handle_update_account(
    account_id: UUID, request_body: Update_Account, db: AsyncSession
) -> Update_Account_Status_Response:
    try:
        repository = Account_Repository(db=db)
        item = await repository.update_account(account_id, request_body)
        return Update_Account_Status_Response(
            message="Account is updated",
            status_code=200,
            account=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while updating account with id %s: %s", account_id, request_body)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating account with id %s: %s", account_id, request_body
        )
        raise


async def handle_delete_account(
    account_id: UUID, db: AsyncSession
) -> Delete_Account_Response:
    try:
        repository = Account_Repository(db=db)
        await repository.delete_account(account_id)
        return Delete_Account_Response(
            message="Account is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error("Database error while deleting account with id %s", account_id)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while deleting account with id %s", account_id)
        raise
