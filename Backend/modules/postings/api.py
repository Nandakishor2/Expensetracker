from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Posting_Response,
    Delete_Posting_Response,
    Get_Posting_Details_Response,
    Update_Posting_Status_Response,
    Create_Bulk_Posting_Response
)
from .schema import Create_Posting, Update_Posting, Create_Multiple_Posting
from .service import (
    handle_create_posting,
    handle_delete_posting,
    handle_get_posting_by_id,
    handle_get_postings,
    handle_update_posting,
    handle_create_multiple_postings
)

posting_router = APIRouter(prefix="/api/posting", tags=["Posting"])


@posting_router.get("/", response_model=Get_Posting_Details_Response)
async def get_posting_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Posting_Details_Response = await handle_get_postings(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@posting_router.get("/{posting_id}", response_model=Get_Posting_Details_Response)
async def get_posting_by_id(
    posting_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Posting_Details_Response = await handle_get_posting_by_id(
        posting_id=posting_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@posting_router.post("/", response_model=Create_Posting_Response)
async def create_posting_details(
    request: Create_Posting,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Posting_Response = await handle_create_posting(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@posting_router.post("/bulk", response_model=Create_Bulk_Posting_Response)
async def create_bulk_posting_details(
    request: Create_Multiple_Posting,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Bulk_Posting_Response = await handle_create_multiple_postings(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )

@posting_router.patch("/{posting_id}", response_model=Update_Posting_Status_Response)
async def update_posting_details(
    posting_id: UUID,
    request: Update_Posting,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Posting_Status_Response = await handle_update_posting(
        posting_id=posting_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@posting_router.delete("/{posting_id}", response_model=Delete_Posting_Response)
async def delete_posting_details(
    posting_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Posting_Response = await handle_delete_posting(
        posting_id=posting_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )
