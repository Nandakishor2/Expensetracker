from Responses.Base import BaseResponse
from Models.Categories import Category
from pydantic import Field
from typing import Optional

class GetCategoryDetailsResponse(BaseResponse):
    categoryList: Optional[list[Category]] = Field(default=None, description="List of category details")
    categoryDetails: Optional[Category] = Field(default=None, description="Requested category details")

class CreateNewCategoryResponse(BaseResponse):
    categoryID: str = Field(..., description="Category ID")

class UpdateCategoryDetailsResponse(BaseResponse):
    categoryDetails: Category = Field(..., description="Updated Category Details")

class DeleteCategoryDetailsResponse(BaseResponse):
    categoryDeleted: bool = Field(..., description="True if category deleted successfully")
