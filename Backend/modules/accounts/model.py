import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import ForeignKey, PrimaryKeyConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import DECIMAL, DateTime, String, Text

from connections.base import Base
from modules.financial_sources.model import Financial_Sources


class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique identifier for the account",
    )
    account_number: Mapped[str] = mapped_column(
        Text,
        unique=True,
        nullable=False,
        comment="Account number of the account",
    )
    ifscCode: Mapped[str] = mapped_column(
        String,
        unique=True,
        nullable=False,
        comment="IFSC code of the bank account",
    )
    bankName: Mapped[str] = mapped_column(
        String,
        nullable=False,
        comment="Bank name of the account",
    )
    closingBalance: Mapped[Decimal] = mapped_column(
        DECIMAL,
        nullable=False,
        comment="Account closing balance",
    )
    financial_source_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("financial_sources.id"),
        nullable=False,
        index=True,
        comment="Foreign key referencing financial_sources table",
    )
    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the account was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the account was updated",
    )

    financial_source: Mapped["Financial_Sources"] = relationship("Financial_Sources")

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )
