from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Account_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    account_number: str = Field(..., description="Account number of the account")
    ifscCode: str = Field(..., description="IFSC code of the bank account")
    bankName: str = Field(..., description="Bank name of the account")
    closingBalance: Decimal = Field(..., description="Account closing balance")
    financial_source_id: UUID = Field(..., description="Foreign key referencing financial_sources table")
    created_at: datetime = Field(..., description="Date and time when the account was created")
    updated_at: datetime = Field(..., description="Date and time when the account was updated")


class Create_Account(BaseModel):
    account_number: str = Field(
        ..., description="Account number of the account", title="Account Number", min_length=1
    )
    ifscCode: str = Field(
        ..., description="IFSC code of the bank account", title="IFSC Code", min_length=1
    )
    bankName: str = Field(
        ..., description="Bank name of the account", title="Bank Name", min_length=1
    )
    closingBalance: Decimal = Field(
        ..., description="Account closing balance", title="Closing Balance"
    )
    financial_source_id: UUID = Field(
        ..., description="Foreign key referencing financial_sources table", title="Financial Source ID"
    )


class Update_Account(BaseModel):
    account_number: Optional[str] = Field(
        None, description="Account number of the account", title="Account Number", min_length=1
    )
    ifscCode: Optional[str] = Field(
        None, description="IFSC code of the bank account", title="IFSC Code", min_length=1
    )
    bankName: Optional[str] = Field(
        None, description="Bank name of the account", title="Bank Name", min_length=1
    )
    closingBalance: Optional[Decimal] = Field(
        None, description="Account closing balance", title="Closing Balance"
    )
    financial_source_id: Optional[UUID] = Field(
        None, description="Foreign key referencing financial_sources table", title="Financial Source ID"
    )
