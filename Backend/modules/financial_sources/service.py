import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Financial_Sources
from .repository import Financial_Source_Repository
from .responses import (
    Create_Financial_Source_Response,
    Delete_Financial_Source_Response,
    Get_Financial_Source_Details_Response,
    Update_Financial_Source_Status_Response,
)
from .schema import Create_Financial_Source, Update_Financial_Source


async def handle_get_financial_sources(
    request: PaginationParameters, db: AsyncSession
) -> Get_Financial_Source_Details_Response:
    try:
        repository = Financial_Source_Repository(db=db)
        items = await repository.get_financial_sources(request=request)
        return Get_Financial_Source_Details_Response(
            message="Financial source details fetched.",
            status_code=200,
            financial_sources=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching financial sources: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching financial sources: %s", request)
        raise


async def handle_get_financial_source_by_id(
    financial_source_id: UUID, db: AsyncSession
) -> Get_Financial_Source_Details_Response:
    try:
        repository = Financial_Source_Repository(db=db)
        item = await repository.get_financial_source_by_id(
            financial_source_id=financial_source_id
        )
        return Get_Financial_Source_Details_Response(
            message="Financial source details fetched.",
            status_code=200,
            financial_source=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching financial source with id %s",
            financial_source_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching financial source with id %s",
            financial_source_id,
        )
        raise


async def handle_create_financial_source(
    request_body: Create_Financial_Source, db: AsyncSession
) -> Create_Financial_Source_Response:
    try:
        repository = Financial_Source_Repository(db=db)
        entity_instance = Financial_Sources(**request_body.model_dump())
        item = await repository.create_financial_source(request=entity_instance)
        return Create_Financial_Source_Response(
            message="Financial source created successfully.",
            status_code=200,
            financial_source=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while creating financial source with body: %s", request_body)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while creating financial source with body: %s", request_body)
        raise


async def handle_update_financial_source(
    financial_source_id: UUID, request_body: Update_Financial_Source, db: AsyncSession
) -> Update_Financial_Source_Status_Response:
    try:
        repository = Financial_Source_Repository(db=db)
        item = await repository.update_financial_source(financial_source_id, request_body)
        return Update_Financial_Source_Status_Response(
            message="Financial source is updated",
            status_code=200,
            financial_source=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating financial source with id %s: %s",
            financial_source_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating financial source with id %s: %s",
            financial_source_id,
            request_body,
        )
        raise


async def handle_delete_financial_source(
    financial_source_id: UUID, db: AsyncSession
) -> Delete_Financial_Source_Response:
    try:
        repository = Financial_Source_Repository(db=db)
        await repository.delete_financial_source(financial_source_id)
        return Delete_Financial_Source_Response(
            message="Financial source is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error("Database error while deleting financial source with id %s", financial_source_id)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while deleting financial source with id %s", financial_source_id)
        raise
