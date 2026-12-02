import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Transactions
from .schema import Update_Transaction


class Transaction_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_transactions(
        self, request: PaginationParameters
    ) -> list[Transactions]:
        try:
            query = (
                select(Transactions)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No transactions found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Transaction list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching transactions: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_transaction_by_id(
        self, transaction_id: UUID
    ) -> Transactions:
        try:
            query = select(Transactions).where(Transactions.id == transaction_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the transaction."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_transaction(
        self, request: Transactions, commit: bool = True
    ) -> Transactions:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_multiple_transaction(
        self, request: list[Transactions], commit: bool = True
    ) -> list[Transactions]:
        try:
            self.async_db.add_all(request)
            if commit:
                await self.async_db.commit()
                for item in request:
                    await self.async_db.refresh(item)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating multiple transactions: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_transaction(
        self,
        transaction_id: UUID,
        request: Update_Transaction,
        commit: bool = True,
    ) -> Transactions:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_transaction_by_id(transaction_id)

            smt = (
                update(Transactions)
                .where(Transactions.id == transaction_id)
                .values(**values)
                .returning(Transactions)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the transaction to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find transaction to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_transaction(
        self, transaction_id: UUID, commit: bool = True
    ) -> Transactions:
        try:
            smt = (
                delete(Transactions)
                .where(Transactions.id == transaction_id)
                .returning(Transactions)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the transaction.",
                    be_message="Transactions not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find transaction: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting transaction: %s", sqe)
            raise translate_db_exception(sqe) from sqe
