from Database.Schedules import addNewSchedule, getSchedule, getScheduleList, updateSchedule, deleteSchedule
from Responses.Schedules import CreateScheduleResponse, GetScheduleResponse, UpdateScheduleResponse, DeleteScheduleResponse , LoadSchedulesResponse

from Models.Schedules import Schedule, CreateSchedule, UpdateSchedule, ScheduleFilter,StatusEnum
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
async def handleCreateSchedule(createSchedule : CreateSchedule) -> CreateScheduleResponse:
    scheduleSchema : SchedulesSchema = SchedulesSchema(**createSchedule.model_dump(),
        scheduleID= generateUUID()
    )
    result : str = await addNewSchedule(scheduleSchema)    
    return CreateScheduleResponse(
        scheduleID = result,
        statusCode = 200,
        message = "Schedule created successfully",
    )

async def handleGetSchedule(scheduleID : str) -> GetScheduleResponse:
    result : dict = await getSchedule(scheduleID)
    return GetScheduleResponse(
        statusCode = 200,
        message = "Schedule fetched successfully",
        schedule = Schedule(**result)
    )

async def handleGetScheduleList(filters: Optional[ScheduleFilter] = None) -> GetScheduleResponse:
    result : list[dict] = await getScheduleList(filters)
    return GetScheduleResponse(
        statusCode = 200,
        message = "Schedule list fetched successfully",
        scheduleList = [Schedule(**sched) for sched in result]
    )

async def handleUpdateSchedule(scheduleID : str, updateScheduleData : UpdateSchedule) -> UpdateScheduleResponse:
    result : dict = await updateSchedule(scheduleID, updateScheduleData)
    return UpdateScheduleResponse(
        statusCode = 200,
        message = "Schedule updated successfully",
        schedule = Schedule(**result)
    )

async def handleDeleteSchedule(scheduleID : str) -> DeleteScheduleResponse:
    await deleteSchedule(scheduleID)
    return DeleteScheduleResponse(
        statusCode = 200,
        message = "Schedule deleted successfully"
    )


async def handleLoadSchedules() -> LoadSchedulesResponse:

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
            SchedulesSchema(
                    scheduleID = f"{today.strftime('%B')}-{today.strftime('%Y')}-{row.billID}",
                    name = row.organization,
                    description = row.description,
                    dueDate = datetime(today.year,today.month,row.dueDate),
                    billID = row.billID,
                    transactionType = TransactionTypeEnum.DEBIT,
                    amount = 0,
                    sessionStatus = StatusEnum.PENDING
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
            SchedulesSchema(
                scheduleID = f"{today.strftime('%B')}-{today.strftime('%Y')}-{row.incomeID}",
                name = row.sourceName,
                description = row.sourceName,
                dueDate = datetime(today.year,today.month,row.creditedDate),
                incomeID = row.incomeID,
                transactionType = TransactionTypeEnum.CREDIT,
                amount = row.amount,
                sessionStatus = StatusEnum.PENDING
            )
    else:
        logging.exception("Could not find bill details")

    print(scheduleRecords)