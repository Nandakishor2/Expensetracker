import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Recievables
from .repository import Receivable_Repository
from .responses import (
    Create_Receivable_Response,
    Delete_Receivable_Response,
    Get_Receivable_Details_Response,
    Update_Receivable_Status_Response,
)
from .schema import Create_Receivable, Update_Receivable


async def handle_get_receivables(
    request: PaginationParameters, db: AsyncSession
) -> Get_Receivable_Details_Response:
    try:
        repository = Receivable_Repository(db=db)
        items = await repository.get_receivables(request=request)
        return Get_Receivable_Details_Response(
            message="Receivable details fetched.",
            status_code=200,
            receivables=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching receivables: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching receivables: %s", request)
        raise


async def handle_get_receivable_by_id(
    receivable_id: UUID, db: AsyncSession
) -> Get_Receivable_Details_Response:
    try:
        repository = Receivable_Repository(db=db)
        item = await repository.get_receivable_by_id(receivable_id=receivable_id)
        return Get_Receivable_Details_Response(
            message="Receivable details fetched.",
            status_code=200,
            receivable=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching receivable with id %s", receivable_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching receivable with id %s", receivable_id
        )
        raise


async def handle_create_receivable(
    request_body: Create_Receivable, db: AsyncSession
) -> Create_Receivable_Response:
    try:
        repository = Receivable_Repository(db=db)
        entity_instance = Recievables(
            **request_body.model_dump(),
            remaining_amount=request_body.principle_amount,
        )
        item = await repository.create_receivable(request=entity_instance)
        return Create_Receivable_Response(
            message="Receivable created successfully.",
            status_code=200,
            receivable=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating receivable with body: %s", request_body
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating receivable with body: %s", request_body
        )
        raise


async def handle_update_receivable(
    receivable_id: UUID,
    request_body: Update_Receivable,
    db: AsyncSession,
) -> Update_Receivable_Status_Response:
    try:
        repository = Receivable_Repository(db=db)
        item = await repository.update_receivable(receivable_id, request_body)
        return Update_Receivable_Status_Response(
            message="Receivable is updated",
            status_code=200,
            receivable=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating receivable with id %s: %s",
            receivable_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating receivable with id %s: %s",
            receivable_id,
            request_body,
        )
        raise


async def handle_delete_receivable(
    receivable_id: UUID, db: AsyncSession
) -> Delete_Receivable_Response:
    try:
        repository = Receivable_Repository(db=db)
        await repository.delete_receivable(receivable_id)
        return Delete_Receivable_Response(
            message="Receivable is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting receivable with id %s", receivable_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting receivable with id %s", receivable_id
        )
        raise
