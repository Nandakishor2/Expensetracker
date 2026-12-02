import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Transaction_Applications
from .schema import Update_Transaction_Application


class Transaction_Application_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_transaction_applications(
        self, request: PaginationParameters
    ) -> list[Transaction_Applications]:
        try:
            query = (
                select(Transaction_Applications)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No transaction applications found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Transaction application list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching transaction applications: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_transaction_application_by_id(
        self, application_id: UUID
    ) -> Transaction_Applications:
        try:
            query = select(Transaction_Applications).where(
                Transaction_Applications.id == application_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the transaction application."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find transaction application: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching transaction application: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_transaction_application(
        self, request: Transaction_Applications, commit: bool = True
    ) -> Transaction_Applications:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating transaction application: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_transaction_application(
        self,
        application_id: UUID,
        request: Update_Transaction_Application,
        commit: bool = True,
    ) -> Transaction_Applications:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_transaction_application_by_id(application_id)

            smt = (
                update(Transaction_Applications)
                .where(Transaction_Applications.id == application_id)
                .values(**values)
                .returning(Transaction_Applications)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the transaction application to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find transaction application to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating transaction application: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_transaction_application(
        self, application_id: UUID, commit: bool = True
    ) -> Transaction_Applications:
        try:
            smt = (
                delete(Transaction_Applications)
                .where(Transaction_Applications.id == application_id)
                .returning(Transaction_Applications)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the transaction application.",
                    be_message="Transaction_Applications not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find transaction application: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting transaction application: %s", sqe)
            raise translate_db_exception(sqe) from sqe
