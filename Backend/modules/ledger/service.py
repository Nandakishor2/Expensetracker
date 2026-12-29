import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Ledger_Accounts
from .repository import Ledger_Account_Repository
from .responses import (
    Create_Ledger_Account_Response,
    Delete_Ledger_Account_Response,
    Get_Ledger_Account_Details_Response,
    Get_Ledger_Account_Dropdown_Response,
    Update_Ledger_Account_Status_Response,
)
from .schema import Create_Ledger_Account, Update_Ledger_Account


async def handle_get_ledger_accounts(
    request: PaginationParameters, db: AsyncSession
) -> Get_Ledger_Account_Details_Response:
    try:
        repository = Ledger_Account_Repository(db=db)
        items = await repository.get_ledger_accounts(request=request)
        return Get_Ledger_Account_Details_Response(
            message="Ledger account details fetched.",
            status_code=200,
            ledger_accounts=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching ledger accounts: %s", request)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching ledger accounts: %s", request
        )
        raise


async def handle_get_ledger_accounts_dropdown(
    db: AsyncSession,
) -> Get_Ledger_Account_Dropdown_Response:
    try:
        repository = Ledger_Account_Repository(db=db)
        items = await repository.get_ledger_accounts_dropdown()
        return Get_Ledger_Account_Dropdown_Response(
            message="Ledger account dropdown fetched.",
            status_code=200,
            ledger_accounts=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching ledger accounts dropdown")
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching ledger accounts dropdown"
        )
        raise


async def handle_get_ledger_account_by_id(
    ledger_account_id: UUID, db: AsyncSession
) -> Get_Ledger_Account_Details_Response:
    try:
        repository = Ledger_Account_Repository(db=db)
        item = await repository.get_ledger_account_by_id(
            ledger_account_id=ledger_account_id
        )
        return Get_Ledger_Account_Details_Response(
            message="Ledger account details fetched.",
            status_code=200,
            ledger_account=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching ledger account with id %s",
            ledger_account_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching ledger account with id %s",
            ledger_account_id,
        )
        raise


async def handle_create_ledger_account(
    request_body: Create_Ledger_Account, db: AsyncSession
) -> Create_Ledger_Account_Response:
    try:
        repository = Ledger_Account_Repository(db=db)
        entity_instance = Ledger_Accounts(**request_body.model_dump())
        item = await repository.create_ledger_account(request=entity_instance)
        return Create_Ledger_Account_Response(
            message="Ledger account created successfully.",
            status_code=200,
            ledger_account=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating ledger account with body: %s",
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating ledger account with body: %s",
            request_body,
        )
        raise


async def handle_update_ledger_account(
    ledger_account_id: UUID,
    request_body: Update_Ledger_Account,
    db: AsyncSession,
) -> Update_Ledger_Account_Status_Response:
    try:
        repository = Ledger_Account_Repository(db=db)
        item = await repository.update_ledger_account(
            ledger_account_id, request_body
        )
        return Update_Ledger_Account_Status_Response(
            message="Ledger account is updated",
            status_code=200,
            ledger_account=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating ledger account with id %s: %s",
            ledger_account_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating ledger account with id %s: %s",
            ledger_account_id,
            request_body,
        )
        raise


async def handle_delete_ledger_account(
    ledger_account_id: UUID, db: AsyncSession
) -> Delete_Ledger_Account_Response:
    try:
        repository = Ledger_Account_Repository(db=db)
        await repository.delete_ledger_account(ledger_account_id)
        return Delete_Ledger_Account_Response(
            message="Ledger account is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting ledger account with id %s",
            ledger_account_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting ledger account with id %s",
            ledger_account_id,
        )
        raise
