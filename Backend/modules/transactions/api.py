from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Transaction_Response,
    Delete_Transaction_Response,
    Get_Transaction_Details_Response,
    Update_Transaction_Status_Response,
    Create_Multiple_Transaction_Response
)
from .schema import Create_Transaction, Update_Transaction,Create_Multiple_Transaction
from .service import (
    handle_create_transaction,
    handle_delete_transaction,
    handle_get_transaction_by_id,
    handle_get_transactions,
    handle_update_transaction,
    handle_multiple_create_transaction
)

transaction_router = APIRouter(prefix="/api/transaction", tags=["Transaction"])


@transaction_router.get("/", response_model=Get_Transaction_Details_Response)
async def get_transaction_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Transaction_Details_Response = await handle_get_transactions(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@transaction_router.get(
    "/{transaction_id}", response_model=Get_Transaction_Details_Response
)
async def get_transaction_by_id(
    transaction_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Transaction_Details_Response = await handle_get_transaction_by_id(
        transaction_id=transaction_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@transaction_router.post("/", response_model=Create_Transaction_Response)
async def create_transaction_details(
    request: Create_Transaction,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Transaction_Response = await handle_create_transaction(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )

@transaction_router.post(
    "/multiple", response_model=Create_Multiple_Transaction_Response
)
async def create_multiple_transaction_details(
    request: Create_Multiple_Transaction,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Multiple_Transaction_Response = (
        await handle_multiple_create_transaction(request_body=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )



@transaction_router.patch(
    "/{transaction_id}", response_model=Update_Transaction_Status_Response
)
async def update_transaction_details(
    transaction_id: UUID,
    request: Update_Transaction,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Transaction_Status_Response = await handle_update_transaction(
        transaction_id=transaction_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@transaction_router.delete(
    "/{transaction_id}", response_model=Delete_Transaction_Response
)
async def delete_transaction_details(
    transaction_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Transaction_Response = await handle_delete_transaction(
        transaction_id=transaction_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
