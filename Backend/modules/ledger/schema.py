from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Ledger_Classification(str, Enum):
    ASSET = "ASSET"
    LIABILITY = "LIABILITY"
    EXPENSE = "EXPENSE"
    INCOME = "INCOME"
    EQUITY = "EQUITY"


class Ledger_Account_Dropdown_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str = Field(..., description="Name of the ledger account")


class Ledger_Account_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    ledger_classification: Ledger_Classification = Field(
        ..., description="Classification of accounts"
    )
    name: str = Field(..., description="Name of the ledger account")
    currency_code: str = Field(..., description="Currency of the money")
    is_active: bool = Field(
        ..., description="Boolean fields to idenify this ledger account is active or not."
    )
    created_at: datetime = Field(
        ..., description="Date and time when the ledger account was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the ledger account was updated"
    )


class Create_Ledger_Account(BaseModel):
    ledger_classification: Ledger_Classification = Field(
        ...,
        description="Classification of accounts",
        title="Ledger Classification",
    )
    name: str = Field(
        ...,
        description="Name of the ledger account",
        title="Name",
        min_length=1,
        max_length=225,
    )
    currency_code: str = Field(
        default="INR",
        description="Currency of the money",
        title="Currency Code",
        min_length=3,
        max_length=3,
    )
    is_active: bool = Field(
        default=True,
        description="Boolean fields to idenify this ledger account is active or not.",
        title="Is Active",
    )


class Update_Ledger_Account(BaseModel):
    ledger_classification: Optional[Ledger_Classification] = Field(
        None,
        description="Classification of accounts",
        title="Ledger Classification",
    )
    name: Optional[str] = Field(
        None,
        description="Name of the ledger account",
        title="Name",
        min_length=1,
        max_length=225,
    )
    currency_code: Optional[str] = Field(
        None,
        description="Currency of the money",
        title="Currency Code",
        min_length=3,
        max_length=3,
    )
    is_active: Optional[bool] = Field(
        None,
        description="Boolean fields to idenify this ledger account is active or not.",
        title="Is Active",
    )
