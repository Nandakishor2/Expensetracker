import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import ForeignKey, PrimaryKeyConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.types import DECIMAL, DateTime, String, Text

from connections.base import Base
from modules.financial_sources.model import Financial_Sources


class Loans(Base):
    __tablename__ = "loans"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique identifier for the loan",
    )
    loan_number: Mapped[str] = mapped_column(
        Text,
        unique=True,
        nullable=False,
        comment="Loan account or reference number",
    )
    lender_name: Mapped[str] = mapped_column(
        String,
        nullable=False,
        comment="Lender or bank name",
    )
    loan_amount: Mapped[Decimal] = mapped_column(
        DECIMAL,
        nullable=False,
        comment="Principal loan amount",
    )
    emi_amount: Mapped[Decimal] = mapped_column(
        DECIMAL,
        nullable=False,
        comment="Equated monthly installment amount",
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
        comment="Date and time when the loan was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the loan was updated",
    )

    financial_source: Mapped["Financial_Sources"] = relationship("Financial_Sources")

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )
