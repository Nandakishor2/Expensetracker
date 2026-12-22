from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Raw_Transaction_Schema


class Raw_Transaction_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Raw_Transaction_Response(Raw_Transaction_Base_Response):
    raw_transaction: Raw_Transaction_Schema


class Get_Raw_Transaction_Details_Response(Raw_Transaction_Base_Response):
    raw_transactions: Optional[list[Raw_Transaction_Schema]] = Field(
        default=None, description="List of raw transactions"
    )
    raw_transaction: Optional[Raw_Transaction_Schema] = Field(
        default=None, description="Raw transaction details"
    )


class Update_Raw_Transaction_Status_Response(Create_Raw_Transaction_Response):
    pass


class Delete_Raw_Transaction_Response(Raw_Transaction_Base_Response):
    pass
