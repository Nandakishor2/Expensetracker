from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Loan_Schema


class Loan_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Loan_Response(Loan_Base_Response):
    loan: Loan_Schema


class Get_Loan_Details_Response(Loan_Base_Response):
    loans: Optional[list[Loan_Schema]] = Field(default=None, description="List of loans")
    loan: Optional[Loan_Schema] = Field(default=None, description="Loan details")


class Update_Loan_Status_Response(Create_Loan_Response):
    pass


class Delete_Loan_Response(Loan_Base_Response):
    pass
