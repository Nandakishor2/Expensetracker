from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Journal_Entry_Schema


class Journal_Entry_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Journal_Entry_Response(Journal_Entry_Base_Response):
    journal_entry: Journal_Entry_Schema


class Get_Journal_Entry_Details_Response(Journal_Entry_Base_Response):
    journal_entries: Optional[list[Journal_Entry_Schema]] = Field(
        default=None, description="List of journal entries"
    )
    journal_entry: Optional[Journal_Entry_Schema] = Field(
        default=None, description="Journal entry details"
    )


class Update_Journal_Entry_Status_Response(Create_Journal_Entry_Response):
    pass


class Delete_Journal_Entry_Response(Journal_Entry_Base_Response):
    pass
