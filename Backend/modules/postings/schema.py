from datetime import datetime
from decimal import Decimal
from typing import Optional, Union
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from utility.currency import paise_to_rupees, rupees_to_paise
from .exception import Netsum_Not_Zero
class Posting_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    journal_entry_id: UUID = Field(
        ..., description="Foreign key referencing journal_entries table"
    )
    ledger_account_id: UUID = Field(
        ..., description="Foreign key referencing ledger_accounts table"
    )
    amount_minor: Union[int, float] = Field(
        ...,
        description="Transaction amount in Rupees (converted from stored Paise)",
    )
    created_at: datetime = Field(
        ..., description="Date and time when the posting was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the posting was updated"
    )

    @field_validator("amount_minor", mode="before")
    @classmethod
    def convert_paise_to_rupees(cls, value: Union[int, Decimal]) -> float:
        return paise_to_rupees(value)


class Create_Posting_Base(BaseModel):
    ledger_account_id: UUID = Field(
        ...,
        description="Foreign key referencing ledger_accounts table",
        title="Ledger Account ID",
    )
    amount_minor: Union[Decimal, int, float] = Field(
        ...,
        description="Transaction amount in Rupees (e.g. 500 or 500.50); stored as signed Paise",
        title="Amount",
    )

    @field_validator("amount_minor", mode="before")
    @classmethod
    def validate_and_convert_amount(cls, value: Union[Decimal, int, float, str]) -> int:
        paise = rupees_to_paise(value)
        if paise == 0:
            raise ValueError("amount_minor must be non-zero")
        return paise


class Create_Posting(Create_Posting_Base):
    journal_entry_id: UUID = Field(
        ...,
        description="Foreign key referencing journal_entries table",
        title="Journal Entry ID",
    )


class Update_Posting(BaseModel):
    journal_entry_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing journal_entries table",
        title="Journal Entry ID",
    )
    ledger_account_id: Optional[UUID] = Field(
        None,
        description="Foreign key referencing ledger_accounts table",
        title="Ledger Account ID",
    )
    amount_minor: Optional[Union[Decimal, int, float]] = Field(
        None,
        description="Transaction amount in Rupees (e.g. 500 or 500.50); stored as signed Paise",
        title="Amount",
    )

    @field_validator("amount_minor", mode="before")
    @classmethod
    def validate_and_convert_amount(
        cls, value: Optional[Union[Decimal, int, float, str]]
    ) -> Optional[int]:
        if value is None:
            return None
        paise = rupees_to_paise(value)
        if paise == 0:
            raise ValueError("amount_minor must be non-zero")
        return paise


class Create_Multiple_Posting(BaseModel):
    postings: list[Create_Posting] = Field(
        ...,
        min_length=2,
        description="Balanced list of postings whose signed amounts must sum to zero",
    )

    @model_validator(mode="after")
    def calculate_zero_sum(self):
        net_sum = sum(row.amount_minor for row in self.postings)
        if net_sum != 0:
            raise Netsum_Not_Zero(
                details={"net_sum": net_sum},
                fe_message="Net Sum of the complete Transaction is not Zero.",
                be_message=(
                    f"Net Sum of the complete Transaction is not Zero.\n"
                    f"Net Sum: {net_sum}\n"
                    f"Postings: {self.postings}"
                ),
            )
        return self

class Create_Multiple_Posting_Base(BaseModel):
    postings: list[Create_Posting_Base] = Field(
        ...,
        min_length=2,
        description="Balanced list of postings whose signed amounts must sum to zero",
    )

    @model_validator(mode="after")
    def calculate_zero_sum(self):
        net_sum = sum(row.amount_minor for row in self.postings)
        if net_sum != 0:
            raise Netsum_Not_Zero(
                details={"net_sum": net_sum},
                fe_message="Net Sum of the complete Transaction is not Zero.",
                be_message=(
                    f"Net Sum of the complete Transaction is not Zero.\n"
                    f"Net Sum: {net_sum}\n"
                    f"Postings: {self.postings}"
                ),
            )
        return self