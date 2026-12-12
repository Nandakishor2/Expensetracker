import uuid
from datetime import datetime

from sqlalchemy import (
    DateTime,
    Enum as SQL_Enum,
    ForeignKey,
    PrimaryKeyConstraint,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from connections.base import Base
from .schema import OutboxProcessStatus


class Gmail_Transaction(Base):
    __tablename__ = "gmail_transactions_raw"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique identifier for the gmail transaction",
    )
    gmail_thread_id: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        comment="Thread ID of gmail used to find the linking and followup message.",
    )
    gmail_history_id: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
        comment="History ID of gmail used to find the linking and followup message.",
    )
    gmail_subject: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Subject of the gmail.",
    )
    gmail_html_raw : Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Actual raw html content of the gmail.",
    )
    gmail_message_snippet: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Actual message/text content in Gmail.",
    )
    email_sender: Mapped[str] = mapped_column(
        Text,
        nullable=False,
        comment="Actual email sender, Email Source.",
    )
    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the gmail transaction was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the gmail transaction was updated",
    )

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )


# Internal
class Gmail_Outbox_Transaction(Base):
    __tablename__ = "gmail_outbox_transactions_raw"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4,
        index=True,
        comment="Unique identifier for the gmail outbox transaction",
    )
    gmail_transaction_raw_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("gmail_transactions_raw.id"),
        nullable=False,
        index=True,
        comment="Foreign key referencing gmail_transactions_raw table.",
    )
    gmail_transaction_status: Mapped[OutboxProcessStatus] = mapped_column(
        SQL_Enum(OutboxProcessStatus, name="enum_outbox_transaction_status"),
        nullable=False,
        default=OutboxProcessStatus.PENDING,
        server_default=OutboxProcessStatus.PENDING.value,
        comment="Gmail transaction status.",
    )
    # Internal
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        comment="Date and time when the gmail outbox transaction was created",
    )
    # Internal
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
        comment="Date and time when the gmail outbox transaction was updated",
    )

    gmail_transaction: Mapped["Gmail_Transaction"] = relationship("Gmail_Transaction")

    __table_args__ = (
        PrimaryKeyConstraint("id"),
    )