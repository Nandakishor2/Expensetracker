import uuid
from datetime import datetime
from typing import Optional

from sqlalchemy import Enum as SQL_Enum, PrimaryKeyConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.types import DateTime, String, Text

from connections.base import Base
from .schema import Counter_Party_Type


class Counter_Party(Base):
    __tablename__ = "counter_parties"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique Identifier for a merchant/counter party sending or receiving money",
    )

    name: Mapped[str] = mapped_column(
        String(225),
        nullable=False,
        comment="Name of the counter party/merchant raw type",
    )

    normalized_name: Mapped[str] = mapped_column(
        String(225),
        nullable=False,
        comment="Normalized name of the counter party.",
    )

    contact_type: Mapped[Optional[Counter_Party_Type]] = mapped_column(
        SQL_Enum(Counter_Party_Type, name="enum_counter_party_type"),
        nullable=True,
        comment="Type of the contact, Merchant or someone in our contact",
    )

    contact_description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
        comment="Contact identification description.",
    )

    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the counter party was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the counter party was updated",
    )

    __table_args__ = (PrimaryKeyConstraint("id"),)
