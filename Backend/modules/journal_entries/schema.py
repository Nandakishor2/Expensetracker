from datetime import date, datetime
from typing import Any, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from modules.raw_transactions.schema import Applications, Payment_Method

from modules.postings.schema import Create_Multiple_Posting_Base , Create_Posting_Base

class Journal_Entry_Dropdown_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str = Field(
        ..., description="Description explaining the purpose of the transaction"
    )


class Journal_Entry_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    effective_date: date = Field(..., description="Date of transaction")
    counter_party_id: Optional[UUID] = Field(
        None, description="Person/Merchant who is involved in the transaction"
    )
    payment_method: Payment_Method = Field(..., description="Mode of Payment")
    application: Applications = Field(
        ..., description="Application used for the transaction"
    )
    description: str = Field(
        ..., description="Description explaining the purpose of the transaction"
    )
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


class Create_Journal_Entry(Create_Multiple_Posting_Base):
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
    payment_method: Payment_Method = Field(
        ...,
        description="Mode of Payment",
        title="Payment Method",
    )
    application: Applications = Field(
        ...,
        description="Application used for the transaction",
        title="Application",
    )
    description: str = Field(
        ...,
        description="Description explaining the purpose of the transaction",
        title="Description",
        min_length=1,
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
    payment_method: Optional[Payment_Method] = Field(
        None,
        description="Mode of Payment",
        title="Payment Method",
    )
    application: Optional[Applications] = Field(
        None,
        description="Application used for the transaction",
        title="Application",
    )
    description: Optional[str] = Field(
        None,
        description="Description explaining the purpose of the transaction",
        title="Description",
        min_length=1,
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
