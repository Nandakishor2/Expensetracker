import uuid
from datetime import datetime

from sqlalchemy import Enum as SQL_Enum, PrimaryKeyConstraint, func, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Boolean, DateTime, String

from connections.base import Base
from .schema import Ledger_Classification


class Ledger_Accounts(Base):
    __tablename__ = "ledger_accounts"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for the ledger.",
    )

    ledger_classification: Mapped[Ledger_Classification] = mapped_column(
        SQL_Enum(Ledger_Classification, name="enum_ledger_classification"),
        nullable=False,
        comment="Classification of accounts",
    )

    name: Mapped[str] = mapped_column(
        String(225),
        nullable=False,
        comment="Name of the ledger account",
    )

    currency_code: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        default="INR",
        server_default="INR",
        comment="Currency of the money",
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=text("true"),
        comment="Boolean fields to idenify this ledger account is active or not.",
    )

    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the ledger account was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the ledger account was updated",
    )

    __table_args__ = (PrimaryKeyConstraint("id"),)