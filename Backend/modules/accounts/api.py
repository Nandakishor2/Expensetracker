from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Account_Response,
    Delete_Account_Response,
    Get_Account_Details_Response,
    Update_Account_Status_Response,
)
from .schema import Create_Account, Update_Account
from .service import (
    handle_create_account,
    handle_delete_account,
    handle_get_account_by_id,
    handle_get_accounts,
    handle_update_account,
)

account_router = APIRouter(prefix="/api/account", tags=["Account"])


@account_router.get("/", response_model=Get_Account_Details_Response)
async def get_account_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Account_Details_Response = await handle_get_accounts(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@account_router.get("/{account_id}", response_model=Get_Account_Details_Response)
async def get_account_by_id(
    account_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Account_Details_Response = await handle_get_account_by_id(
        account_id=account_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@account_router.post("/", response_model=Create_Account_Response)
async def create_account_details(
    request: Create_Account,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Account_Response = await handle_create_account(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@account_router.patch("/{account_id}", response_model=Update_Account_Status_Response)
async def update_account_details(
    account_id: UUID,
    request: Update_Account,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Account_Status_Response = await handle_update_account(
        account_id=account_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@account_router.delete("/{account_id}", response_model=Delete_Account_Response)
async def delete_account_details(
    account_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Account_Response = await handle_delete_account(
        account_id=account_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
