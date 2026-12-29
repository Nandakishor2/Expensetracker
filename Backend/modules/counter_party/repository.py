import logging
from uuid import UUID

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import NOT_FOUND_EXCEPTION
from utility.normalization import normalize_name
from utility.pagination import PaginationParameters
from .model import Counter_Party
from .schema import Update_Counter_Party


class Counter_Party_Repository:
    def __init__(self, db: AsyncSession):
        self.async_db = db

    async def get_counter_parties(
        self, request: PaginationParameters
    ) -> list[Counter_Party]:
        try:
            query = (
                select(Counter_Party)
                .offset((request.page - 1) * request.limit)
                .limit(request.limit)
            )
            result = await self.async_db.execute(query)
            items = list(result.scalars().all())

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No counter parties found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Counter parties list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching counter parties: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def get_counter_parties_dropdown(self) -> list[dict]:
        try:
            query = select(Counter_Party.id, Counter_Party.name).order_by(
                Counter_Party.name.asc()
            )
            result = await self.async_db.execute(query)
            items = [dict(row) for row in result.mappings().all()]

            if not items:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="No counter parties found"
                )

            return items

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Counter parties dropdown list is empty: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception(
                "Error while fetching counter parties dropdown: %s", sqe
            )
            raise translate_db_exception(sqe) from sqe

    async def get_counter_party_by_id(
        self, counter_party_id: UUID
    ) -> Counter_Party:
        try:
            query = select(Counter_Party).where(
                Counter_Party.id == counter_party_id
            )
            result = await self.async_db.execute(query)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={}, fe_message="Could not find the counter party."
                )

            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find counter party: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while fetching counter party: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def create_counter_party(
        self, request: Counter_Party, commit: bool = True
    ) -> Counter_Party:
        try:
            self.async_db.add(request)
            if commit:
                await self.async_db.commit()
                await self.async_db.refresh(request)
            return request
        except SQLAlchemyError as sqe:
            logging.exception("Error while creating counter party: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def update_counter_party(
        self,
        counter_party_id: UUID,
        request: Update_Counter_Party,
        commit: bool = True,
    ) -> Counter_Party:
        try:
            values = request.model_dump(exclude_defaults=True, exclude_none=True)
            if not values:
                return await self.get_counter_party_by_id(counter_party_id)
            if "name" in values:
                values["normalized_name"] = normalize_name(values["name"])

            smt = (
                update(Counter_Party)
                .where(Counter_Party.id == counter_party_id)
                .values(**values)
                .returning(Counter_Party)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the counter party to update.",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find counter party to update: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while updating counter party: %s", sqe)
            raise translate_db_exception(sqe) from sqe

    async def delete_counter_party(
        self, counter_party_id: UUID, commit: bool = True
    ) -> Counter_Party:
        try:
            smt = (
                delete(Counter_Party)
                .where(Counter_Party.id == counter_party_id)
                .returning(Counter_Party)
            )

            result = await self.async_db.execute(smt)
            item = result.scalar_one_or_none()

            if item is None:
                raise NOT_FOUND_EXCEPTION(
                    details={},
                    fe_message="Could not find the counter party.",
                    be_message="Counter_Party not found",
                )

            if commit:
                await self.async_db.commit()
            return item

        except NOT_FOUND_EXCEPTION as nfe:
            logging.exception("Could not find counter party: %s", nfe)
            raise nfe

        except SQLAlchemyError as sqe:
            logging.exception("Error while deleting counter party: %s", sqe)
            raise translate_db_exception(sqe) from sqe
