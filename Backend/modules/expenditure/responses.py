from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Expenditure_Schema


class Expenditure_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Expenditure_Response(Expenditure_Base_Response):
    expenditure: Expenditure_Schema


class Get_Expenditure_Details_Response(Expenditure_Base_Response):
    expenditures: Optional[list[Expenditure_Schema]] = Field(
        default=None, description="List of expenditures"
    )
    expenditure: Optional[Expenditure_Schema] = Field(
        default=None, description="Expenditure details"
    )


class Update_Expenditure_Status_Response(Create_Expenditure_Response):
    pass


class Delete_Expenditure_Response(Expenditure_Base_Response):
    pass
