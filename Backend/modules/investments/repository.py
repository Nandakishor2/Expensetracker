import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Investments
from .schema import Update_Investment


class Investment_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_investments(
        self, request: PaginationParameters
    ) -> list[Investments]:
        try:
            query = (
                select(Investments)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No investments found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Investment list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching investments: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_investment_by_id(self, investment_id: UUID) -> Investments:
        try:
            query = select(Investments).where(Investments.id == investment_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the investment."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find investment: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching investment: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_investment(
        self, request: Investments, commit: bool = True
    ) -> Investments:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating investment: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_investment(
        self,
        investment_id: UUID,
        request: Update_Investment,
        commit: bool = True,
    ) -> Investments:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_investment_by_id(investment_id)

            smt = (
                update(Investments)
                .where(Investments.id == investment_id)
                .values(**values)
                .returning(Investments)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the investment to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find investment to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating investment: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_investment(
        self, investment_id: UUID, commit: bool = True
    ) -> Investments:
        try:
            smt = (
                delete(Investments)
                .where(Investments.id == investment_id)
                .returning(Investments)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the investment.",
                    be_message="Investments not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find investment: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting investment: %s", sqe)
            raise translate_db_exception(sqe) from sqe
