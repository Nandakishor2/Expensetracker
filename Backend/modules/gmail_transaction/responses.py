from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Gmail_Transaction_Schema


class Gmail_Transaction_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Gmail_Transaction_Response(Gmail_Transaction_Base_Response):
    gmail_transaction: Gmail_Transaction_Schema


class Get_Gmail_Transaction_Details_Response(Gmail_Transaction_Base_Response):
    gmail_transactions: Optional[list[Gmail_Transaction_Schema]] = Field(
        default=None, description="List of gmail transactions"
    )
    gmail_transaction: Optional[Gmail_Transaction_Schema] = Field(
        default=None, description="Gmail transaction details"
    )


class Update_Gmail_Transaction_Status_Response(Create_Gmail_Transaction_Response):
    pass


class Delete_Gmail_Transaction_Response(Gmail_Transaction_Base_Response):
    pass
