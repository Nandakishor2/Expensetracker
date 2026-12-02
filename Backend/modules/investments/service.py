import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Investments
from .repository import Investment_Repository
from .responses import (
    Create_Investment_Response,
    Delete_Investment_Response,
    Get_Investment_Details_Response,
    Update_Investment_Status_Response,
)
from .schema import Create_Investment, Update_Investment


async def handle_get_investments(
    request: PaginationParameters, db: AsyncSession
) -> Get_Investment_Details_Response:
    try:
        repository = Investment_Repository(db=db)
        items = await repository.get_investments(request=request)
        return Get_Investment_Details_Response(
            message="Investment details fetched.",
            status_code=200,
            investments=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching investments: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching investments: %s", request)
        raise


async def handle_get_investment_by_id(
    investment_id: UUID, db: AsyncSession
) -> Get_Investment_Details_Response:
    try:
        repository = Investment_Repository(db=db)
        item = await repository.get_investment_by_id(investment_id=investment_id)
        return Get_Investment_Details_Response(
            message="Investment details fetched.",
            status_code=200,
            investment=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching investment with id %s", investment_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching investment with id %s", investment_id
        )
        raise


async def handle_create_investment(
    request_body: Create_Investment, db: AsyncSession
) -> Create_Investment_Response:
    try:
        repository = Investment_Repository(db=db)
        entity_instance = Investments(**request_body.model_dump())
        item = await repository.create_investment(request=entity_instance)
        return Create_Investment_Response(
            message="Investment created successfully.",
            status_code=200,
            investment=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating investment with body: %s", request_body
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating investment with body: %s", request_body
        )
        raise


async def handle_update_investment(
    investment_id: UUID,
    request_body: Update_Investment,
    db: AsyncSession,
) -> Update_Investment_Status_Response:
    try:
        repository = Investment_Repository(db=db)
        item = await repository.update_investment(investment_id, request_body)
        return Update_Investment_Status_Response(
            message="Investment is updated",
            status_code=200,
            investment=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating investment with id %s: %s",
            investment_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating investment with id %s: %s",
            investment_id,
            request_body,
        )
        raise


async def handle_delete_investment(
    investment_id: UUID, db: AsyncSession
) -> Delete_Investment_Response:
    try:
        repository = Investment_Repository(db=db)
        await repository.delete_investment(investment_id)
        return Delete_Investment_Response(
            message="Investment is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting investment with id %s", investment_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting investment with id %s", investment_id
        )
        raise
