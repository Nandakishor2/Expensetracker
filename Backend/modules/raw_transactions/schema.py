from datetime import date, datetime
from decimal import Decimal
from enum import Enum
from typing import Optional, Union
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator

from utility.currency import paise_to_rupees, rupees_to_paise


class Transaction_Direction(str, Enum):
    DEBIT = "DEBIT"
    CREDIT = "CREDIT"


class Payment_Method(str, Enum):
    UPI = "UPI"
    CARD = "CARD"
    NEFT = "NEFT"
    IMPS = "IMPS"
    CASH = "CASH"


class Applications(str, Enum):
    PHONEPE = "PHONEPE"
    GOOGLE_PAY = "GOOGLE_PAY"
    PAYTM = "PAYTM"
    BHIM = "BHIM"
    AMAZON_PAY = "AMAZON_PAY"
    CRED = "CRED"
    NAVI = "NAVI"
    SUPER_MONEY = "SUPER_MONEY"
    WHATSAPP_PAY = "WHATSAPP_PAY"
    MOBIKWIK = "MOBIKWIK"
    FREECHARGE = "FREECHARGE"
    AIRTEL_THANKS = "AIRTEL_THANKS"
    JIO_PAY = "JIO_PAY"
    SLICE = "SLICE"
    JUPITER = "JUPITER"
    FI_MONEY = "FI_MONEY"
    ONE_CARD = "ONE_CARD"
    SAMSUNG_PAY = "SAMSUNG_PAY"
    APPLE_PAY = "APPLE_PAY"
    PAYPAL = "PAYPAL"
    GROWW = "GROWW"
    ZERODHA = "ZERODHA"
    NET_BANKING = "NET_BANKING"
    BANK_APP = "BANK_APP"
    RAZORPAY = "RAZORPAY"
    CASHFREE = "CASHFREE"
    PAYU = "PAYU"
    STRIPE = "STRIPE"
    CASH = "CASH"
    OTHER = "OTHER"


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
    amount: Union[int, float] = Field(
        ...,
        description="Transaction amount in Rupees (converted from stored Paise)",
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
    application: Applications = Field(
        ..., description="Application used for the transaction"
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

    @field_validator("amount", mode="before")
    @classmethod
    def convert_paise_to_rupees(cls, value: Union[int, Decimal]) -> float:
        return paise_to_rupees(value)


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
    amount: Union[Decimal, int, float] = Field(
        ...,
        description="Transaction amount in Rupees (e.g. 500 or 500.50); stored as signed Paise",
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
    application: Applications = Field(
        ...,
        description="Application used for the transaction",
        title="Application",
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

    @field_validator("amount", mode="before")
    @classmethod
    def convert_rupees_to_paise(cls, value: Union[Decimal, int, float, str]) -> int:
        return rupees_to_paise(value)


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
    amount: Optional[Union[Decimal, int, float]] = Field(
        None,
        description="Transaction amount in Rupees (e.g. 500 or 500.50); stored as signed Paise",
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
    application: Optional[Applications] = Field(
        None,
        description="Application used for the transaction",
        title="Application",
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

    @field_validator("amount", mode="before")
    @classmethod
    def convert_rupees_to_paise(
        cls, value: Optional[Union[Decimal, int, float, str]]
    ) -> Optional[int]:
        if value is None:
            return None
        return rupees_to_paise(value)
