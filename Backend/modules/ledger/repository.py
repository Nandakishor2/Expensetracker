import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Ledger_Accounts
from .schema import Update_Ledger_Account


class Ledger_Account_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_ledger_accounts(
        self, request: PaginationParameters
    ) -> list[Ledger_Accounts]:
        try:
            query = (
                select(Ledger_Accounts)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No ledger accounts found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Ledger accounts list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching ledger accounts: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_ledger_accounts_dropdown(self) -> list[dict]:
        try:
            query = select(Ledger_Accounts.id, Ledger_Accounts.name).order_by(
                Ledger_Accounts.name.asc()
            )
            result = await self.async_db.execute(query)
            items = [dict(row) for row in result.mappings().all()]

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No ledger accounts found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Ledger accounts dropdown list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception(
                "Error while fetching ledger accounts dropdown: %s", sqe
            )
            raise translate_db_exception(sqe) from sqe

    async def get_ledger_account_by_id(
        self, ledger_account_id: UUID
    ) -> Ledger_Accounts:
        try:
            query = select(Ledger_Accounts).where(
                Ledger_Accounts.id == ledger_account_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the ledger account."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find ledger account: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching ledger account: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_ledger_account(
        self, request: Ledger_Accounts, commit: bool = True
    ) -> Ledger_Accounts:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating ledger account: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_ledger_account(
        self,
        ledger_account_id: UUID,
        request: Update_Ledger_Account,
        commit: bool = True,
    ) -> Ledger_Accounts:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_ledger_account_by_id(ledger_account_id)

            smt = (
                update(Ledger_Accounts)
                .where(Ledger_Accounts.id == ledger_account_id)
                .values(**values)
                .returning(Ledger_Accounts)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the ledger account to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find ledger account to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating ledger account: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_ledger_account(
        self, ledger_account_id: UUID, commit: bool = True
    ) -> Ledger_Accounts:
        try:
            smt = (
                delete(Ledger_Accounts)
                .where(Ledger_Accounts.id == ledger_account_id)
                .returning(Ledger_Accounts)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the ledger account.",
                    be_message="Ledger_Accounts not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find ledger account: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting ledger account: %s", sqe)
            raise translate_db_exception(sqe) from sqe
