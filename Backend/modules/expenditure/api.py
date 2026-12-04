from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Expenditure_Response,
    Delete_Expenditure_Response,
    Get_Expenditure_Details_Response,
    Update_Expenditure_Status_Response,
)
from .schema import Create_Expenditure, Update_Expenditure
from .service import (
    handle_create_expenditure,
    handle_delete_expenditure,
    handle_get_expenditure_by_id,
    handle_get_expenditures,
    handle_update_expenditure,
)

expenditure_router = APIRouter(prefix="/api/expenditure", tags=["Expenditure"])


@expenditure_router.get("/", response_model=Get_Expenditure_Details_Response)
async def get_expenditure_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Expenditure_Details_Response = await handle_get_expenditures(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@expenditure_router.get(
    "/{expenditure_id}", response_model=Get_Expenditure_Details_Response
)
async def get_expenditure_by_id(
    expenditure_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Expenditure_Details_Response = await handle_get_expenditure_by_id(
        expenditure_id=expenditure_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@expenditure_router.post("/", response_model=Create_Expenditure_Response)
async def create_expenditure_details(
    request: Create_Expenditure,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Expenditure_Response = await handle_create_expenditure(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@expenditure_router.patch(
    "/{expenditure_id}", response_model=Update_Expenditure_Status_Response
)
async def update_expenditure_details(
    expenditure_id: UUID,
    request: Update_Expenditure,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Expenditure_Status_Response = await handle_update_expenditure(
        expenditure_id=expenditure_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@expenditure_router.delete(
    "/{expenditure_id}", response_model=Delete_Expenditure_Response
)
async def delete_expenditure_details(
    expenditure_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Expenditure_Response = await handle_delete_expenditure(
        expenditure_id=expenditure_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
