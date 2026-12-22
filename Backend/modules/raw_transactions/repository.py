import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Raw_Transactions
from .schema import Update_Raw_Transaction


class Raw_Transaction_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_raw_transactions(
        self, request: PaginationParameters
    ) -> list[Raw_Transactions]:
        try:
            query = (
                select(Raw_Transactions)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No raw transactions found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Raw transactions list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching raw transactions: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_raw_transaction_by_id(
        self, raw_transaction_id: UUID
    ) -> Raw_Transactions:
        try:
            query = select(Raw_Transactions).where(
                Raw_Transactions.id == raw_transaction_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the raw transaction."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find raw transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching raw transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_raw_transaction(
        self, request: Raw_Transactions, commit: bool = True
    ) -> Raw_Transactions:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating raw transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_raw_transaction(
        self,
        raw_transaction_id: UUID,
        request: Update_Raw_Transaction,
        commit: bool = True,
    ) -> Raw_Transactions:
        try:
            values = request.model_dump(exclude_unset=True, exclude_none=True)
            if not values:
                return await self.get_raw_transaction_by_id(raw_transaction_id)

            smt = (
                update(Raw_Transactions)
                .where(Raw_Transactions.id == raw_transaction_id)
                .values(**values)
                .returning(Raw_Transactions)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the raw transaction to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception(
                "Could not find raw transaction to update: %s", nfe
            )
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating raw transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_raw_transaction(
        self, raw_transaction_id: UUID, commit: bool = True
    ) -> Raw_Transactions:
        try:
            smt = (
                delete(Raw_Transactions)
                .where(Raw_Transactions.id == raw_transaction_id)
                .returning(Raw_Transactions)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the raw transaction.",
                    be_message="Raw_Transactions not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find raw transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting raw transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe
