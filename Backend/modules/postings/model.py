import uuid
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    ForeignKey,
    PrimaryKeyConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import BigInteger, DateTime, String

from connections.base import Base
from modules.journal_entries.model import Journal_Entry  # noqa: F401
from modules.ledger.model import Ledger_Accounts  # noqa: F401


class Postings(Base):
    __tablename__ = "postings"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for the posting.",
    )

    journal_entry_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("journal_entries.id"),
        nullable=False,
        index=True,
        comment="Foreign key referencing journal_entries table",
    )

    ledger_account_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("ledger_accounts.id"),
        nullable=False,
        index=True,
        comment="Foreign key referencing ledger_accounts table",
    )

    amount_minor: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        comment="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
    )

    application_used: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        comment="Name of the application used to create the transaction.",
    )

    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the posting was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the posting was updated",
    )

    __table_args__ = (
        PrimaryKeyConstraint("id"),
        CheckConstraint("amount_minor != 0", name="ck_postings_amount_nonzero"),
    )
