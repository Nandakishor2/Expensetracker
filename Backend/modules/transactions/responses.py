from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Transaction_Schema


class Transaction_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Transaction_Response(Transaction_Base_Response):
    transaction: Transaction_Schema

class Create_Multiple_Transaction_Response(Transaction_Base_Response):
    transactions : list[Transaction_Schema]

class Get_Transaction_Details_Response(Transaction_Base_Response):
    transactions: Optional[list[Transaction_Schema]] = Field(
        default=None, description="List of transactions"
    )
    transaction: Optional[Transaction_Schema] = Field(
        default=None, description="Transaction details"
    )


class Update_Transaction_Status_Response(Create_Transaction_Response):
    pass


class Delete_Transaction_Response(Transaction_Base_Response):
    pass
