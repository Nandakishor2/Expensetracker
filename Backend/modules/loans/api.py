from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Loan_Response,
    Delete_Loan_Response,
    Get_Loan_Details_Response,
    Update_Loan_Status_Response,
)
from .schema import Create_Loan, Update_Loan
from .service import (
    handle_create_loan,
    handle_delete_loan,
    handle_get_loan_by_id,
    handle_get_loans,
    handle_update_loan,
)

loan_router = APIRouter(prefix="/api/loan", tags=["Loan"])


@loan_router.get("/", response_model=Get_Loan_Details_Response)
async def get_loan_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Loan_Details_Response = await handle_get_loans(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@loan_router.get("/{loan_id}", response_model=Get_Loan_Details_Response)
async def get_loan_by_id(
    loan_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Loan_Details_Response = await handle_get_loan_by_id(
        loan_id=loan_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@loan_router.post("/", response_model=Create_Loan_Response)
async def create_loan_details(
    request: Create_Loan,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Loan_Response = await handle_create_loan(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@loan_router.patch("/{loan_id}", response_model=Update_Loan_Status_Response)
async def update_loan_details(
    loan_id: UUID,
    request: Update_Loan,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Loan_Status_Response = await handle_update_loan(
        loan_id=loan_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@loan_router.delete("/{loan_id}", response_model=Delete_Loan_Response)
async def delete_loan_details(
    loan_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Loan_Response = await handle_delete_loan(
        loan_id=loan_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
