from datetime import datetime
from enum import StrEnum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class OutboxProcessStatus(StrEnum):
    PENDING = "PENDING"
    QUEUED = "QUEUED"
    PROCESSING = "PROCESSING"
    RETRY = "RETRY"
    COMPLETED = "COMPLETED"
    IGNORED = "IGNORED"
    FAILED = "FAILED"


class Gmail_Transaction_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    gmail_thread_id: str = Field(
        ...,
        description="Thread ID of gmail used to find the linking and followup message.",
    )
    gmail_history_id: str = Field(
        ...,
        description="History ID of gmail used to find the linking and followup message.",
    )
    gmail_subject: str = Field(
        ..., description="Subject of the gmail."
    )
    gmail_html_raw: str = Field(
        ..., description="Actual raw html content of the gmail."
    )
    gmail_message_snippet: str = Field(
        ..., description="Actual message/text content in Gmail."
    )
    email_sender: str = Field(
        ..., description="Actual email sender, Email Source."
    )
    created_at: datetime = Field(
        ..., description="Date and time when the gmail transaction was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the gmail transaction was updated"
    )


class Create_Gmail_Transaction(BaseModel):
    gmail_thread_id: str = Field(
        ...,
        description="Thread ID of gmail used to find the linking and followup message.",
        title="Gmail Thread ID",
        min_length=1,
        max_length=64,
    )
    gmail_history_id: str = Field(
        ...,
        description="History ID of gmail used to find the linking and followup message.",
        title="Gmail History ID",
        min_length=1,
        max_length=64,
    )
    gmail_subject: str = Field(
        ...,
        description="Subject of the gmail.",
        title="Gmail Subject",
        min_length=1,
    )
    gmail_html_raw: str = Field(
        ...,
        description="Actual raw html content of the gmail.",
        title="Gmail HTML Raw",
        min_length=1,
    )
    gmail_message_snippet: str = Field(
        ...,
        description="Actual message/text content in Gmail.",
        title="Gmail Message Snippet",
        min_length=1,
    )
    email_sender: str = Field(
        ...,
        description="Actual email sender, Email Source.",
        title="Email Sender",
        min_length=1,
    )


class Update_Gmail_Transaction(BaseModel):
    gmail_thread_id: Optional[str] = Field(
        None,
        description="Thread ID of gmail used to find the linking and followup message.",
        title="Gmail Thread ID",
        min_length=1,
        max_length=64,
    )
    gmail_history_id: Optional[str] = Field(
        None,
        description="History ID of gmail used to find the linking and followup message.",
        title="Gmail History ID",
        min_length=1,
        max_length=64,
    )
    gmail_subject: Optional[str] = Field(
        None,
        description="Subject of the gmail.",
        title="Gmail Subject",
        min_length=1,
    )
    gmail_html_raw: Optional[str] = Field(
        None,
        description="Actual raw html content of the gmail.",
        title="Gmail HTML Raw",
        min_length=1,
    )
    gmail_message_snippet: Optional[str] = Field(
        None,
        description="Actual message/text content in Gmail.",
        title="Gmail Message Snippet",
        min_length=1,
    )
    email_sender: Optional[str] = Field(
        None,
        description="Actual email sender, Email Source.",
        title="Email Sender",
        min_length=1,
    )
