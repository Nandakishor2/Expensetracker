from datetime import date, datetime
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Transaction_Direction(str, Enum):
    DEBIT = "DEBIT"
    CREDIT = "CREDIT"


class Payment_Method(str, Enum):
    UPI = "UPI"
    CARD = "CARD"
    NEFT = "NEFT"
    IMPS = "IMPS"


class Raw_Transaction_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    last_four: str = Field(
        ..., description="Last 4 numbers for the account where transaction started"
    )
    institution: str = Field(
        ..., description="Name of the institution where transaction started"
    )
    to_raw: str = Field(
        ..., description="Raw receiver who will be end at transaction"
    )
    normalized_receiver: str = Field(
        ..., description="Normalized receiver which will be used for future reference"
    )
    amount: int = Field(
        ...,
        description="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
    )
    currency_code: str = Field(
        ..., description="Currency code of the transaction"
    )
    direction: Transaction_Direction = Field(
        ..., description="Direction of the transaction"
    )
    payment_method: Payment_Method = Field(
        ..., description="Payment method of the transaction"
    )
    external_ref: Optional[str] = Field(
        None, description="External reference of the transaction"
    )
    transaction_date: date = Field(
        ..., description="Date of the transaction"
    )
    confidence: int = Field(
        ..., description="Confidence of the transaction"
    )
    created_at: datetime = Field(
        ..., description="Date and time when the raw transaction was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the raw transaction was updated"
    )


class Create_Raw_Transaction(BaseModel):
    last_four: str = Field(
        ...,
        description="Last 4 numbers for the account where transaction started",
        title="Last Four",
        min_length=1,
        max_length=4,
    )
    institution: str = Field(
        ...,
        description="Name of the institution where transaction started",
        title="Institution",
        min_length=1,
    )
    to_raw: str = Field(
        ...,
        description="Raw receiver who will be end at transaction",
        title="To Raw",
        min_length=1,
    )
    normalized_receiver: str = Field(
        ...,
        description="Normalized receiver which will be used for future reference",
        title="Normalized Receiver",
        min_length=1,
        max_length=100,
    )
    amount: int = Field(
        ...,
        description="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
        title="Amount",
    )
    currency_code: str = Field(
        default="INR",
        description="Currency code of the transaction",
        title="Currency Code",
        min_length=3,
        max_length=3,
    )
    direction: Transaction_Direction = Field(
        ...,
        description="Direction of the transaction",
        title="Direction",
    )
    payment_method: Payment_Method = Field(
        ...,
        description="Payment method of the transaction",
        title="Payment Method",
    )
    external_ref: Optional[str] = Field(
        None,
        description="External reference of the transaction",
        title="External Ref",
        min_length=1,
        max_length=100,
    )
    transaction_date: date = Field(
        ...,
        description="Date of the transaction",
        title="Transaction Date",
    )
    confidence: int = Field(
        ...,
        description="Confidence of the transaction",
        title="Confidence",
    )


class Update_Raw_Transaction(BaseModel):
    last_four: Optional[str] = Field(
        None,
        description="Last 4 numbers for the account where transaction started",
        title="Last Four",
        min_length=1,
        max_length=4,
    )
    institution: Optional[str] = Field(
        None,
        description="Name of the institution where transaction started",
        title="Institution",
        min_length=1,
    )
    to_raw: Optional[str] = Field(
        None,
        description="Raw receiver who will be end at transaction",
        title="To Raw",
        min_length=1,
    )
    normalized_receiver: Optional[str] = Field(
        None,
        description="Normalized receiver which will be used for future reference",
        title="Normalized Receiver",
        min_length=1,
        max_length=100,
    )
    amount: Optional[int] = Field(
        None,
        description="Amounts stored in Paisas that is ₹500.00 its stored as 50000, and is Signed",
        title="Amount",
    )
    currency_code: Optional[str] = Field(
        None,
        description="Currency code of the transaction",
        title="Currency Code",
        min_length=3,
        max_length=3,
    )
    direction: Optional[Transaction_Direction] = Field(
        None,
        description="Direction of the transaction",
        title="Direction",
    )
    payment_method: Optional[Payment_Method] = Field(
        None,
        description="Payment method of the transaction",
        title="Payment Method",
    )
    external_ref: Optional[str] = Field(
        None,
        description="External reference of the transaction",
        title="External Ref",
        min_length=1,
        max_length=100,
    )
    transaction_date: Optional[date] = Field(
        None,
        description="Date of the transaction",
        title="Transaction Date",
    )
    confidence: Optional[int] = Field(
        None,
        description="Confidence of the transaction",
        title="Confidence",
    )
