from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Financial_Source_Response,
    Delete_Financial_Source_Response,
    Get_Financial_Source_Details_Response,
    Update_Financial_Source_Status_Response,
)
from .schema import Create_Financial_Source, Update_Financial_Source
from .service import (
    handle_create_financial_source,
    handle_delete_financial_source,
    handle_get_financial_source_by_id,
    handle_get_financial_sources,
    handle_update_financial_source,
)

financial_source_router = APIRouter(
    prefix="/api/financial_source", tags=["Financial Source"]
)


@financial_source_router.get("/", response_model=Get_Financial_Source_Details_Response)
async def get_financial_source_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Financial_Source_Details_Response = await handle_get_financial_sources(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@financial_source_router.get(
    "/{financial_source_id}", response_model=Get_Financial_Source_Details_Response
)
async def get_financial_source_by_id(
    financial_source_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Financial_Source_Details_Response = (
        await handle_get_financial_source_by_id(
            financial_source_id=financial_source_id, db=db
        )
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@financial_source_router.post("/", response_model=Create_Financial_Source_Response)
async def create_financial_source_details(
    request: Create_Financial_Source,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Financial_Source_Response = await handle_create_financial_source(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@financial_source_router.patch(
    "/{financial_source_id}", response_model=Update_Financial_Source_Status_Response
)
async def update_financial_source_details(
    financial_source_id: UUID,
    request: Update_Financial_Source,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Financial_Source_Status_Response = await handle_update_financial_source(
        financial_source_id=financial_source_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@financial_source_router.delete(
    "/{financial_source_id}", response_model=Delete_Financial_Source_Response
)
async def delete_financial_source_details(
    financial_source_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Financial_Source_Response = await handle_delete_financial_source(
        financial_source_id=financial_source_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
