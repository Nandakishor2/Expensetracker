from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Raw_Transaction_Response,
    Delete_Raw_Transaction_Response,
    Get_Raw_Transaction_Details_Response,
    Update_Raw_Transaction_Status_Response,
)
from .schema import Create_Raw_Transaction, Update_Raw_Transaction
from .service import (
    handle_create_raw_transaction,
    handle_delete_raw_transaction,
    handle_get_raw_transaction_by_id,
    handle_get_raw_transactions,
    handle_update_raw_transaction,
)

raw_transaction_router = APIRouter(
    prefix="/api/raw_transaction", tags=["Raw Transaction"]
)


@raw_transaction_router.get(
    "/", response_model=Get_Raw_Transaction_Details_Response
)
async def get_raw_transaction_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Raw_Transaction_Details_Response = (
        await handle_get_raw_transactions(request=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@raw_transaction_router.get(
    "/{raw_transaction_id}", response_model=Get_Raw_Transaction_Details_Response
)
async def get_raw_transaction_by_id(
    raw_transaction_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Raw_Transaction_Details_Response = (
        await handle_get_raw_transaction_by_id(
            raw_transaction_id=raw_transaction_id, db=db
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@raw_transaction_router.post("/", response_model=Create_Raw_Transaction_Response)
async def create_raw_transaction_details(
    request: Create_Raw_Transaction,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Raw_Transaction_Response = (
        await handle_create_raw_transaction(request_body=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@raw_transaction_router.patch(
    "/{raw_transaction_id}",
    response_model=Update_Raw_Transaction_Status_Response,
)
async def update_raw_transaction_details(
    raw_transaction_id: UUID,
    request: Update_Raw_Transaction,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Raw_Transaction_Status_Response = (
        await handle_update_raw_transaction(
            raw_transaction_id=raw_transaction_id,
            request_body=request,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@raw_transaction_router.delete(
    "/{raw_transaction_id}", response_model=Delete_Raw_Transaction_Response
)
async def delete_raw_transaction_details(
    raw_transaction_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Raw_Transaction_Response = (
        await handle_delete_raw_transaction(
            raw_transaction_id=raw_transaction_id,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )
