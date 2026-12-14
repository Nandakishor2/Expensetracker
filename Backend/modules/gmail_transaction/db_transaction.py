import logging

from sqlalchemy.ext.asyncio import AsyncSession

from .exception import Create_Gmail_Transaction_Error
from .model import Gmail_Outbox_Transaction, Gmail_Transaction
from .repository import (
    Gmail_Outbox_Transaction_Repository,
    Gmail_Transaction_Repository,
)
from .schema import Create_Gmail_Transaction


async def create_email_transaction(
    create_payload: Create_Gmail_Transaction, db: AsyncSession
) -> Gmail_Outbox_Transaction:
    try:
        gmail_transaction_repository = Gmail_Transaction_Repository(db=db)
        gmail_outbox_transaction_repository = Gmail_Outbox_Transaction_Repository(db=db)

        new_gmail_transaction = (
            await gmail_transaction_repository.create_gmail_transaction(
                request=Gmail_Transaction(**create_payload.model_dump()),
                commit=False,
            )
        )
        await db.flush()

        result = await gmail_outbox_transaction_repository.create_outbox_transaction(
            request=Gmail_Outbox_Transaction(
                gmail_transaction_raw_id=new_gmail_transaction.id
            ),
            commit=False,
        )

        await db.commit()
        await db.refresh(new_gmail_transaction)

        return result
    except Exception as e:
        await db.rollback()
        logging.exception("Could not create email transaction record")
        raise Create_Gmail_Transaction_Error(
            details={"message": "Could not create an email transaction record"},
            fe_message="Could not create email transaction record",
            be_message=f"DB error creating email transaction: {e}",
        ) from e
