from uuid import UUID

from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlalchemy.ext.asyncio import AsyncSession

from connections.postgres import get_db
from utility.pagination import PaginationParameters
from .responses import (
    Create_Transaction_Application_Response,
    Delete_Transaction_Application_Response,
    Get_Transaction_Application_Details_Response,
    Update_Transaction_Application_Status_Response,
)
from .schema import Create_Transaction_Application, Update_Transaction_Application
from .service import (
    handle_create_transaction_application,
    handle_delete_transaction_application,
    handle_get_transaction_application_by_id,
    handle_get_transaction_applications,
    handle_update_transaction_application,
)

transaction_application_router = APIRouter(
    prefix="/api/application", tags=["Transaction Application"]
)


@transaction_application_router.get(
    "/", response_model=Get_Transaction_Application_Details_Response
)
async def get_transaction_application_details(
    request: PaginationParameters = Depends(),
    db: AsyncSession = Depends(get_db),
):
    response: Get_Transaction_Application_Details_Response = (
        await handle_get_transaction_applications(request=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@transaction_application_router.get(
    "/{application_id}", response_model=Get_Transaction_Application_Details_Response
)
async def get_transaction_application_by_id(
    application_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Get_Transaction_Application_Details_Response = (
        await handle_get_transaction_application_by_id(
            application_id=application_id, db=db
        )
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@transaction_application_router.post(
    "/", response_model=Create_Transaction_Application_Response
)
async def create_transaction_application_details(
    request: Create_Transaction_Application,
    db: AsyncSession = Depends(get_db),
):
    response: Create_Transaction_Application_Response = (
        await handle_create_transaction_application(request_body=request, db=db)
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@transaction_application_router.patch(
    "/{application_id}",
    response_model=Update_Transaction_Application_Status_Response,
)
async def update_transaction_application_details(
    application_id: UUID,
    request: Update_Transaction_Application,
    db: AsyncSession = Depends(get_db),
):
    response: Update_Transaction_Application_Status_Response = (
        await handle_update_transaction_application(
            application_id=application_id,
            request_body=request,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )


@transaction_application_router.delete(
    "/{application_id}", response_model=Delete_Transaction_Application_Response
)
async def delete_transaction_application_details(
    application_id: UUID,
    db: AsyncSession = Depends(get_db),
):
    response: Delete_Transaction_Application_Response = (
        await handle_delete_transaction_application(
            application_id=application_id,
            db=db,
        )
    )
    return JSONResponse(
        content=response.model_dump(mode="json", exclude_defaults=True, exclude_none=True),
        status_code=response.status_code,
    )
