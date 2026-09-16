from pydantic import BaseModel, Field, field_validator, model_validator
from datetime import datetime
from typing import Optional
from Utils.DateTime import ensure_utc

class Category(BaseModel):
    categoryID: str = Field(..., description="Unique ID for category")
    key: str = Field(..., description="Stable business key for category e.g. SALARY, ELECTRICITY")
    categoryName: str = Field(..., description="Name of the category e.g. Food, Utility")
    type: str = Field("EXPENSE", description="Type of category e.g. INCOME, BILL, LOAN, EXPENSE")
    description: Optional[str] = Field(None, description="Detailed description of the category")
    activeStatus: bool = Field(True, description="Category Active Status")
    createdDate: Optional[datetime] = Field(None, description="Category creation date in UTC")
    updatedDate: Optional[datetime] = Field(None, description="Category updated date in UTC")

    @model_validator(mode="before")
    @classmethod
    def populate_aliases(cls, values):
        if isinstance(values, dict):
            if "name" in values and "categoryName" not in values:
                values["categoryName"] = values["name"]
            if "categoryId" in values and "categoryID" not in values:
                values["categoryID"] = values["categoryId"]
            if "isActive" in values and "activeStatus" not in values:
                values["activeStatus"] = values["isActive"]
            if "key" in values and isinstance(values["key"], str):
                values["key"] = values["key"].upper()
        return values

    @field_validator("createdDate", "updatedDate", mode="after", check_fields=False)
    @classmethod
    def normalize_datetimes(cls, value: Optional[datetime]) -> Optional[datetime]:
        return ensure_utc(value)

class CreateCategory(BaseModel):
    key: str = Field(..., description="Stable business key for category")
    categoryName: str = Field(..., description="Name of the category")
    type: str = Field("EXPENSE", description="Type of category e.g. INCOME, BILL, LOAN, EXPENSE")
    description: Optional[str] = Field(None, description="Detailed description of the category")
    activeStatus: bool = Field(True, description="Category Active Status")

    @model_validator(mode="before")
    @classmethod
    def populate_aliases(cls, values):
        if isinstance(values, dict):
            if "name" in values and "categoryName" not in values:
                values["categoryName"] = values["name"]
            if "isActive" in values and "activeStatus" not in values:
                values["activeStatus"] = values["isActive"]
            if "key" in values and isinstance(values["key"], str):
                values["key"] = values["key"].upper()
        return values

class UpdateCategory(BaseModel):
    key: Optional[str] = Field(None, description="Stable business key for category")
    categoryName: Optional[str] = Field(None, description="Name of the category")
    type: Optional[str] = Field(None, description="Type of category e.g. INCOME, BILL, LOAN, EXPENSE")
    description: Optional[str] = Field(None, description="Detailed description of the category")
    activeStatus: Optional[bool] = Field(None, description="Category Active Status")

    @model_validator(mode="before")
    @classmethod
    def populate_aliases(cls, values):
        if isinstance(values, dict):
            if "name" in values and "categoryName" not in values:
                values["categoryName"] = values["name"]
            if "isActive" in values and "activeStatus" not in values:
                values["activeStatus"] = values["isActive"]
            if "key" in values and isinstance(values["key"], str):
                values["key"] = values["key"].upper()
        return values

class CategoryFilter(BaseModel):
    key: Optional[str] = None
    activeStatus: Optional[bool] = None
    categoryName: Optional[str] = None
    type: Optional[str] = None
