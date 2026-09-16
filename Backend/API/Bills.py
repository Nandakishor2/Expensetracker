from Responses.Bills import CreateBillResponse, GetBillResponse, UpdateBillResponse, DeleteBillResponse
from Services.Bills import handleCreateBill, handleDeleteBill, handleGetBill, handleGetBillList, handleUpdateBill
from Models.Bills import CreateBills, UpdateBills, BillFilter
from fastapi.responses import JSONResponse
from fastapi.routing import APIRouter
from fastapi import Depends

billRouter = APIRouter(prefix="/Bills",tags=["Bills"])

@billRouter.get("/")
async def getBillList(filters: BillFilter = Depends()):
    response : GetBillResponse = await handleGetBillList(filters)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_defaults=True,exclude_none=True,exclude_unset=True,mode="json")
    )

@billRouter.get("/{billID}")
async def getBillDetails(billID:str):
    response : GetBillResponse = await handleGetBill(billID)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_defaults=True,exclude_none=True,exclude_unset=True,mode="json")
    )

@billRouter.post("/")
async def createBill(bill:CreateBills):
    response : CreateBillResponse = await handleCreateBill(bill)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_defaults=True,exclude_none=True,exclude_unset=True,mode="json")
    )

@billRouter.put("/{billID}")
async def updateBill(billID:str,bill:UpdateBills):
    response : UpdateBillResponse = await handleUpdateBill(billID,bill)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_defaults=True,exclude_none=True,exclude_unset=True,mode="json")
    )

@billRouter.delete("/{billID}")
async def deleteBill(billID:str):
    response : DeleteBillResponse = await handleDeleteBill(billID)
    return JSONResponse(
        status_code=response.statusCode,
        content=response.model_dump(exclude_defaults=True,exclude_none=True,exclude_unset=True,mode="json")
    )
