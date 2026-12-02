import logging
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from exceptions.database import Database_Exception
from utility.pagination import PaginationParameters
from .model import Credit_Cards
from .repository import Credit_Card_Repository
from .responses import (
    Create_Credit_Card_Response,
    Delete_Credit_Card_Response,
    Get_Credit_Card_Details_Response,
    Update_Credit_Card_Status_Response,
)
from .schema import Create_Credit_Card, Update_Credit_Card


async def handle_get_credit_cards(
    request: PaginationParameters, db: AsyncSession
) -> Get_Credit_Card_Details_Response:
    try:
        repository = Credit_Card_Repository(db=db)
        items = await repository.get_credit_cards(request=request)
        return Get_Credit_Card_Details_Response(
            message="Credit card details fetched.",
            status_code=200,
            credit_cards=items,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching credit cards: %s", request)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while fetching credit cards: %s", request)
        raise


async def handle_get_credit_card_by_id(
    credit_card_id: UUID, db: AsyncSession
) -> Get_Credit_Card_Details_Response:
    try:
        repository = Credit_Card_Repository(db=db)
        item = await repository.get_credit_card_by_id(credit_card_id=credit_card_id)
        return Get_Credit_Card_Details_Response(
            message="Credit card details fetched.",
            status_code=200,
            credit_card=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while fetching credit card with id %s", credit_card_id)
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while fetching credit card with id %s", credit_card_id
        )
        raise


async def handle_create_credit_card(
    request_body: Create_Credit_Card, db: AsyncSession
) -> Create_Credit_Card_Response:
    try:
        repository = Credit_Card_Repository(db=db)
        entity_instance = Credit_Cards(**request_body.model_dump())
        item = await repository.create_credit_card(request=entity_instance)
        return Create_Credit_Card_Response(
            message="Credit card created successfully.",
            status_code=200,
            credit_card=item,
        )
    except Database_Exception as dbe:
        logging.error("Database error while creating credit card with body: %s", request_body)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while creating credit card with body: %s", request_body)
        raise


async def handle_update_credit_card(
    credit_card_id: UUID, request_body: Update_Credit_Card, db: AsyncSession
) -> Update_Credit_Card_Status_Response:
    try:
        repository = Credit_Card_Repository(db=db)
        item = await repository.update_credit_card(credit_card_id, request_body)
        return Update_Credit_Card_Status_Response(
            message="Credit card is updated",
            status_code=200,
            credit_card=item,
        )
    except Database_Exception as dbe:
        logging.error(
            "Database error while updating credit card with id %s: %s",
            credit_card_id,
            request_body,
        )
        raise dbe
    except Exception:
        logging.exception(
            "Some error occurred while updating credit card with id %s: %s",
            credit_card_id,
            request_body,
        )
        raise


async def handle_delete_credit_card(
    credit_card_id: UUID, db: AsyncSession
) -> Delete_Credit_Card_Response:
    try:
        repository = Credit_Card_Repository(db=db)
        await repository.delete_credit_card(credit_card_id)
        return Delete_Credit_Card_Response(
            message="Credit card is deleted",
            status_code=200,
        )
    except Database_Exception as dbe:
        logging.error("Database error while deleting credit card with id %s", credit_card_id)
        raise dbe
    except Exception:
        logging.exception("Some error occurred while deleting credit card with id %s", credit_card_id)
        raise
