import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Expenditure
from .schema import Update_Expenditure


class Expenditure_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_expenditures(
        self, request: PaginationParameters
    ) -> list[Expenditure]:
        try:
            query = (
                select(Expenditure)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No expenditures found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Expenditure list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching expenditures: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_expenditure_by_id(self, expenditure_id: UUID) -> Expenditure:
        try:
            query = select(Expenditure).where(Expenditure.id == expenditure_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the expenditure."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find expenditure: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching expenditure: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_expenditure(
        self, request: Expenditure, commit: bool = True
    ) -> Expenditure:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating expenditure: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_expenditure(
        self,
        expenditure_id: UUID,
        request: Update_Expenditure,
        commit: bool = True,
    ) -> Expenditure:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_expenditure_by_id(expenditure_id)

            smt = (
                update(Expenditure)
                .where(Expenditure.id == expenditure_id)
                .values(**values)
                .returning(Expenditure)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the expenditure to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find expenditure to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating expenditure: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_expenditure(
        self, expenditure_id: UUID, commit: bool = True
    ) -> Expenditure:
        try:
            smt = (
                delete(Expenditure)
                .where(Expenditure.id == expenditure_id)
                .returning(Expenditure)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the expenditure.",
                    be_message="Expenditure not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find expenditure: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting expenditure: %s", sqe)
            raise translate_db_exception(sqe) from sqe
