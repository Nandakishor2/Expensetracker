import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import PrimaryKeyConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import DateTime, String

from connections.base import Base


class Transaction_Applications(Base):
    __tablename__ = "transaction_apps"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        unique=True,
        nullable=False,
        default=uuid.uuid4,
        index=True,
        comment="Unique identifier for apps that handle transactions",
    )
    app_name: Mapped[Optional[str]] = mapped_column(
        String(),
        nullable=True,
        index=True,
        unique=True,
        comment="Name of the app",
    )
    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the transaction application was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the transaction application was updated",
    )

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )
