from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Financial_Source_Type(str, Enum):
    """Account Type Enum"""

    Savings = "Savings"
    Current = "Current"
    Salary = "Salary"
    FixedDeposit = "FixedDeposit"
    RecurringDeposit = "RecurringDeposit"
    Loan = "Loan"
    CreditCard = "CreditCard"


class Financial_Source_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    source_type: Financial_Source_Type = Field(..., description="Type of financial source")
    is_active: bool = Field(..., description="Flag to activate or deactivate the financial source")
    source_description: str = Field(..., description="Description of the financial source")
    created_at: datetime = Field(..., description="Date and time when the financial source was created")
    updated_at: datetime = Field(..., description="Date and time when the financial source was updated")


class Create_Financial_Source(BaseModel):
    source_type: Financial_Source_Type = Field(
        default=Financial_Source_Type.Savings,
        description="Type of financial source",
        title="Source Type",
    )
    is_active: bool = Field(
        default=True,
        description="Flag to activate or deactivate the financial source",
        title="Is Active",
    )
    source_description: str = Field(
        ...,
        description="Description of the financial source",
        title="Source Description",
        min_length=1,
        max_length=100,
    )


class Update_Financial_Source(BaseModel):
    source_type: Optional[Financial_Source_Type] = Field(
        None,
        description="Type of financial source",
        title="Source Type",
    )
    is_active: Optional[bool] = Field(
        None,
        description="Flag to activate or deactivate the financial source",
        title="Is Active",
    )
    source_description: Optional[str] = Field(
        None,
        description="Description of the financial source",
        title="Source Description",
        min_length=1,
        max_length=100,
    )
