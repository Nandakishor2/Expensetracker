import logging

from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_worker_db_context, run_in_worker_loop
from exceptions.database import Database_Exception
from .exception import Create_Gmail_Transaction_Error
from .model import Gmail_Outbox_Transaction, Gmail_Transaction
from .repository import (
    Gmail_Outbox_Transaction_Repository,
    Gmail_Transaction_Repository,
)
from .schema import Create_Gmail_Transaction

logger = logging.getLogger(__name__)


async def _insert_raw_gmail_transaction(
    create_payload: Create_Gmail_Transaction, db: AsyncSession
) -> Gmail_Transaction:
    """Insert a raw Gmail_Transaction row and flush to obtain its generated ID."""
    try:
        repo = Gmail_Transaction_Repository(db=db)
        tx = await repo.create_gmail_transaction(
            request=Gmail_Transaction(**create_payload.model_dump()),
            commit=False,
        )
        await db.flush()
        return tx
    except Database_Exception:
        raise
    except Exception as e:
        logger.exception("Failed inserting raw Gmail_Transaction record")
        raise Create_Gmail_Transaction_Error(
            details={"message": "Failed to insert raw Gmail transaction"},
            fe_message="Could not create email transaction record",
            be_message=f"Error inserting Gmail_Transaction: {e}",
        ) from e


async def _insert_outbox_gmail_transaction(
    raw_tx_id, db: AsyncSession
) -> Gmail_Outbox_Transaction:
    """Insert a Gmail_Outbox_Transaction row linked to the raw Gmail transaction."""
    try:
        repo = Gmail_Outbox_Transaction_Repository(db=db)
        return await repo.create_outbox_transaction(
            request=Gmail_Outbox_Transaction(gmail_transaction_raw_id=raw_tx_id),
            commit=False,
        )
    except Database_Exception:
        raise
    except Exception as e:
        logger.exception("Failed inserting Gmail_Outbox_Transaction record")
        raise Create_Gmail_Transaction_Error(
            details={"message": "Failed to insert Gmail outbox transaction"},
            fe_message="Could not create email transaction record",
            be_message=f"Error inserting Gmail_Outbox_Transaction: {e}",
        ) from e


async def create_email_transaction(
    create_payload: Create_Gmail_Transaction, db: AsyncSession
) -> Gmail_Outbox_Transaction:
    """Atomically create raw and outbox Gmail transaction records."""
    try:
        new_gmail_transaction = await _insert_raw_gmail_transaction(create_payload, db)
        result = await _insert_outbox_gmail_transaction(new_gmail_transaction.id, db)

        await db.commit()
        await db.refresh(new_gmail_transaction)
        await db.refresh(result)

        return result
    except Create_Gmail_Transaction_Error:
        await db.rollback()
        raise
    except Database_Exception as dbe:
        await db.rollback()
        logger.error("Database error creating email transaction: %s", dbe.be_message)
        raise Create_Gmail_Transaction_Error(
            details=dbe.details,
            fe_message="Could not create email transaction record",
            be_message=f"DB error creating email transaction: {dbe.be_message}",
        ) from dbe
    except Exception as e:
        await db.rollback()
        logger.exception("Could not create email transaction record")
        raise Create_Gmail_Transaction_Error(
            details={"message": "Could not create an email transaction record"},
            fe_message="Could not create email transaction record",
            be_message=f"Unexpected error creating email transaction: {e}",
        ) from e


async def _create_email_transaction_in_worker(
    create_payload: Create_Gmail_Transaction,
) -> Gmail_Outbox_Transaction:
    async with get_worker_db_context() as db:
        return await create_email_transaction(create_payload, db)


def save_email_transaction(
    create_payload: Create_Gmail_Transaction,
) -> Gmail_Outbox_Transaction:
    """Persist raw and outbox Gmail transactions from any synchronous worker thread."""
    return run_in_worker_loop(_create_email_transaction_in_worker(create_payload))
