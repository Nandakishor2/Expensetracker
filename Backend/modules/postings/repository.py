import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Postings
from .schema import Update_Posting


class Posting_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_postings(
        self, request: PaginationParameters
    ) -> list[Postings]:
        try:
            query = (
                select(Postings)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No postings found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Postings list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching postings: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_posting_by_id(self, posting_id: UUID) -> Postings:
        try:
            query = select(Postings).where(Postings.id == posting_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the posting."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find posting: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching posting: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_posting(
        self, request: Postings, commit: bool = True
    ) -> Postings:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating posting: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_bulk_posting(
        self, request: list[Postings], commit: bool = True
    ) -> list[Postings]:
        try:
            self.async_db.add_all(request)
            if commit:
                await self.async_db.commit()
                for item in request:
                    await self.async_db.refresh(item)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating bulk posting: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_posting(
        self,
        posting_id: UUID,
        request: Update_Posting,
        commit: bool = True,
    ) -> Postings:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_posting_by_id(posting_id)

            smt = (
                update(Postings)
                .where(Postings.id == posting_id)
                .values(**values)
                .returning(Postings)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the posting to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find posting to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating posting: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_posting(
        self, posting_id: UUID, commit: bool = True
    ) -> Postings:
        try:
            smt = (
                delete(Postings)
                .where(Postings.id == posting_id)
                .returning(Postings)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the posting.",
                    be_message="Postings not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find posting: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting posting: %s", sqe)
            raise translate_db_exception(sqe) from sqe
