import uuid
from datetime import datetime
from decimal import Decimal
from typing import Optional

from sqlalchemy import (
    DateTime,
    Enum as SQL_Enum,
    ForeignKey,
    Numeric,
    PrimaryKeyConstraint,
    String,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from connections.base import Base
from modules.expenditure.model import Expenditure
from .schema import ReceivableStatus


class Recievables(Base):
    __tablename__ = "recievables"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for recievables",
    )
    person_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
        comment="Name of the user who has taken credit from me.",
    )
    principle_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
        comment="Amount actually lent to a person.",
    )
    # Internal, Must be same as principal when started.
    remaining_amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
        comment="Amount pending to be paid",
    )
    due_date: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
        comment="Date and time when person told he will return the money.",
    )
    recievable_status: Mapped[ReceivableStatus] = mapped_column(
        SQL_Enum(ReceivableStatus, name="enum_recievable_status"),
        nullable=False,
        default=ReceivableStatus.OPEN,
        server_default=ReceivableStatus.OPEN.value,
        comment="Current settlement status of the receivable",
    )
    expenditure_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("expenditure.id"),
        nullable=False,
        index=True,
        comment="Expenditure foreign key.",
    )
    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the receivable was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the receivable was updated",
    )

    expenditure: Mapped[Expenditure] = relationship("Expenditure")

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )
