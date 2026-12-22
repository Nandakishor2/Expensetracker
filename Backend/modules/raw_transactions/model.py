import uuid
from datetime import date, datetime
from typing import Optional

from sqlalchemy import Enum as SQL_Enum, PrimaryKeyConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import BigInteger, Date, DateTime, Integer, String, Text

from connections.base import Base
from .schema import Payment_Method, Transaction_Direction


class Raw_Transactions(Base):
    __tablename__ = "raw_transactions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for the Raw Transaction.",
    )

    last_four: Mapped[str] = mapped_column(
        String(4),
        nullable=False,
        comment="Last 4 numbers for the account where transaction started",
    )

    institution: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Name of the institution where transaction started",
    )

    to_raw: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="raw reciever who will be end at transaction",
    )

    normalized_receiver: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Normalized receiver which will be used for future reference",
    )

    amount: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False,
        comment="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
    )

    currency_code: Mapped[str] = mapped_column(
        String(3),
        nullable=False,
        default="INR",
        server_default="INR",
        comment="Currency code of the transaction",
    )

    direction: Mapped[Transaction_Direction] = mapped_column(
        SQL_Enum(Transaction_Direction, name="enum_transaction_direction"),
        nullable=False,
        comment="Direction of the transaction",
    )

    payment_method: Mapped[Payment_Method] = mapped_column(
        SQL_Enum(Payment_Method, name="enum_payment_method"),
        nullable=False,
        comment="Payment method of the transaction",
    )

    external_ref: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
        unique=True,
        comment="External reference of the transaction",
    )

    transaction_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        comment="Date of the transaction",
    )

    confidence: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        comment="Confidence of the transaction",
    )

    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the raw transaction was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the raw transaction was updated",
    )

    __table_args__ = (PrimaryKeyConstraint("id"),)


    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the raw transaction was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the raw transaction was updated",
    )

    __table_args__ = (PrimaryKeyConstraint("id"),)