import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Gmail_Outbox_Transaction, Gmail_Transaction
from .schema import OutboxProcessStatus, Update_Gmail_Transaction


class Gmail_Transaction_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_gmail_transactions(
        self, request: PaginationParameters
    ) -> list[Gmail_Transaction]:
        try:
            query = (
                select(Gmail_Transaction)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No gmail transactions found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Gmail transaction list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching gmail transactions: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_gmail_transaction_by_id(
        self, gmail_transaction_id: UUID
    ) -> Gmail_Transaction:
        try:
            query = select(Gmail_Transaction).where(
                Gmail_Transaction.id == gmail_transaction_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the gmail transaction."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find gmail transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching gmail transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_gmail_transaction(
        self, request: Gmail_Transaction, commit: bool = True
    ) -> Gmail_Transaction:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating gmail transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_gmail_transaction(
        self,
        gmail_transaction_id: UUID,
        request: Update_Gmail_Transaction,
        commit: bool = True,
    ) -> Gmail_Transaction:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_gmail_transaction_by_id(gmail_transaction_id)

            smt = (
                update(Gmail_Transaction)
                .where(Gmail_Transaction.id == gmail_transaction_id)
                .values(**values)
                .returning(Gmail_Transaction)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the gmail transaction to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find gmail transaction to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating gmail transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_gmail_transaction(
        self, gmail_transaction_id: UUID, commit: bool = True
    ) -> Gmail_Transaction:
        try:
            smt = (
                delete(Gmail_Transaction)
                .where(Gmail_Transaction.id == gmail_transaction_id)
                .returning(Gmail_Transaction)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the gmail transaction.",
                    be_message="Gmail_Transaction not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find gmail transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting gmail transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe


class Gmail_Outbox_Transaction_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_outbox_transactions(
        self, request: PaginationParameters
    ) -> list[Gmail_Outbox_Transaction]:
        try:
            query = (
                select(Gmail_Outbox_Transaction)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No gmail outbox transactions found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Gmail outbox transaction list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching gmail outbox transactions: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_outbox_transaction_by_id(
        self, outbox_transaction_id: UUID
    ) -> Gmail_Outbox_Transaction:
        try:
            query = select(Gmail_Outbox_Transaction).where(
                Gmail_Outbox_Transaction.id == outbox_transaction_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the gmail outbox transaction."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find gmail outbox transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching gmail outbox transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_outbox_transactions_by_status(
        self, status: OutboxProcessStatus, request: PaginationParameters
    ) -> list[Gmail_Outbox_Transaction]:
        try:
            query = (
                select(Gmail_Outbox_Transaction)
                .where(Gmail_Outbox_Transaction.gmail_transaction_status == status)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            return list(result.scalars().all())

        except SQLAlchemyError as sqe:
            logging.exception(
                "Error while fetching gmail outbox transactions by status %s: %s",
                status,
                sqe,
            )
            raise translate_db_exception(sqe) from sqe

    async def create_outbox_transaction(
        self, request: Gmail_Outbox_Transaction, commit: bool = True
    ) -> Gmail_Outbox_Transaction:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating gmail outbox transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_outbox_transaction_status(
        self,
        outbox_transaction_id: UUID,
        status: OutboxProcessStatus,
        commit: bool = True,
    ) -> Gmail_Outbox_Transaction:
        try:
            smt = (
                update(Gmail_Outbox_Transaction)
                .where(Gmail_Outbox_Transaction.id == outbox_transaction_id)
                .values(gmail_transaction_status=status)
                .returning(Gmail_Outbox_Transaction)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the gmail outbox transaction to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception(
                "Could not find gmail outbox transaction to update: %s", nfe
            )
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating gmail outbox transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_outbox_transaction(
        self, outbox_transaction_id: UUID, commit: bool = True
    ) -> Gmail_Outbox_Transaction:
        try:
            smt = (
                delete(Gmail_Outbox_Transaction)
                .where(Gmail_Outbox_Transaction.id == outbox_transaction_id)
                .returning(Gmail_Outbox_Transaction)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the gmail outbox transaction.",
                    be_message="Gmail_Outbox_Transaction not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find gmail outbox transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting gmail outbox transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe
