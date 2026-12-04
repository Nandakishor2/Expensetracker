import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Recievables
from .schema import Update_Receivable


class Receivable_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_receivables(
        self, request: PaginationParameters
    ) -> list[Recievables]:
        try:
            query = (
                select(Recievables)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No receivables found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Receivable list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching receivables: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_receivable_by_id(self, receivable_id: UUID) -> Recievables:
        try:
            query = select(Recievables).where(Recievables.id == receivable_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the receivable."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find receivable: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching receivable: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_receivable(
        self, request: Recievables, commit: bool = True
    ) -> Recievables:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating receivable: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_receivable(
        self,
        receivable_id: UUID,
        request: Update_Receivable,
        commit: bool = True,
    ) -> Recievables:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_receivable_by_id(receivable_id)

            smt = (
                update(Recievables)
                .where(Recievables.id == receivable_id)
                .values(**values)
                .returning(Recievables)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the receivable to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find receivable to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating receivable: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_receivable(
        self, receivable_id: UUID, commit: bool = True
    ) -> Recievables:
        try:
            smt = (
                delete(Recievables)
                .where(Recievables.id == receivable_id)
                .returning(Recievables)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the receivable.",
                    be_message="Recievables not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find receivable: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting receivable: %s", sqe)
            raise translate_db_exception(sqe) from sqe
