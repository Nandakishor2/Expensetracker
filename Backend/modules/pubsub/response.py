from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class PubSub_Base_Response(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    message: str = Field(..., description="Response Message")
    status_code: int = Field(..., description="Status code for the response")


class PubSub_Response(PubSub_Base_Response):
    pass