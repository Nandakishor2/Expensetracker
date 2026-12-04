import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Expenditure
from .repository import Expenditure_Repository
from .responses import (
    Create_Expenditure_Response,
    Delete_Expenditure_Response,
    Get_Expenditure_Details_Response,
    Update_Expenditure_Status_Response,
)
from .schema import Create_Expenditure, Update_Expenditure


async def handle_get_expenditures(
    request: PaginationParameters, db: AsyncSession
) -> Get_Expenditure_Details_Response:
    try:
        repository = Expenditure_Repository(db=db)
        items = await repository.get_expenditures(request=request)
        return Get_Expenditure_Details_Response(
            message="Expenditure details fetched.",
            status_code=200,
            expenditures=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching expenditures: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching expenditures: %s", request)
        raise


async def handle_get_expenditure_by_id(
    expenditure_id: UUID, db: AsyncSession
) -> Get_Expenditure_Details_Response:
    try:
        repository = Expenditure_Repository(db=db)
        item = await repository.get_expenditure_by_id(expenditure_id=expenditure_id)
        return Get_Expenditure_Details_Response(
            message="Expenditure details fetched.",
            status_code=200,
            expenditure=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching expenditure with id %s", expenditure_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching expenditure with id %s", expenditure_id
        )
        raise


async def handle_create_expenditure(
    request_body: Create_Expenditure, db: AsyncSession
) -> Create_Expenditure_Response:
    try:
        repository = Expenditure_Repository(db=db)
        entity_instance = Expenditure(**request_body.model_dump())
        item = await repository.create_expenditure(request=entity_instance)
        return Create_Expenditure_Response(
            message="Expenditure created successfully.",
            status_code=200,
            expenditure=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating expenditure with body: %s", request_body
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating expenditure with body: %s", request_body
        )
        raise


async def handle_update_expenditure(
    expenditure_id: UUID,
    request_body: Update_Expenditure,
    db: AsyncSession,
) -> Update_Expenditure_Status_Response:
    try:
        repository = Expenditure_Repository(db=db)
        item = await repository.update_expenditure(expenditure_id, request_body)
        return Update_Expenditure_Status_Response(
            message="Expenditure is updated",
            status_code=200,
            expenditure=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating expenditure with id %s: %s",
            expenditure_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating expenditure with id %s: %s",
            expenditure_id,
            request_body,
        )
        raise


async def handle_delete_expenditure(
    expenditure_id: UUID, db: AsyncSession
) -> Delete_Expenditure_Response:
    try:
        repository = Expenditure_Repository(db=db)
        await repository.delete_expenditure(expenditure_id)
        return Delete_Expenditure_Response(
            message="Expenditure is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting expenditure with id %s", expenditure_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting expenditure with id %s", expenditure_id
        )
        raise
