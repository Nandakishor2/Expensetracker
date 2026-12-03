from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Transaction_Application_Schema


class Transaction_Application_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Transaction_Application_Response(Transaction_Application_Base_Response):
    transaction_application: Transaction_Application_Schema


class Get_Transaction_Application_Details_Response(Transaction_Application_Base_Response):
    transaction_applications: Optional[list[Transaction_Application_Schema]] = Field(
        default=None, description="List of transaction applications"
    )
    transaction_application: Optional[Transaction_Application_Schema] = Field(
        default=None, description="Transaction application details"
    )


class Update_Transaction_Application_Status_Response(
    Create_Transaction_Application_Response
):
    pass


class Delete_Transaction_Application_Response(Transaction_Application_Base_Response):
    pass
