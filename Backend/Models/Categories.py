from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from typing import Optional
from Utils.DateTime import ensure_utc

class Category(BaseModel):
    categoryID: str = Field(..., description="Unique ID for category")
    categoryName: str = Field(..., description="Name of the category e.g. Food, Utility")
    description: Optional[str] = Field(None, description="Detailed description of the category")
    activeStatus: bool = Field(True, description="Category Active Status")
    createdDate: Optional[datetime] = Field(None, description="Category creation date in UTC")
    updatedDate: Optional[datetime] = Field(None, description="Category updated date in UTC")

    @field_validator("createdDate", "updatedDate", mode="after", check_fields=False)
    @classmethod
    def normalize_datetimes(cls, value: Optional[datetime]) -> Optional[datetime]:
        return ensure_utc(value)

class CreateCategory(BaseModel):
    categoryName: str = Field(..., description="Name of the category")
    description: Optional[str] = Field(None, description="Detailed description of the category")
    activeStatus: bool = Field(True, description="Category Active Status")

class UpdateCategory(BaseModel):
    categoryName: Optional[str] = Field(None, description="Name of the category")
    description: Optional[str] = Field(None, description="Detailed description of the category")
    activeStatus: Optional[bool] = Field(None, description="Category Active Status")

class CategoryFilter(BaseModel):
    activeStatus: Optional[bool] = None
    categoryName: Optional[str] = None
