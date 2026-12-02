import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Account
from .schema import Update_Account


class Account_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_accounts(self, request: PaginationParameters) -> list[Account]:
        try:
            query = (
                select(Account)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="No accounts found")

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Account list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching accounts: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_account_by_id(self, account_id: UUID) -> Account:
        try:
            query = select(Account).where(Account.id == account_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="Could not find the account.")

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find account: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching account: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_account(self, request: Account, commit: bool = True) -> Account:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating account: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_account(
        self, account_id: UUID, request: Update_Account, commit: bool = True
    ) -> Account:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_account_by_id(account_id)

            smt = (
                update(Account)
                .where(Account.id == account_id)
                .values(**values)
                .returning(Account)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the account to update."
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find account to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating account: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_account(self, account_id: UUID, commit: bool = True) -> Account:
        try:
            smt = (
                delete(Account)
                .where(Account.id == account_id)
                .returning(Account)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the account.",
                    be_message="Account not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find account: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting account: %s", sqe)
            raise translate_db_exception(sqe) from sqe
