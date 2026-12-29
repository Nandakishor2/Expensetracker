import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.base import Base_Application_Exception
from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .repository import Journal_Entry_Repository
from .responses import (
    Create_Journal_Entry_Response,
    Delete_Journal_Entry_Response,
    Get_Journal_Entry_Details_Response,
    Get_Journal_Entry_Dropdown_Response,
    Update_Journal_Entry_Status_Response,
)
from .schema import Create_Journal_Entry, Update_Journal_Entry
from .transaction import create_journal


async def handle_get_journal_entries(
    request: PaginationParameters, db: AsyncSession
) -> Get_Journal_Entry_Details_Response:
    try:
        repository = Journal_Entry_Repository(db=db)
        items = await repository.get_journal_entries(request=request)
        return Get_Journal_Entry_Details_Response(
            message="Journal entry details fetched.",
            status_code=200,
            journal_entries=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching journal entries: %s", request)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching journal entries: %s", request
        )
        raise


async def handle_get_journal_entries_dropdown(
    db: AsyncSession,
) -> Get_Journal_Entry_Dropdown_Response:
    try:
        repository = Journal_Entry_Repository(db=db)
        items = await repository.get_journal_entries_dropdown()
        return Get_Journal_Entry_Dropdown_Response(
            message="Journal entry dropdown fetched.",
            status_code=200,
            journal_entries=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching journal entries dropdown")
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching journal entries dropdown"
        )
        raise


async def handle_get_journal_entry_by_id(
    journal_entry_id: UUID, db: AsyncSession
) -> Get_Journal_Entry_Details_Response:
    try:
        repository = Journal_Entry_Repository(db=db)
        item = await repository.get_journal_entry_by_id(
            journal_entry_id=journal_entry_id
        )
        return Get_Journal_Entry_Details_Response(
            message="Journal entry details fetched.",
            status_code=200,
            journal_entry=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching journal entry with id %s",
            journal_entry_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching journal entry with id %s",
            journal_entry_id,
        )
        raise


async def handle_create_journal_entry(
    request_body: Create_Journal_Entry, db: AsyncSession
) -> Create_Journal_Entry_Response:
    try:
        item, postings = await create_journal(db=db, data=request_body)
        return Create_Journal_Entry_Response(
            message="Journal entry created successfully.",
            status_code=200,
            journal_entry=item,
            postings=postings,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating journal entry with body: %s",
            request_body,
        )
        raise dbe
    except Base_Application_Exception:
        raise
    except Exception:
        logging.exception(
            "Some error occurred while creating journal entry with body: %s",
            request_body,
        )
        raise


async def handle_update_journal_entry(
    journal_entry_id: UUID,
    request_body: Update_Journal_Entry,
    db: AsyncSession,
) -> Update_Journal_Entry_Status_Response:
    try:
        repository = Journal_Entry_Repository(db=db)
        item = await repository.update_journal_entry(
            journal_entry_id, request_body
        )
        return Update_Journal_Entry_Status_Response(
            message="Journal entry is updated",
            status_code=200,
            journal_entry=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating journal entry with id %s: %s",
            journal_entry_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating journal entry with id %s: %s",
            journal_entry_id,
            request_body,
        )
        raise


async def handle_delete_journal_entry(
    journal_entry_id: UUID, db: AsyncSession
) -> Delete_Journal_Entry_Response:
    try:
        repository = Journal_Entry_Repository(db=db)
        await repository.delete_journal_entry(journal_entry_id)
        return Delete_Journal_Entry_Response(
            message="Journal entry is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting journal entry with id %s",
            journal_entry_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting journal entry with id %s",
            journal_entry_id,
        )
        raise
