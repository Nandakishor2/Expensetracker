from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Receivable_Schema


class Receivable_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Receivable_Response(Receivable_Base_Response):
    receivable: Receivable_Schema


class Get_Receivable_Details_Response(Receivable_Base_Response):
    receivables: Optional[list[Receivable_Schema]] = Field(
        default=None, description="List of receivables"
    )
    receivable: Optional[Receivable_Schema] = Field(
        default=None, description="Receivable details"
    )


class Update_Receivable_Status_Response(Create_Receivable_Response):
    pass


class Delete_Receivable_Response(Receivable_Base_Response):
    pass
