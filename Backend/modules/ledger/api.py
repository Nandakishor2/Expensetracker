from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Ledger_Account_Response,
    Delete_Ledger_Account_Response,
    Get_Ledger_Account_Details_Response,
    Get_Ledger_Account_Dropdown_Response,
    Update_Ledger_Account_Status_Response,
)
from .schema import Create_Ledger_Account, Update_Ledger_Account
from .service import (
    handle_create_ledger_account,
    handle_delete_ledger_account,
    handle_get_ledger_account_by_id,
    handle_get_ledger_accounts,
    handle_get_ledger_accounts_dropdown,
    handle_update_ledger_account,
)

ledger_account_router = APIRouter(
    prefix="/api/ledger_account", tags=["Ledger Account"]
)


@ledger_account_router.get(
    "/", response_model=Get_Ledger_Account_Details_Response
)
async def get_ledger_account_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Ledger_Account_Details_Response = (
        await handle_get_ledger_accounts(request=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@ledger_account_router.get(
    "/dropdown", response_model=Get_Ledger_Account_Dropdown_Response
)
async def get_ledger_account_dropdown(
    db: AsyncSession = Depends(get_db),
):
    response: Get_Ledger_Account_Dropdown_Response = (
        await handle_get_ledger_accounts_dropdown(db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@ledger_account_router.get(
    "/{ledger_account_id}", response_model=Get_Ledger_Account_Details_Response
)
async def get_ledger_account_by_id(
    ledger_account_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Ledger_Account_Details_Response = (
        await handle_get_ledger_account_by_id(
            ledger_account_id=ledger_account_id, db=db
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@ledger_account_router.post("/", response_model=Create_Ledger_Account_Response)
async def create_ledger_account_details(
    request: Create_Ledger_Account,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Ledger_Account_Response = (
        await handle_create_ledger_account(request_body=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@ledger_account_router.patch(
    "/{ledger_account_id}", response_model=Update_Ledger_Account_Status_Response
)
async def update_ledger_account_details(
    ledger_account_id: UUID,
    request: Update_Ledger_Account,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Ledger_Account_Status_Response = (
        await handle_update_ledger_account(
            ledger_account_id=ledger_account_id,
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


@ledger_account_router.delete(
    "/{ledger_account_id}", response_model=Delete_Ledger_Account_Response
)
async def delete_ledger_account_details(
    ledger_account_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Ledger_Account_Response = (
        await handle_delete_ledger_account(
            ledger_account_id=ledger_account_id,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )
