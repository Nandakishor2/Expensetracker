from datetime import date, datetime
from typing import Any, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Journal_Entry_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    effective_date: date = Field(..., description="Date of transaction")
    counter_party_id: Optional[UUID] = Field(
        None, description="Person/Merchant who is involved in the transaction"
    )
    payment_method: str = Field(..., description="Mode of Payment")
    reference_id: Optional[str] = Field(
        None, description="UPI Reference ID or payload"
    )
    meta_data: Optional[dict[str, Any]] = Field(
        None, description="Meta data if there is any."
    )
    created_at: datetime = Field(
        ..., description="Date and time when the journal entry was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the journal entry was updated"
    )


class Create_Journal_Entry(BaseModel):
    effective_date: date = Field(
        ...,
        description="Date of transaction",
        title="Effective Date",
    )
    counter_party_id: Optional[UUID] = Field(
        None,
        description="Person/Merchant who is involved in the transaction",
        title="Counter Party ID",
    )
    payment_method: str = Field(
        ...,
        description="Mode of Payment",
        title="Payment Method",
        min_length=1,
        max_length=10,
    )
    reference_id: Optional[str] = Field(
        None,
        description="UPI Reference ID or payload",
        title="Reference ID",
        min_length=1,
    )
    meta_data: Optional[dict[str, Any]] = Field(
        None,
        description="Meta data if there is any.",
        title="Meta Data",
    )


class Update_Journal_Entry(BaseModel):
    effective_date: Optional[date] = Field(
        None,
        description="Date of transaction",
        title="Effective Date",
    )
    counter_party_id: Optional[UUID] = Field(
        None,
        description="Person/Merchant who is involved in the transaction",
        title="Counter Party ID",
    )
    payment_method: Optional[str] = Field(
        None,
        description="Mode of Payment",
        title="Payment Method",
        min_length=1,
        max_length=10,
    )
    reference_id: Optional[str] = Field(
        None,
        description="UPI Reference ID or payload",
        title="Reference ID",
        min_length=1,
    )
    meta_data: Optional[dict[str, Any]] = Field(
        None,
        description="Meta data if there is any.",
        title="Meta Data",
    )
