from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Investment_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    investment_number: str = Field(..., description="Investment Account number")
    investment_name: str = Field(..., description="Investment name")
    investment_amount: Decimal = Field(..., description="Investment Amount")
    financial_source_id: UUID = Field(
        ..., description="Foreign key referencing financial_sources table"
    )
    created_at: datetime = Field(
        ..., description="Date and time when the investment was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the investment was updated"
    )


class Create_Investment(BaseModel):
    investment_number: str = Field(
        ...,
        description="Investment Account number",
        title="Investment Number",
        min_length=1,
    )
    investment_name: str = Field(
        ...,
        description="Investment name",
        title="Investment Name",
        min_length=1,
    )
    investment_amount: Decimal = Field(
        ...,
        description="Investment Amount",
        title="Investment Amount",
        ge=0,
    )
    financial_source_id: UUID = Field(
        ...,
        description="Foreign key referencing financial_sources table",
        title="Financial Source ID",
    )


class Update_Investment(BaseModel):
    investment_number: Optional[str] = Field(
        None,
        description="Investment Account number",
        title="Investment Number",
        min_length=1,
    )
    investment_name: Optional[str] = Field(
        None,
        description="Investment name",
        title="Investment Name",
        min_length=1,
    )
    investment_amount: Optional[Decimal] = Field(
        None,
        description="Investment Amount",
        title="Investment Amount",
        ge=0,
    )
    financial_source_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing financial_sources table",
        title="Financial Source ID",
    )
