import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Journal_Entry
from .schema import Update_Journal_Entry


class Journal_Entry_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_journal_entries(
        self, request: PaginationParameters
    ) -> list[Journal_Entry]:
        try:
            query = (
                select(Journal_Entry)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No journal entries found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Journal entries list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching journal entries: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_journal_entries_dropdown(self) -> list[dict]:
        try:
            query = select(
                Journal_Entry.id, Journal_Entry.description.label("name")
            ).order_by(
                Journal_Entry.effective_date.desc(),
                Journal_Entry.created_at.desc(),
            )
            result = await self.async_db.execute(query)
            items = [dict(row) for row in result.mappings().all()]

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No journal entries found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Journal entries dropdown list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception(
                "Error while fetching journal entries dropdown: %s", sqe
            )
            raise translate_db_exception(sqe) from sqe

    async def get_journal_entry_by_id(
        self, journal_entry_id: UUID
    ) -> Journal_Entry:
        try:
            query = select(Journal_Entry).where(
                Journal_Entry.id == journal_entry_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the journal entry."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find journal entry: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching journal entry: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_journal_entry(
        self, request: Journal_Entry, commit: bool = True
    ) -> Journal_Entry:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating journal entry: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_journal_entry(
        self,
        journal_entry_id: UUID,
        request: Update_Journal_Entry,
        commit: bool = True,
    ) -> Journal_Entry:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_journal_entry_by_id(journal_entry_id)

            smt = (
                update(Journal_Entry)
                .where(Journal_Entry.id == journal_entry_id)
                .values(**values)
                .returning(Journal_Entry)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the journal entry to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find journal entry to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating journal entry: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_journal_entry(
        self, journal_entry_id: UUID, commit: bool = True
    ) -> Journal_Entry:
        try:
            smt = (
                delete(Journal_Entry)
                .where(Journal_Entry.id == journal_entry_id)
                .returning(Journal_Entry)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the journal entry.",
                    be_message="Journal_Entry not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find journal entry: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting journal entry: %s", sqe)
            raise translate_db_exception(sqe) from sqe
