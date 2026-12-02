from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Investment_Schema


class Investment_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Investment_Response(Investment_Base_Response):
    investment: Investment_Schema


class Get_Investment_Details_Response(Investment_Base_Response):
    investments: Optional[list[Investment_Schema]] = Field(
        default=None, description="List of investments"
    )
    investment: Optional[Investment_Schema] = Field(
        default=None, description="Investment details"
    )


class Update_Investment_Status_Response(Create_Investment_Response):
    pass


class Delete_Investment_Response(Investment_Base_Response):
    pass
