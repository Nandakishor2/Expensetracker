from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from .schema import Counter_Party_Dropdown_Schema, Counter_Party_Schema


class Counter_Party_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class Create_Counter_Party_Response(Counter_Party_Base_Response):
    counter_party: Counter_Party_Schema


class Get_Counter_Party_Details_Response(Counter_Party_Base_Response):
    counter_parties: Optional[list[Counter_Party_Schema]] = Field(
        default=None, description="List of counter parties"
    )
    counter_party: Optional[Counter_Party_Schema] = Field(
        default=None, description="Counter party details"
    )


class Get_Counter_Party_Dropdown_Response(Counter_Party_Base_Response):
    counter_parties: list[Counter_Party_Dropdown_Schema] = Field(
        default_factory=list, description="List of counter party dropdown items"
    )


class Update_Counter_Party_Status_Response(Create_Counter_Party_Response):
    pass


class Delete_Counter_Party_Response(Counter_Party_Base_Response):
    pass
