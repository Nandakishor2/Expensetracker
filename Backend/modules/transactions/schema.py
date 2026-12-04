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


class TransactionStatus(str, Enum):
    COMPLETED = "COMPLETED"
    PENDING = "PENDING"
    SCHEDULED = "SCHEDULED"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    REFUNDED = "REFUNDED"

class Transaction_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    transaction_type: TransactionType = Field(
        ..., description="Type of transaction"
    )
    transaction_status: TransactionStatus = Field(
        ..., description="Status of the transaction"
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
    expenditure_id: UUID = Field(
        ..., description="Foreign key referencing expenditure table"
    )
    transaction_note: str = Field(
        ..., description="Notes for the reason of transaction"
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
    transaction_status: TransactionStatus = Field(
        default=TransactionStatus.PENDING,
        description="Status of the transaction",
        title="Transaction Status",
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
    expenditure_id: UUID = Field(
        ...,
        description="Foreign key referencing expenditure table",
        title="Expenditure ID",
    )
    transaction_note: str = Field(
        ...,
        description="Notes for the reason of transaction",
        title="Transaction Note",
        min_length=1,
        max_length=500,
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
    transaction_status: Optional[TransactionStatus] = Field(
        None,
        description="Status of the transaction",
        title="Transaction Status",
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
    expenditure_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing expenditure table",
        title="Expenditure ID",
    )
    transaction_note: Optional[str] = Field(
        None,
        description="Notes for the reason of transaction",
        title="Transaction Note",
        min_length=1,
        max_length=500,
    )
