from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Receivable_Response,
    Delete_Receivable_Response,
    Get_Receivable_Details_Response,
    Update_Receivable_Status_Response,
)
from .schema import Create_Receivable, Update_Receivable
from .service import (
    handle_create_receivable,
    handle_delete_receivable,
    handle_get_receivable_by_id,
    handle_get_receivables,
    handle_update_receivable,
)

receivable_router = APIRouter(prefix="/api/receivable", tags=["Receivable"])


@receivable_router.get("/", response_model=Get_Receivable_Details_Response)
async def get_receivable_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Receivable_Details_Response = await handle_get_receivables(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@receivable_router.get(
    "/{receivable_id}", response_model=Get_Receivable_Details_Response
)
async def get_receivable_by_id(
    receivable_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Receivable_Details_Response = await handle_get_receivable_by_id(
        receivable_id=receivable_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@receivable_router.post("/", response_model=Create_Receivable_Response)
async def create_receivable_details(
    request: Create_Receivable,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Receivable_Response = await handle_create_receivable(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@receivable_router.patch(
    "/{receivable_id}", response_model=Update_Receivable_Status_Response
)
async def update_receivable_details(
    receivable_id: UUID,
    request: Update_Receivable,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Receivable_Status_Response = await handle_update_receivable(
        receivable_id=receivable_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@receivable_router.delete(
    "/{receivable_id}", response_model=Delete_Receivable_Response
)
async def delete_receivable_details(
    receivable_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Receivable_Response = await handle_delete_receivable(
        receivable_id=receivable_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
