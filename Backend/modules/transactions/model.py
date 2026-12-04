import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    Enum as SQL_Enum,
    ForeignKey,
    Numeric,
    PrimaryKeyConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import DateTime,String

from connections.base import Base
from modules.applications.model import Transaction_Applications
from modules.financial_sources.model import Financial_Sources
from modules.expenditure.model import Expenditure
from .schema import TransactionType,TransactionStatus


class Transactions(Base):
    __tablename__ = "transactions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        unique=True,
        nullable=False,
        default=uuid.uuid4,
        index=True,
        comment="Unique identifier for the transaction",
    )
    transaction_type: Mapped[TransactionType] = mapped_column(
        SQL_Enum(TransactionType, name="enum_transaction_type"),
        default=TransactionType.EXPENSE,
        server_default=TransactionType.EXPENSE.value,
        nullable=False,
        comment="Type of transaction (INCOME, EXPENSE, TRANSFER, REFUND, etc.)",
    )

    transaction_status : Mapped[TransactionStatus] = mapped_column(
        SQL_Enum(TransactionStatus,name= "enum_transaction_status"),
        default=TransactionStatus.PENDING,
        server_default=TransactionStatus.PENDING.value,
        nullable=False,
        comment="transaction status..."
    )

    transaction_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
        comment="Transaction amount (must be strictly positive)",
    )
    financial_source_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("financial_sources.id"),
        nullable=False,
        index=True,
        comment="Foreign key referencing financial_sources table",
    )
    application_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("transaction_apps.id"),
        nullable=False,
        index=True,
        comment="Foreign key referencing transaction_apps table",
    )
    expenditure_id : Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("expenditure.id"),
        nullable=False,
        index=True,
        comment="Foreign key expenditure table",
    )

    transaction_note : Mapped[str] = mapped_column(
        String(500),
        nullable=False,
        comment="Notes for the reason of transaction"
    )
    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the transaction was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the transaction was updated",
    )

    financial_source: Mapped[Financial_Sources] = relationship("Financial_Sources")
    transaction_app: Mapped[Transaction_Applications] = relationship(
        "Transaction_Applications"
    )

    expenditure : Mapped[Expenditure] = relationship("Expenditure")



    __table_args__ = (
        PrimaryKeyConstraint("id"),
        CheckConstraint(
            "transaction_amount > 0",
            name="check_transaction_amount_is_positive",
        ),
    )
