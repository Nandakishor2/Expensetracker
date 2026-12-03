from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Credit_Card_Response,
    Delete_Credit_Card_Response,
    Get_Credit_Card_Details_Response,
    Update_Credit_Card_Status_Response,
)
from .schema import Create_Credit_Card, Update_Credit_Card
from .service import (
    handle_create_credit_card,
    handle_delete_credit_card,
    handle_get_credit_card_by_id,
    handle_get_credit_cards,
    handle_update_credit_card,
)

credit_card_router = APIRouter(prefix="/api/credit_card", tags=["Credit Card"])


@credit_card_router.get("/", response_model=Get_Credit_Card_Details_Response)
async def get_credit_card_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Credit_Card_Details_Response = await handle_get_credit_cards(
        request=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@credit_card_router.get("/{credit_card_id}", response_model=Get_Credit_Card_Details_Response)
async def get_credit_card_by_id(
    credit_card_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Credit_Card_Details_Response = await handle_get_credit_card_by_id(
        credit_card_id=credit_card_id, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@credit_card_router.post("/", response_model=Create_Credit_Card_Response)
async def create_credit_card_details(
    request: Create_Credit_Card,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Credit_Card_Response = await handle_create_credit_card(
        request_body=request, db=db
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@credit_card_router.patch("/{credit_card_id}", response_model=Update_Credit_Card_Status_Response)
async def update_credit_card_details(
    credit_card_id: UUID,
    request: Update_Credit_Card,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Credit_Card_Status_Response = await handle_update_credit_card(
        credit_card_id=credit_card_id,
        request_body=request,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@credit_card_router.delete("/{credit_card_id}", response_model=Delete_Credit_Card_Response)
async def delete_credit_card_details(
    credit_card_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Credit_Card_Response = await handle_delete_credit_card(
        credit_card_id=credit_card_id,
        db=db,
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
