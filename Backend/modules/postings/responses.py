from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Posting_Schema


class Posting_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Posting_Response(Posting_Base_Response):
    posting: Posting_Schema


class Create_Bulk_Posting_Response(Posting_Base_Response):
    postings: list[Posting_Schema]

class Get_Posting_Details_Response(Posting_Base_Response):
    postings: Optional[list[Posting_Schema]] = Field(
        default=None, description="List of postings"
    )
    posting: Optional[Posting_Schema] = Field(
        default=None, description="Posting details"
    )


class Update_Posting_Status_Response(Create_Posting_Response):
    pass


class Delete_Posting_Response(Posting_Base_Response):
    pass
