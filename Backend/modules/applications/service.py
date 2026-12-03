import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Transaction_Applications
from .repository import Transaction_Application_Repository
from .responses import (
    Create_Transaction_Application_Response,
    Delete_Transaction_Application_Response,
    Get_Transaction_Application_Details_Response,
    Update_Transaction_Application_Status_Response,
)
from .schema import Create_Transaction_Application, Update_Transaction_Application


async def handle_get_transaction_applications(
    request: PaginationParameters, db: AsyncSession
) -> Get_Transaction_Application_Details_Response:
    try:
        repository = Transaction_Application_Repository(db=db)
        items = await repository.get_transaction_applications(request=request)
        return Get_Transaction_Application_Details_Response(
            message="Transaction application details fetched.",
            status_code=200,
            transaction_applications=items,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching transaction applications: %s", request
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching transaction applications: %s", request
        )
        raise


async def handle_get_transaction_application_by_id(
    application_id: UUID, db: AsyncSession
) -> Get_Transaction_Application_Details_Response:
    try:
        repository = Transaction_Application_Repository(db=db)
        item = await repository.get_transaction_application_by_id(
            application_id=application_id
        )
        return Get_Transaction_Application_Details_Response(
            message="Transaction application details fetched.",
            status_code=200,
            transaction_application=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching transaction application with id %s",
            application_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching transaction application with id %s",
            application_id,
        )
        raise


async def handle_create_transaction_application(
    request_body: Create_Transaction_Application, db: AsyncSession
) -> Create_Transaction_Application_Response:
    try:
        repository = Transaction_Application_Repository(db=db)
        entity_instance = Transaction_Applications(**request_body.model_dump())
        item = await repository.create_transaction_application(request=entity_instance)
        return Create_Transaction_Application_Response(
            message="Transaction application created successfully.",
            status_code=200,
            transaction_application=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating transaction application with body: %s",
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating transaction application with body: %s",
            request_body,
        )
        raise


async def handle_update_transaction_application(
    application_id: UUID,
    request_body: Update_Transaction_Application,
    db: AsyncSession,
) -> Update_Transaction_Application_Status_Response:
    try:
        repository = Transaction_Application_Repository(db=db)
        item = await repository.update_transaction_application(
            application_id, request_body
        )
        return Update_Transaction_Application_Status_Response(
            message="Transaction application is updated",
            status_code=200,
            transaction_application=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating transaction application with id %s: %s",
            application_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating transaction application with id %s: %s",
            application_id,
            request_body,
        )
        raise


async def handle_delete_transaction_application(
    application_id: UUID, db: AsyncSession
) -> Delete_Transaction_Application_Response:
    try:
        repository = Transaction_Application_Repository(db=db)
        await repository.delete_transaction_application(application_id)
        return Delete_Transaction_Application_Response(
            message="Transaction application is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting transaction application with id %s",
            application_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting transaction application with id %s",
            application_id,
        )
        raise
