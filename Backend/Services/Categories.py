from Responses.Categories import CreateNewCategoryResponse, GetCategoryDetailsResponse, UpdateCategoryDetailsResponse, DeleteCategoryDetailsResponse
from Database.Categories import getAllCategoryDetails, insertCategoryDetails, findCategoryDetails, updateCategoryDetails, deleteCategoryDetails, findCategoryByKey
from Models.Categories import Category, CreateCategory, UpdateCategory, CategoryFilter
from Schema.Categories import CategorySchema
from Utils.GenerateUUID import generateUUID
from datetime import datetime, timezone
from typing import Optional

async def get_category_by_key(category_key: str, validate_active: bool = True) -> dict:
    if not category_key:
        raise ValueError("categoryKey is required")
    category = await findCategoryByKey(category_key)
    if validate_active and not category.get("activeStatus", True):
        raise ValueError(f"Category '{category_key}' is inactive")
    return category

async def handleGetCategoryByKey(category_key: str) -> GetCategoryDetailsResponse:
    categoryDetails: dict = await findCategoryByKey(category_key)
    return GetCategoryDetailsResponse(
        statusCode=200,
        message="Category details fetched successfully",
        categoryDetails=Category(**categoryDetails)
    )

async def handleGetAllCategories(filters: Optional[CategoryFilter] = None) -> GetCategoryDetailsResponse:
    categoryDetails: list[dict] = await getAllCategoryDetails(filters)
    return GetCategoryDetailsResponse(
        statusCode=200,
        message="Category details fetched successfully",
        categoryList=[Category(**category) for category in categoryDetails]
    )

async def handleGetCategoryDetails(categoryID: str) -> GetCategoryDetailsResponse:
    categoryDetails: dict = await findCategoryDetails(categoryID)
    return GetCategoryDetailsResponse(
        statusCode=200,
        message="Category details fetched successfully",
        categoryDetails=Category(**categoryDetails)
    )

async def handleCreateCategoryDetails(categoryDetails: CreateCategory) -> CreateNewCategoryResponse:
    category_data = categoryDetails.model_dump()
    category_data["categoryID"] = generateUUID()
    category_data["createdDate"] = datetime.now(timezone.utc)
    newCategorySchema: CategorySchema = CategorySchema(
        **category_data
    )
    newCategoryID: str = await insertCategoryDetails(newCategorySchema)
    return CreateNewCategoryResponse(
        statusCode=200,
        message="Category created successfully",
        categoryID=newCategoryID
    )

async def handleUpdateCategoryDetails(categoryID: str, categoryDetails: UpdateCategory) -> UpdateCategoryDetailsResponse:
    updatedCategoryDetails: dict = await updateCategoryDetails(categoryID=categoryID, categoryDetails=categoryDetails)
    return UpdateCategoryDetailsResponse(
        statusCode=200,
        message="Category updated successfully",
        categoryDetails=Category(**updatedCategoryDetails)
    )

async def handleDeleteCategoryDetails(categoryID: str) -> DeleteCategoryDetailsResponse:
    await deleteCategoryDetails(categoryID)
    return DeleteCategoryDetailsResponse(
        statusCode=200,
        message="Category deleted successfully",
        categoryDeleted=True
    )
