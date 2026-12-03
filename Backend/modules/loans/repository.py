import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.pagination import PaginationParameters
from .model import Loans
from .schema import Update_Loan


class Loan_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_loans(self, request: PaginationParameters) -> list[Loans]:
        try:
            query = (
                select(Loans)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="No loans found")

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Loan list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching loans: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_loan_by_id(self, loan_id: UUID) -> Loans:
        try:
            query = select(Loans).where(Loans.id == loan_id)
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(details={}, fe_message="Could not find the loan.")

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find loan: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching loan: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_loan(self, request: Loans, commit: bool = True) -> Loans:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating loan: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_loan(
        self, loan_id: UUID, request: Update_Loan, commit: bool = True
    ) -> Loans:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_loan_by_id(loan_id)

            smt = (
                update(Loans)
                .where(Loans.id == loan_id)
                .values(**values)
                .returning(Loans)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the loan to update."
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find loan to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating loan: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_loan(self, loan_id: UUID, commit: bool = True) -> Loans:
        try:
            smt = (
                delete(Loans)
                .where(Loans.id == loan_id)
                .returning(Loans)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the loan.",
                    be_message="Loans not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find loan: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting loan: %s", sqe)
            raise translate_db_exception(sqe) from sqe
