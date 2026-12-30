import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.normalization import normalize_name
from utility.pagination import PaginationParameters
from .model import Counter_Party
from .repository import Counter_Party_Repository
from .responses import (
    Create_Counter_Party_Response,
    Delete_Counter_Party_Response,
    Get_Counter_Party_Details_Response,
    Get_Counter_Party_Dropdown_Response,
    Update_Counter_Party_Status_Response,
)
from .schema import Create_Counter_Party, Update_Counter_Party


async def handle_get_counter_parties(
    request: PaginationParameters, db: AsyncSession
) -> Get_Counter_Party_Details_Response:
    try:
        repository = Counter_Party_Repository(db=db)
        items = await repository.get_counter_parties(request=request)
        return Get_Counter_Party_Details_Response(
            message="Counter party details fetched.",
            status_code=200,
            counter_parties=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching counter parties: %s", request)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching counter parties: %s", request
        )
        raise


async def handle_get_counter_parties_dropdown(
    db: AsyncSession,
) -> Get_Counter_Party_Dropdown_Response:
    try:
        repository = Counter_Party_Repository(db=db)
        items = await repository.get_counter_parties_dropdown()
        return Get_Counter_Party_Dropdown_Response(
            message="Counter party dropdown fetched.",
            status_code=200,
            counter_parties=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching counter parties dropdown")
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching counter parties dropdown"
        )
        raise


async def handle_get_counter_party_by_id(
    counter_party_id: UUID, db: AsyncSession
) -> Get_Counter_Party_Details_Response:
    try:
        repository = Counter_Party_Repository(db=db)
        item = await repository.get_counter_party_by_id(
            counter_party_id=counter_party_id
        )
        return Get_Counter_Party_Details_Response(
            message="Counter party details fetched.",
            status_code=200,
            counter_party=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while fetching counter party with id %s",
            counter_party_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching counter party with id %s",
            counter_party_id,
        )
        raise


async def handle_create_counter_party(
    request_body: Create_Counter_Party, db: AsyncSession
) -> Create_Counter_Party_Response:
    try:
        repository = Counter_Party_Repository(db=db)
        entity_instance = Counter_Party(
            **request_body.model_dump(),
            normalized_name=normalize_name(request_body.name),
        )
        item = await repository.create_counter_party(request=entity_instance)
        return Create_Counter_Party_Response(
            message="Counter party created successfully.",
            status_code=200,
            counter_party=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while creating counter party with body: %s",
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while creating counter party with body: %s",
            request_body,
        )
        raise


async def handle_update_counter_party(
    counter_party_id: UUID,
    request_body: Update_Counter_Party,
    db: AsyncSession,
) -> Update_Counter_Party_Status_Response:
    try:
        repository = Counter_Party_Repository(db=db)
        item = await repository.update_counter_party(
            counter_party_id, request_body
        )
        return Update_Counter_Party_Status_Response(
            message="Counter party is updated",
            status_code=200,
            counter_party=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating counter party with id %s: %s",
            counter_party_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating counter party with id %s: %s",
            counter_party_id,
            request_body,
        )
        raise


async def handle_delete_counter_party(
    counter_party_id: UUID, db: AsyncSession
) -> Delete_Counter_Party_Response:
    try:
        repository = Counter_Party_Repository(db=db)
        await repository.delete_counter_party(counter_party_id)
        return Delete_Counter_Party_Response(
            message="Counter party is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while deleting counter party with id %s",
            counter_party_id,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while deleting counter party with id %s",
            counter_party_id,
        )
        raise
