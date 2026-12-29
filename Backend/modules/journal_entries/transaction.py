import logging

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import translate_db_exception
from exceptions.database import Database_Exception
from modules.postings.exception import Netsum_Not_Zero
from modules.postings.model import Postings
from modules.postings.repository import Posting_Repository
from .exception import Journal_Entry_Exception
from .model import Journal_Entry
from .repository import Journal_Entry_Repository
from .schema import Create_Journal_Entry

logger = logging.getLogger(__name__)


async def create_journal(
    db: AsyncSession, data: Create_Journal_Entry
) -> tuple[Journal_Entry, list[Postings]]:
    """Atomically create a Journal_Entry and its balanced Postings in one DB transaction."""
    try:

        journal_repository = Journal_Entry_Repository(db)
        posting_repository = Posting_Repository(db)

        # Step 1: Insert parent Journal_Entry without committing, then flush to populate id.
        new_journal = await journal_repository.create_journal_entry(
            request=Journal_Entry(**data.model_dump(exclude={"postings"})),
            commit=False,
        )
        await db.flush()

        # Step 2: Insert child Postings referencing new_journal.id in the same transaction.
        new_postings : list[Postings] = [  Postings(
                **posting_data.model_dump(),
                journal_entry_id=new_journal.id,
            ) for posting_data in data.postings
        ]
       
        created_postings = await posting_repository.create_bulk_posting(
                request=new_postings,
                commit=False,
        )
       

        await db.commit()
        await db.refresh(new_journal)
        for posting in created_postings:
            await db.refresh(posting)

        return new_journal, created_postings

    except (Database_Exception, Netsum_Not_Zero, Journal_Entry_Exception):
        await db.rollback()
        raise
    except SQLAlchemyError as sqe:
        await db.rollback()
        logger.exception("Database error while creating journal with postings")
        raise translate_db_exception(sqe) from sqe
    except Exception as e:
        await db.rollback()
        logger.exception("Unexpected error while creating journal with postings")
        raise Journal_Entry_Exception(
            details={},
            fe_message="Some error occurred while creating a Journal",
            be_message=f"Some error occurred while creating a journal: {e}",
        ) from e
