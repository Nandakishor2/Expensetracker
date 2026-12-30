import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Postings
from .repository import Posting_Repository
from .responses import (
    Create_Bulk_Posting_Response,
    Create_Posting_Response,
    Delete_Posting_Response,
    Get_Posting_Details_Response,
    Update_Posting_Status_Response,
)
from .schema import Create_Posting, Update_Posting,Create_Multiple_Posting


async def handle_get_postings(
    request: PaginationParameters, db: AsyncSession
) -> Get_Posting_Details_Response:
    try:
        repository = Posting_Repository(db=db)
        items = await repository.get_postings(request=request)
        return Get_Posting_Details_Response(
            message="Posting details fetched.",
            status_code=200,
            postings=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching postings: %s", request)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching postings: %s", request
        )
        raise


async def handle_get_posting_by_id(
    posting_id: UUID, db: AsyncSession
) -> Get_Posting_Details_Response:
    try:
        repository = Posting_Repository(db=db)
        item = await repository.get_posting_by_id(posting_id=posting_id)
        return Get_Posting_Details_Response(
            message="Posting details fetched.",
            status_code=200,
            posting=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching posting with id %s", posting_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching posting with id %s", posting_id
        )
        raise


async def handle_create_posting(
    request_body: Create_Posting, db: AsyncSession
) -> Create_Posting_Response:
    try:
        repository = Posting_Repository(db=db)
        entity_instance = Postings(**request_body.model_dump())
        item = await repository.create_posting(request=entity_instance)
        return Create_Posting_Response(
            message="Posting created successfully.",
            status_code=200,
            posting=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating posting with body: %s", request_body
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating posting with body: %s",
            request_body,
        )
        raise

async def handle_create_multiple_postings(
    request_body: Create_Multiple_Posting, db: AsyncSession
) -> Create_Bulk_Posting_Response:
    try:
        repository = Posting_Repository(db=db)
        result = await repository.create_bulk_posting(
            request=[Postings(**row.model_dump()) for row in request_body.postings],
            commit=True,
        )
        return Create_Bulk_Posting_Response(
            message="Posting created successfully.",
            status_code=200,
            postings=result,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating bulk postings with body: %s",
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating bulk postings with body: %s",
            request_body,
        )
        raise

async def handle_update_posting(
    posting_id: UUID,
    request_body: Update_Posting,
    db: AsyncSession,
) -> Update_Posting_Status_Response:
    try:
        repository = Posting_Repository(db=db)
        item = await repository.update_posting(posting_id, request_body)
        return Update_Posting_Status_Response(
            message="Posting is updated",
            status_code=200,
            posting=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating posting with id %s: %s",
            posting_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating posting with id %s: %s",
            posting_id,
            request_body,
        )
        raise


async def handle_delete_posting(
    posting_id: UUID, db: AsyncSession
) -> Delete_Posting_Response:
    try:
        repository = Posting_Repository(db=db)
        await repository.delete_posting(posting_id)
        return Delete_Posting_Response(
            message="Posting is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting posting with id %s", posting_id
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting posting with id %s", posting_id
        )
        raise
