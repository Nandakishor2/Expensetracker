from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from Responses.Categories import GetCategoryDetailsResponse, CreateNewCategoryResponse, UpdateCategoryDetailsResponse, DeleteCategoryDetailsResponse
from Services.Categories import handleGetAllCategories, handleCreateCategoryDetails, handleDeleteCategoryDetails, handleGetCategoryDetails, handleUpdateCategoryDetails, handleGetCategoryByKey
from Models.Categories import Category, CreateCategory, UpdateCategory, CategoryFilter

categoryRouter = APIRouter(prefix="/categories", tags=["Categories"])

@categoryRouter.get("/")
async def getCategoryDetails(filters: CategoryFilter = Depends()):
    response: GetCategoryDetailsResponse = await handleGetAllCategories(filters)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_unset=True, exclude_none=True, mode="json"),
    )

@categoryRouter.get("/by-key/{key}")
async def getCategoryByKey(key: str):
    response: GetCategoryDetailsResponse = await handleGetCategoryByKey(key)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_unset=True, exclude_none=True, mode="json"),
    )

@categoryRouter.post("/")
async def createCategoryDetails(categoryDetails: CreateCategory):
    response: CreateNewCategoryResponse = await handleCreateCategoryDetails(categoryDetails)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_unset=True, exclude_none=True, mode="json")
    )

@categoryRouter.get("/{categoryID}")
async def getCategoryDetails(categoryID: str):
    response: GetCategoryDetailsResponse = await handleGetCategoryDetails(categoryID)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_unset=True, exclude_none=True, mode="json"),
    )

@categoryRouter.put("/{categoryID}")
async def updateCategoryDetails(categoryID: str, categoryDetails: UpdateCategory):
    response: UpdateCategoryDetailsResponse = await handleUpdateCategoryDetails(categoryID, categoryDetails)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(mode="json", exclude_unset=True, exclude_none=True)
    )

@categoryRouter.delete("/{categoryID}")
async def deleteCategoryDetails(categoryID: str):
    response: DeleteCategoryDetailsResponse = await handleDeleteCategoryDetails(categoryID)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_unset=True, exclude_none=True, mode="json")
    )
