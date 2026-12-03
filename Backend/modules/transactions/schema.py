from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TransactionType(str, Enum):
    INCOME = "INCOME"
    EXPENSE = "EXPENSE"
    TRANSFER = "TRANSFER"
    REFUND = "REFUND"
    LOAN_DISBURSEMENT = "LOAN_DISBURSEMENT"
    LOAN_REPAYMENT = "LOAN_REPAYMENT"
    FEE = "FEE"
    INTEREST = "INTEREST"


class Transaction_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    transaction_type: TransactionType = Field(
        ..., description="Type of transaction"
    )
    transaction_amount: Decimal = Field(
        ..., description="Transaction amount"
    )
    financial_source_id: UUID = Field(
        ..., description="Foreign key referencing financial_sources table"
    )
    application_id: UUID = Field(
        ..., description="Foreign key referencing transaction_apps table"
    )
    created_at: datetime = Field(
        ..., description="Date and time when the transaction was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the transaction was updated"
    )


class Create_Transaction(BaseModel):
    transaction_type: TransactionType = Field(
        default=TransactionType.EXPENSE,
        description="Type of transaction",
        title="Transaction Type",
    )
    transaction_amount: Decimal = Field(
        ...,
        description="Transaction amount (must be strictly positive)",
        title="Transaction Amount",
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    financial_source_id: UUID = Field(
        ...,
        description="Foreign key referencing financial_sources table",
        title="Financial Source ID",
    )
    application_id: UUID = Field(
        ...,
        description="Foreign key referencing transaction_apps table",
        title="Application ID",
    )


class Create_Multiple_Transaction(BaseModel):
    transaction_list: list[Create_Transaction] = Field(
        ...,
        description="List of transactions to create",
        title="Transaction List",
        min_length=1,
    )


class Update_Transaction(BaseModel):
    transaction_type: Optional[TransactionType] = Field(
        None,
        description="Type of transaction",
        title="Transaction Type",
    )
    transaction_amount: Optional[Decimal] = Field(
        None,
        description="Transaction amount (must be strictly positive)",
        title="Transaction Amount",
        gt=0,
        max_digits=12,
        decimal_places=2,
    )
    financial_source_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing financial_sources table",
        title="Financial Source ID",
    )
    application_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing transaction_apps table",
        title="Application ID",
    )
