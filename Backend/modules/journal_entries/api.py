from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Journal_Entry_Response,
    Delete_Journal_Entry_Response,
    Get_Journal_Entry_Details_Response,
    Get_Journal_Entry_Dropdown_Response,
    Update_Journal_Entry_Status_Response,
)
from .schema import Create_Journal_Entry, Update_Journal_Entry
from .service import (
    handle_create_journal_entry,
    handle_delete_journal_entry,
    handle_get_journal_entries,
    handle_get_journal_entries_dropdown,
    handle_get_journal_entry_by_id,
    handle_update_journal_entry,
)

journal_entry_router = APIRouter(
    prefix="/api/journal_entry", tags=["Journal Entry"]
)


@journal_entry_router.get(
    "/", response_model=Get_Journal_Entry_Details_Response
)
async def get_journal_entry_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Journal_Entry_Details_Response = (
        await handle_get_journal_entries(request=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@journal_entry_router.get(
    "/dropdown", response_model=Get_Journal_Entry_Dropdown_Response
)
async def get_journal_entry_dropdown(
    db: AsyncSession = Depends(get_db),
):
    response: Get_Journal_Entry_Dropdown_Response = (
        await handle_get_journal_entries_dropdown(db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@journal_entry_router.get(
    "/{journal_entry_id}", response_model=Get_Journal_Entry_Details_Response
)
async def get_journal_entry_by_id(
    journal_entry_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Journal_Entry_Details_Response = (
        await handle_get_journal_entry_by_id(
            journal_entry_id=journal_entry_id, db=db
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@journal_entry_router.post("/", response_model=Create_Journal_Entry_Response)
async def create_journal_entry_details(
    request: Create_Journal_Entry,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Journal_Entry_Response = (
        await handle_create_journal_entry(request_body=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )


@journal_entry_router.patch(
    "/{journal_entry_id}", response_model=Update_Journal_Entry_Status_Response
)
async def update_journal_entry_details(
    journal_entry_id: UUID,
    request: Update_Journal_Entry,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Journal_Entry_Status_Response = (
        await handle_update_journal_entry(
            journal_entry_id=journal_entry_id,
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


@journal_entry_router.delete(
    "/{journal_entry_id}", response_model=Delete_Journal_Entry_Response
)
async def delete_journal_entry_details(
    journal_entry_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Journal_Entry_Response = (
        await handle_delete_journal_entry(
            journal_entry_id=journal_entry_id,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(
            mode="json", exclude_defaults=True, exclude_none=True
        ),
        status_code=response.status_code,
    )
