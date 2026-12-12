from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Gmail_Transaction_Response,
    Delete_Gmail_Transaction_Response,
    Get_Gmail_Transaction_Details_Response,
    Update_Gmail_Transaction_Status_Response,
)
from .schema import Create_Gmail_Transaction, Update_Gmail_Transaction
from .service import (
    handle_create_gmail_transaction,
    handle_delete_gmail_transaction,
    handle_get_gmail_transaction_by_id,
    handle_get_gmail_transactions,
    handle_update_gmail_transaction,
)

gmail_transaction_router = APIRouter(
    prefix="/api/gmail_transaction", tags=["Gmail Transaction"]
)


@gmail_transaction_router.get(
    "/", response_model=Get_Gmail_Transaction_Details_Response
)
async def get_gmail_transaction_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Gmail_Transaction_Details_Response = (
        await handle_get_gmail_transactions(request=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@gmail_transaction_router.get(
    "/{gmail_transaction_id}", response_model=Get_Gmail_Transaction_Details_Response
)
async def get_gmail_transaction_by_id(
    gmail_transaction_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Gmail_Transaction_Details_Response = (
        await handle_get_gmail_transaction_by_id(
            gmail_transaction_id=gmail_transaction_id, db=db
        )
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@gmail_transaction_router.post(
    "/", response_model=Create_Gmail_Transaction_Response
)
async def create_gmail_transaction_details(
    request: Create_Gmail_Transaction,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Gmail_Transaction_Response = (
        await handle_create_gmail_transaction(request_body=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@gmail_transaction_router.patch(
    "/{gmail_transaction_id}", response_model=Update_Gmail_Transaction_Status_Response
)
async def update_gmail_transaction_details(
    gmail_transaction_id: UUID,
    request: Update_Gmail_Transaction,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Gmail_Transaction_Status_Response = (
        await handle_update_gmail_transaction(
            gmail_transaction_id=gmail_transaction_id,
            request_body=request,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@gmail_transaction_router.delete(
    "/{gmail_transaction_id}", response_model=Delete_Gmail_Transaction_Response
)
async def delete_gmail_transaction_details(
    gmail_transaction_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Gmail_Transaction_Response = (
        await handle_delete_gmail_transaction(
            gmail_transaction_id=gmail_transaction_id,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
