from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Investment_Response,
    Delete_Investment_Response,
    Get_Investment_Details_Response,
    Update_Investment_Status_Response,
)
from .schema import Create_Investment, Update_Investment
from .service import (
    handle_create_investment,
    handle_delete_investment,
    handle_get_investment_by_id,
    handle_get_investments,
    handle_update_investment,
)

investment_router = APIRouter(prefix="/api/investment", tags=["Investment"])


@investment_router.get("/", response_model=Get_Investment_Details_Response)
async def get_investment_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Investment_Details_Response = await handle_get_investments(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@investment_router.get(
    "/{investment_id}", response_model=Get_Investment_Details_Response
)
async def get_investment_by_id(
    investment_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Investment_Details_Response = await handle_get_investment_by_id(
        investment_id=investment_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@investment_router.post("/", response_model=Create_Investment_Response)
async def create_investment_details(
    request: Create_Investment,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Investment_Response = await handle_create_investment(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@investment_router.patch(
    "/{investment_id}", response_model=Update_Investment_Status_Response
)
async def update_investment_details(
    investment_id: UUID,
    request: Update_Investment,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Investment_Status_Response = await handle_update_investment(
        investment_id=investment_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@investment_router.delete(
    "/{investment_id}", response_model=Delete_Investment_Response
)
async def delete_investment_details(
    investment_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Investment_Response = await handle_delete_investment(
        investment_id=investment_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
