from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Account_Schema


class Account_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Account_Response(Account_Base_Response):
    account: Account_Schema


class Get_Account_Details_Response(Account_Base_Response):
    accounts: Optional[list[Account_Schema]] = Field(default=None, description="List of accounts")
    account: Optional[Account_Schema] = Field(default=None, description="Account details")


class Update_Account_Status_Response(Create_Account_Response):
    pass


class Delete_Account_Response(Account_Base_Response):
    pass
