from datetime import datetime
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Loan_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    loan_number: str = Field(..., description="Loan account or reference number")
    lender_name: str = Field(..., description="Lender or bank name")
    loan_amount: Decimal = Field(..., description="Principal loan amount")
    emi_amount: Decimal = Field(..., description="Equated monthly installment amount")
    financial_source_id: UUID = Field(..., description="Foreign key referencing financial_sources table")
    created_at: datetime = Field(..., description="Date and time when the loan was created")
    updated_at: datetime = Field(..., description="Date and time when the loan was updated")


class Create_Loan(BaseModel):
    loan_number: str = Field(
        ..., description="Loan account or reference number", title="Loan Number", min_length=1
    )
    lender_name: str = Field(
        ..., description="Lender or bank name", title="Lender Name", min_length=1
    )
    loan_amount: Decimal = Field(
        ..., description="Principal loan amount", title="Loan Amount", gt=0
    )
    emi_amount: Decimal = Field(
        ..., description="Equated monthly installment amount", title="EMI Amount", gt=0
    )
    financial_source_id: UUID = Field(
        ..., description="Foreign key referencing financial_sources table", title="Financial Source ID"
    )


class Update_Loan(BaseModel):
    loan_number: Optional[str] = Field(
        None, description="Loan account or reference number", title="Loan Number", min_length=1
    )
    lender_name: Optional[str] = Field(
        None, description="Lender or bank name", title="Lender Name", min_length=1
    )
    loan_amount: Optional[Decimal] = Field(
        None, description="Principal loan amount", title="Loan Amount", gt=0
    )
    emi_amount: Optional[Decimal] = Field(
        None, description="Equated monthly installment amount", title="EMI Amount", gt=0
    )
    financial_source_id: Optional[UUID] = Field(
        None, description="Foreign key referencing financial_sources table", title="Financial Source ID"
    )
