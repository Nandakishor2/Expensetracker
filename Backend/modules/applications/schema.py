from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Transaction_Application_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    app_name: Optional[str] = Field(None, description="Name of the app")
    created_at: datetime = Field(
        ..., description="Date and time when the transaction application was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the transaction application was updated"
    )


class Create_Transaction_Application(BaseModel):
    app_name: str = Field(
        ..., description="Name of the app", title="App Name", min_length=1
    )


class Update_Transaction_Application(BaseModel):
    app_name: Optional[str] = Field(
        None, description="Name of the app", title="App Name", min_length=1
    )
