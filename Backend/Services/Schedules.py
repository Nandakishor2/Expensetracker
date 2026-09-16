from Database.Schedules import addNewSchedule, getSchedule, getScheduleList, updateSchedule, deleteSchedule,createMultipleSchedules , updateScheduleStatus
from Database.Categories import findCategoryDetails
from Services.Categories import get_category_by_key
from Responses.Schedules import CreateScheduleResponse, GetScheduleResponse, UpdateScheduleResponse, DeleteScheduleResponse , LoadSchedulesResponse

from Models.Schedules import Schedule, CreateSchedule, UpdateSchedule, ScheduleFilter,StatusEnum, UpdateScheduleStatus
from Schema.Schedules import SchedulesSchema
from Utils.GenerateUUID import generateUUID
from typing import Optional


from Responses.Loans import GetLoanDetailsResponse
from Services.Loans import handleGetAllLoans
from Models.Loans import LoanFilter


from Responses.Bills import GetBillResponse
from Services.Bills import handleGetBillList
from Models.Bills import BillFilter

from Responses.IncomeSource import GetIncomeSourceResponse
from Services.IncomeSource import handleGetIncomeSourceList
from Models.IncomeSource import IncomeSourceFilter
from datetime import datetime,timezone
from Models.Schedules import TransactionTypeEnum
import logging

def validate_category_type_matches_schedule(category_type: str, transaction_type: str):
    cat_type = (category_type or "").upper()
    tx_type = str(transaction_type or "").upper()

    if tx_type in ["CREDIT", "INCOME"]:
        valid_cat_types = ["INCOME", "CREDIT"]
    elif tx_type in ["DEBIT"]:
        valid_cat_types = ["BILL", "LOAN", "EXPENSE", "DEBIT"]
    elif tx_type in ["BILL"]:
        valid_cat_types = ["BILL", "EXPENSE", "DEBIT"]
    elif tx_type in ["LOAN"]:
        valid_cat_types = ["LOAN", "EXPENSE", "DEBIT"]
    else:
        valid_cat_types = [tx_type]

    if cat_type and cat_type not in valid_cat_types:
        raise ValueError(f"Category type '{category_type}' does not match Schedule transaction type '{transaction_type}'")

async def _resolve_category(category_id: Optional[str] = None, category_key: Optional[str] = None) -> dict:
    if category_id:
        try:
            return await findCategoryDetails(category_id)
        except Exception:
            pass
    if category_key:
        return await get_category_by_key(category_key)
    raise ValueError("categoryID is required")

async def handleCreateSchedule(createSchedule : CreateSchedule) -> CreateScheduleResponse:
    category = await _resolve_category(category_id=createSchedule.categoryID)
    if not category.get("activeStatus", True):
        raise ValueError(f"Category '{category.get('categoryID')}' is inactive")

    validate_category_type_matches_schedule(category.get("type", ""), createSchedule.transactionType)

    schedule_data = createSchedule.model_dump()
    schedule_data["categoryID"] = category["categoryID"]
    schedule_data["categoryKey"] = category.get("key")

    scheduleSchema : SchedulesSchema = SchedulesSchema(**schedule_data,
        scheduleID= generateUUID()
    )
    result : str = await addNewSchedule(scheduleSchema)    
    return CreateScheduleResponse(
        scheduleID = result,
        statusCode = 200,
        message = "Schedule created successfully",
    )

async def _attach_category_object(schedule_dict: dict) -> Schedule:
    sched_obj = Schedule(**schedule_dict)
    cat_id = getattr(sched_obj, "categoryID", None)
    cat_key = getattr(sched_obj, "categoryKey", None)
    if cat_id or cat_key:
        try:
            cat_doc = await _resolve_category(category_id=cat_id, category_key=cat_key)
            sched_obj.category = {
                "key": cat_doc.get("key"),
                "name": cat_doc.get("categoryName"),
                "type": cat_doc.get("type"),
                "categoryID": cat_doc.get("categoryID")
            }
        except Exception:
            pass
    return sched_obj

async def handleGetSchedule(scheduleID : str) -> GetScheduleResponse:
    result : dict = await getSchedule(scheduleID)
    sched_obj = await _attach_category_object(result)
    return GetScheduleResponse(
        statusCode = 200,
        message = "Schedule fetched successfully",
        schedule = sched_obj
    )

async def handleGetScheduleList(filters: Optional[ScheduleFilter] = None) -> GetScheduleResponse:
    result : list[dict] = await getScheduleList(filters)
    schedule_list = []
    for sched in result:
        schedule_list.append(await _attach_category_object(sched))
    return GetScheduleResponse(
        statusCode = 200,
        message = "Schedule list fetched successfully",
        scheduleList = schedule_list
    )

async def handleUpdateSchedule(scheduleID : str, updateScheduleData : UpdateSchedule) -> UpdateScheduleResponse:
    if updateScheduleData.categoryID:
        category = await findCategoryDetails(updateScheduleData.categoryID)
        if not category.get("activeStatus", True):
            raise ValueError(f"Category '{updateScheduleData.categoryID}' is inactive")
        if updateScheduleData.transactionType:
            validate_category_type_matches_schedule(category.get("type", ""), updateScheduleData.transactionType)

    result : dict = await updateSchedule(scheduleID, updateScheduleData)
    sched_obj = await _attach_category_object(result)
    return UpdateScheduleResponse(
        statusCode = 200,
        message = "Schedule updated successfully",
        schedule = sched_obj
    )

async def handleDeleteSchedule(scheduleID : str) -> DeleteScheduleResponse:
    await deleteSchedule(scheduleID)
    return DeleteScheduleResponse(
        statusCode = 200,
        message = "Schedule deleted successfully"
    )


async def handleLoadSchedules() -> GetScheduleResponse:

    scheduleRecords : list[SchedulesSchema] = list()
    today = datetime.now(timezone.utc)
    # Step 1 , Get all records from Loans 
    loanFilters : LoanFilter  = LoanFilter(
            activeStatus = True
        )
    loanDetailResponse : GetLoanDetailsResponse = await handleGetAllLoans(loanFilters)
    if loanDetailResponse.loanDetailsList:
        for row in loanDetailResponse.loanDetailsList:
            scheduleRecords.append(
                SchedulesSchema(
                    scheduleID = f"{today.strftime('%B')}-{today.strftime('%Y')}-{row.loanID}",
                    name = row.companyName,
                    description = row.purpose,
                    categoryID = row.categoryId or "loan-category-id",
                    categoryKey = row.categoryKey or "PERSONAL_LOAN",
                    dueDate = datetime(today.year,today.month,row.emiDate),
                    loanID = row.loanID,
                    transactionType = TransactionTypeEnum.DEBIT,
                    amount = row.emiAmount,
                    sessionStatus = StatusEnum.PENDING
                )
            )
    else:
        logging.exception("Could not find loan details")

    # Step 2 , Get all records from Bills 
    billFilters : BillFilter  = BillFilter(
            isActive = True
    )
    billDetailsResponse : GetBillResponse = await handleGetBillList(billFilters)
    if billDetailsResponse.billList:
        for row in billDetailsResponse.billList:
            scheduleRecords.append(
                SchedulesSchema(
                    scheduleID = f"{today.strftime('%B')}-{today.strftime('%Y')}-{row.billID}",
                    name = row.organization,
                    description = row.description,
                    categoryID = row.categoryId or "bill-category-id",
                    categoryKey = row.categoryKey or "ELECTRICITY",
                    dueDate = datetime(today.year,today.month,row.dueDate),
                    billID = row.billID,
                    transactionType = TransactionTypeEnum.DEBIT,
                    amount = 0,
                    sessionStatus = StatusEnum.PENDING
                )
            )


    else:
        logging.exception("Could not find bill details")

    # Step 3 , Get all records from Bills 
    incomeSourceFilter : IncomeSourceFilter  = IncomeSourceFilter(
        incomeSourceStatus = True
    )
    incomeSourceDetailsResponse : GetIncomeSourceResponse = await handleGetIncomeSourceList(incomeSourceFilter)
    if incomeSourceDetailsResponse.incomeSourceList:
        for row in incomeSourceDetailsResponse.incomeSourceList:
            scheduleRecords.append(
                SchedulesSchema(
                    scheduleID = f"{today.strftime('%B')}-{today.strftime('%Y')}-{row.incomeID}",
                    name = row.sourceName,
                    description = row.sourceName,
                    categoryID = row.categoryId or "income-category-id",
                    categoryKey = row.categoryKey or "SALARY",
                    dueDate = datetime(today.year,today.month,row.creditedDate),
                    incomeID = row.incomeID,
                    transactionType = TransactionTypeEnum.CREDIT,
                    amount = row.amount,
                    sessionStatus = StatusEnum.PENDING
                )
            )
    else:
        logging.exception("Could not find bill details")

    result = await createMultipleSchedules(scheduleRecords)
    if result:
        return GetScheduleResponse(
            statusCode = 200,
            message = "Schedules loaded successfully",
            scheduleList = scheduleRecords
        )
    else:
        logging.exception("Failed to load schedules")
        return GetScheduleResponse(
            statusCode = 500,
            message = "Failed to load schedules"
        )

async def handleUpdateScheduleStatus(request : UpdateScheduleStatus) -> UpdateScheduleResponse:
    result : dict =await updateScheduleStatus( schedueID=request.scheduleID, scheduleStatus=request.sessionStatus)
    if result:
        sched_obj = await _attach_category_object(result)
        return UpdateScheduleResponse(
            statusCode = 200,
            message = "Schedule status updated successfully",
            schedule = sched_obj
        )
    else:
        logging.exception("Failed to update schedule status")
        return UpdateScheduleResponse(
            statusCode = 500,
            message = "Failed to update schedule status"
        )
