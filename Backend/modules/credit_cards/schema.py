from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Credit_Card_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    card_number: str = Field(..., description="Credit card number")
    bankName: str = Field(..., description="Issuing bank name")
    credit_limit: Decimal = Field(..., description="Credit card spending limit")
    financial_source_id: UUID = Field(..., description="Foreign key referencing financial_sources table")
    created_at: datetime = Field(..., description="Date and time when the credit card was created")
    updated_at: datetime = Field(..., description="Date and time when the credit card was updated")


class Create_Credit_Card(BaseModel):
    card_number: str = Field(
        ..., description="Credit card number", title="Card Number", min_length=1
    )
    bankName: str = Field(
        ..., description="Issuing bank name", title="Bank Name", min_length=1
    )
    credit_limit: Decimal = Field(
        ..., description="Credit card spending limit", title="Credit Limit", gt=0
    )
    financial_source_id: UUID = Field(
        ..., description="Foreign key referencing financial_sources table", title="Financial Source ID"
    )


class Update_Credit_Card(BaseModel):
    card_number: Optional[str] = Field(
        None, description="Credit card number", title="Card Number", min_length=1
    )
    bankName: Optional[str] = Field(
        None, description="Issuing bank name", title="Bank Name", min_length=1
    )
    credit_limit: Optional[Decimal] = Field(
        None, description="Credit card spending limit", title="Credit Limit", gt=0
    )
    financial_source_id: Optional[UUID] = Field(
        None, description="Foreign key referencing financial_sources table", title="Financial Source ID"
    )
