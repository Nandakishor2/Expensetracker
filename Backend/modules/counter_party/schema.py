from datetime import datetime
from enum import Enum
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class Counter_Party_Type(str, Enum):
    MERCHANT = "MERCHANT"
    PERSON = "PERSON"


class Counter_Party_Schema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str = Field(..., description="Name of the counter party/merchant raw type")
    normalized_name: str = Field(
        ..., description="Normalized name of the counter party."
    )
    contact_type: Optional[Counter_Party_Type] = Field(
        None, description="Type of the contact, Merchant or someone in our contact"
    )
    contact_description: Optional[str] = Field(
        None, description="Contact identification description."
    )
    created_at: datetime = Field(
        ..., description="Date and time when the counter party was created"
    )
    updated_at: datetime = Field(
        ..., description="Date and time when the counter party was updated"
    )


class Create_Counter_Party(BaseModel):
    name: str = Field(
        ...,
        description="Name of the counter party/merchant raw type",
        title="Name",
        min_length=1,
        max_length=225,
    )
    normalized_name: str = Field(
        ...,
        description="Normalized name of the counter party.",
        title="Normalized Name",
        min_length=1,
        max_length=225,
    )
    contact_type: Optional[Counter_Party_Type] = Field(
        None,
        description="Type of the contact, Merchant or someone in our contact",
        title="Contact Type",
    )
    contact_description: Optional[str] = Field(
        None,
        description="Contact identification description.",
        title="Contact Description",
        min_length=1,
    )


class Update_Counter_Party(BaseModel):
    name: Optional[str] = Field(
        None,
        description="Name of the counter party/merchant raw type",
        title="Name",
        min_length=1,
        max_length=225,
    )
    normalized_name: Optional[str] = Field(
        None,
        description="Normalized name of the counter party.",
        title="Normalized Name",
        min_length=1,
        max_length=225,
    )
    contact_type: Optional[Counter_Party_Type] = Field(
        None,
        description="Type of the contact, Merchant or someone in our contact",
        title="Contact Type",
    )
    contact_description: Optional[str] = Field(
        None,
        description="Contact identification description.",
        title="Contact Description",
        min_length=1,
    )
