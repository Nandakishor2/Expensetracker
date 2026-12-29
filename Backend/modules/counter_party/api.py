from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Counter_Party_Response,
    Delete_Counter_Party_Response,
    Get_Counter_Party_Details_Response,
    Get_Counter_Party_Dropdown_Response,
    Update_Counter_Party_Status_Response,
)
from .schema import Create_Counter_Party, Update_Counter_Party
from .service import (
    handle_create_counter_party,
    handle_delete_counter_party,
    handle_get_counter_parties,
    handle_get_counter_parties_dropdown,
    handle_get_counter_party_by_id,
    handle_update_counter_party,
)

counter_party_router = APIRouter(
    prefix="/api/counter_party", tags=["Counter Party"]
)


@counter_party_router.get(
    "/", response_model=Get_Counter_Party_Details_Response
)
async def get_counter_party_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Counter_Party_Details_Response = (
        await handle_get_counter_parties(request=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@counter_party_router.get(
    "/dropdown", response_model=Get_Counter_Party_Dropdown_Response
)
async def get_counter_party_dropdown(
    db: AsyncSession = Depends(get_db),
):
    response: Get_Counter_Party_Dropdown_Response = (
        await handle_get_counter_parties_dropdown(db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@counter_party_router.get(
    "/{counter_party_id}", response_model=Get_Counter_Party_Details_Response
)
async def get_counter_party_by_id(
    counter_party_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Counter_Party_Details_Response = (
        await handle_get_counter_party_by_id(
            counter_party_id=counter_party_id, db=db
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@counter_party_router.post("/", response_model=Create_Counter_Party_Response)
async def create_counter_party_details(
    request: Create_Counter_Party,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Counter_Party_Response = (
        await handle_create_counter_party(request_body=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@counter_party_router.patch(
    "/{counter_party_id}", response_model=Update_Counter_Party_Status_Response
)
async def update_counter_party_details(
    counter_party_id: UUID,
    request: Update_Counter_Party,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Counter_Party_Status_Response = (
        await handle_update_counter_party(
            counter_party_id=counter_party_id,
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


@counter_party_router.delete(
    "/{counter_party_id}", response_model=Delete_Counter_Party_Response
)
async def delete_counter_party_details(
    counter_party_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Counter_Party_Response = (
        await handle_delete_counter_party(
            counter_party_id=counter_party_id,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )
