import uuid
from datetime import date, datetime
from typing import Any, Optional

from sqlalchemy import ForeignKey, PrimaryKeyConstraint, func , Enum as SQL_Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Date, DateTime, JSON, String, Text

from connections.base import Base
from modules.counter_party.model import Counter_Party  # noqa: F401
from modules.raw_transactions.schema import Applications, Payment_Method

class Journal_Entry(Base):
    __tablename__ = "journal_entries"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for the Journal Entry.",
    )

    effective_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        comment="Date of transaction",
    )

    counter_party_id: Mapped[Optional[uuid.UUID]] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("counter_parties.id"),
        nullable=True,
        index=True,
        comment="Person/Merchant who is involved in the transaction",
    )

    payment_method: Mapped[Payment_Method] = mapped_column(
        SQL_Enum(Payment_Method, name="enum_payment_method"),
        nullable=False,
        comment="Payment method of the transaction",
    )

    application: Mapped[Applications] = mapped_column(
        SQL_Enum(Applications, name="enum_applications"),
        nullable=False,
        comment="Application used for the transaction",
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Description explaining the purpose of the transaction",
    )

    reference_id: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        unique=True,
        comment="UPI Reference ID or payload",
    )

    meta_data: Mapped[Optional[dict[str, Any]]] = mapped_column(
        JSON,
        nullable=True,
        comment="Meta data if there is any.",
    )

    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the journal entry was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the journal entry was updated",
    )

    __table_args__ = (PrimaryKeyConstraint("id"),)
