import uuid
from datetime import datetime

from sqlalchemy import Enum as SQL_Enum, PrimaryKeyConstraint, func, text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import Boolean, DateTime, String

from connections.base import Base
from .schema import Financial_Source_Type


class Financial_Sources(Base):
    __tablename__ = "financial_sources"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique identifier for the financial source",
    )
    source_type: Mapped[Financial_Source_Type] = mapped_column(
        SQL_Enum(Financial_Source_Type, name="enum_financial_source"),
        nullable=False,
        default=Financial_Source_Type.Savings,
        server_default=Financial_Source_Type.Savings.value,
        comment="Type of financial source",
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
        server_default=text("true"),
        comment="Flag to activate or deactivate the financial source",
    )

    source_description: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
        comment="Description of the financial source",
    )
    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the financial source was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the financial source was updated",
    )

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )
