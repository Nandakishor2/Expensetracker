import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Financial_Sources
from .schema import Update_Financial_Source


class Financial_Source_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_financial_sources(
        self, request: PaginationParameters
    ) -> list[Financial_Sources]:
        try:
            query = (
                select(Financial_Sources)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No financial sources found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Financial sources list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching financial sources: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_financial_source_by_id(
        self, financial_source_id: UUID
    ) -> Financial_Sources:
        try:
            query = select(Financial_Sources).where(
                Financial_Sources.id == financial_source_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the financial source."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find financial source: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching financial source: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_financial_source(
        self, request: Financial_Sources, commit: bool = True
    ) -> Financial_Sources:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating financial source: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_financial_source(
        self,
        financial_source_id: UUID,
        request: Update_Financial_Source,
        commit: bool = True,
    ) -> Financial_Sources:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_financial_source_by_id(financial_source_id)

            smt = (
                update(Financial_Sources)
                .where(Financial_Sources.id == financial_source_id)
                .values(**values)
                .returning(Financial_Sources)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the financial source to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find financial source to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating financial source: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_financial_source(
        self, financial_source_id: UUID, commit: bool = True
    ) -> Financial_Sources:
        try:
            smt = (
                delete(Financial_Sources)
                .where(Financial_Sources.id == financial_source_id)
                .returning(Financial_Sources)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the financial source.",
                    be_message="Financial_Sources not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find financial source: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting financial source: %s", sqe)
            raise translate_db_exception(sqe) from sqe
