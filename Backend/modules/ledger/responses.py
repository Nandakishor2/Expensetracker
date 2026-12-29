from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Ledger_Account_Dropdown_Schema, Ledger_Account_Schema


class Ledger_Account_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Ledger_Account_Response(Ledger_Account_Base_Response):
    ledger_account: Ledger_Account_Schema


class Get_Ledger_Account_Details_Response(Ledger_Account_Base_Response):
    ledger_accounts: Optional[list[Ledger_Account_Schema]] = Field(
        default=None, description="List of ledger accounts"
    )
    ledger_account: Optional[Ledger_Account_Schema] = Field(
        default=None, description="Ledger account details"
    )


class Get_Ledger_Account_Dropdown_Response(Ledger_Account_Base_Response):
    ledger_accounts: list[Ledger_Account_Dropdown_Schema] = Field(
        default_factory=list, description="List of ledger account dropdown items"
    )


class Update_Ledger_Account_Status_Response(Create_Ledger_Account_Response):
    pass


class Delete_Ledger_Account_Response(Ledger_Account_Base_Response):
    pass
