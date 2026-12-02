import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Credit_Cards
from .schema import Update_Credit_Card


class Credit_Card_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_credit_cards(self, request: PaginationParameters) -> list[Credit_Cards]:
        try:
            query = (
                select(Credit_Cards)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="No credit cards found")

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Credit card list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching credit cards: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_credit_card_by_id(self, credit_card_id: UUID) -> Credit_Cards:
        try:
            query = select(Credit_Cards).where(Credit_Cards.id == credit_card_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the credit card."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find credit card: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching credit card: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_credit_card(
        self, request: Credit_Cards, commit: bool = True
    ) -> Credit_Cards:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating credit card: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_credit_card(
        self, credit_card_id: UUID, request: Update_Credit_Card, commit: bool = True
    ) -> Credit_Cards:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_credit_card_by_id(credit_card_id)

            smt = (
                update(Credit_Cards)
                .where(Credit_Cards.id == credit_card_id)
                .values(**values)
                .returning(Credit_Cards)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the credit card to update."
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find credit card to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating credit card: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_credit_card(
        self, credit_card_id: UUID, commit: bool = True
    ) -> Credit_Cards:
        try:
            smt = (
                delete(Credit_Cards)
                .where(Credit_Cards.id == credit_card_id)
                .returning(Credit_Cards)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the credit card.",
                    be_message="Credit_Cards not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find credit card: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting credit card: %s", sqe)
            raise translate_db_exception(sqe) from sqe
