from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Financial_Source_Schema


class Financial_Source_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Financial_Source_Response(Financial_Source_Base_Response):
    financial_source: Financial_Source_Schema


class Get_Financial_Source_Details_Response(Financial_Source_Base_Response):
    financial_sources: Optional[list[Financial_Source_Schema]] = Field(
        default=None, description="List of financial sources"
    )
    financial_source: Optional[Financial_Source_Schema] = Field(
        default=None, description="Financial source details"
    )


class Update_Financial_Source_Status_Response(Create_Financial_Source_Response):
    pass


class Delete_Financial_Source_Response(Financial_Source_Base_Response):
    pass
