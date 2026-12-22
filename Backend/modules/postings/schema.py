from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class Posting_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    journal_entry_id: UUID = Field(
        ..., description="Foreign key referencing journal_entries table"
    )
    ledger_account_id: UUID = Field(
        ..., description="Foreign key referencing ledger_accounts table"
    )
    amount_minor: int = Field(
        ...,
        description="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
    )
    application_used: str = Field(
        ...,
        description="Name of the application used to create the transaction.",
    )
    created_at: datetime = Field(
        ..., description="Date and time when the posting was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the posting was updated"
    )


class Create_Posting(BaseModel):
    journal_entry_id: UUID = Field(
        ...,
        description="Foreign key referencing journal_entries table",
        title="Journal Entry ID",
    )
    ledger_account_id: UUID = Field(
        ...,
        description="Foreign key referencing ledger_accounts table",
        title="Ledger Account ID",
    )
    amount_minor: int = Field(
        ...,
        description="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
        title="Amount Minor",
    )
    application_used: str = Field(
        ...,
        description="Name of the application used to create the transaction.",
        title="Application Used",
        min_length=1,
        max_length=20,
    )

    @field_validator("amount_minor")
    @classmethod
    def validate_amount_nonzero(cls, value: int) -> int:
        if value == 0:
            raise ValueError("amount_minor must be non-zero")
        return value


class Update_Posting(BaseModel):
    journal_entry_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing journal_entries table",
        title="Journal Entry ID",
    )
    ledger_account_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing ledger_accounts table",
        title="Ledger Account ID",
    )
    amount_minor: Optional[int] = Field(
        None,
        description="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
        title="Amount Minor",
    )
    application_used: Optional[str] = Field(
        None,
        description="Name of the application used to create the transaction.",
        title="Application Used",
        min_length=1,
        max_length=20,
    )

    @field_validator("amount_minor")
    @classmethod
    def validate_amount_nonzero(cls, value: Optional[int]) -> Optional[int]:
        if value is not None and value == 0:
            raise ValueError("amount_minor must be non-zero")
        return value
