from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ReceivableStatus(str, Enum):
    OPEN = "OPEN"                         # Nothing repaid yet
    PARTIALLY_SETTLED = "PARTIALLY_SETTLED"
    SETTLED = "SETTLED"                   # Fully collected back
    WRITTEN_OFF = "WRITTEN_OFF"           # Convert this to expense.


class Receivable_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    person_name: str = Field(
        ..., description="Name of the user who has taken credit from me."
    )
    principle_amount: Decimal = Field(
        ..., description="Amount actually lent to a person."
    )
    remaining_amount: Decimal = Field(
        ..., description="Amount pending to be paid"
    )
    due_date: Optional[datetime] = Field(
        None, description="Date and time when person told he will return the money."
    )
    recievable_status: ReceivableStatus = Field(
        ..., description="Current settlement status of the receivable"
    )
    expenditure_id: UUID = Field(
        ..., description="Expenditure foreign key."
    )
    created_at: datetime = Field(
        ..., description="Date and time when the receivable was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the receivable was updated"
    )


class Create_Receivable(BaseModel):
    person_name: str = Field(
        ...,
        description="Name of the user who has taken credit from me.",
        title="Person Name",
        min_length=1,
        max_length=150,
    )
    principle_amount: Decimal = Field(
        ...,
        description="Amount actually lent to a person.",
        title="Principle Amount",
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    due_date: Optional[datetime] = Field(
        None,
        description="Date and time when person told he will return the money.",
        title="Due Date",
    )
    recievable_status: ReceivableStatus = Field(
        default=ReceivableStatus.OPEN,
        description="Current settlement status of the receivable",
        title="Receivable Status",
    )
    expenditure_id: UUID = Field(
        ...,
        description="Expenditure foreign key.",
        title="Expenditure ID",
    )


class Update_Receivable(BaseModel):
    person_name: Optional[str] = Field(
        None,
        description="Name of the user who has taken credit from me.",
        title="Person Name",
        min_length=1,
        max_length=150,
    )
    principle_amount: Optional[Decimal] = Field(
        None,
        description="Amount actually lent to a person.",
        title="Principle Amount",
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    due_date: Optional[datetime] = Field(
        None,
        description="Date and time when person told he will return the money.",
        title="Due Date",
    )
    recievable_status: Optional[ReceivableStatus] = Field(
        None,
        description="Current settlement status of the receivable",
        title="Receivable Status",
    )
    expenditure_id: Optional[UUID] = Field(
        None,
        description="Expenditure foreign key.",
        title="Expenditure ID",
    )
