import uuid
from datetime import datetime

from sqlalchemy import Enum as SQL_Enum, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Boolean, DateTime, String

from connections.base import Base
from .schema import ExpenseCategory


class Expenditure(Base):
    __tablename__ = "expenditure"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
        comment="Unique identifier for the expenditure",
    )
    expenditure_category: Mapped[ExpenseCategory] = mapped_column(
        SQL_Enum(ExpenseCategory, name="enum_expense_category"),
        nullable=False,
        comment="Category of the expenditure",
    )
    expenditure_description: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Name or description of the expenditure target (e.g., HDFC EMI, Father, BESCOM)",
    )
    is_recurring: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=False,
        comment="Whether this is a recurring monthly obligation",
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        comment="Soft-delete flag to archive completed loans or old bills",
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the expenditure was created",
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the expenditure was updated",
    )