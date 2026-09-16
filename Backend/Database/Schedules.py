from Schema.Schedules import SchedulesSchema
from Schema.Transaction import TransactionSchema
from Exceptions.pymongo import DatabaseReadException, DatabaseWriteException, DatabaseDeleteException, DatabaseUpdateException
from Connections.MongoDB import getMongoDBConnection
import logging
from Models.Schedules import UpdateSchedule, ScheduleFilter,Schedule
from pymongo import ReturnDocument
from typing import Optional
from pymongo.errors import BulkWriteError
from Exceptions.Schedule import DuplicateScheduleException
from Models.Schedules import StatusEnum
from datetime import datetime, timezone
from Utils.GenerateUUID import generateUUID

async def addNewSchedule(schedule : SchedulesSchema) -> str:
    try:
        mongoDB = getMongoDBConnection()
        result  = await mongoDB["Schedules"].insert_one(schedule.model_dump())
        if result.acknowledged:
            return schedule.scheduleID
        raise DatabaseWriteException("Failed to add new schedule")
    except DatabaseWriteException:
        logging.exception("Failed to add new schedule")
        raise
    except Exception as e:
        logging.exception("Failed to add new schedule")
        raise DatabaseWriteException("Error in adding new schedule")

async def getSchedule(scheduleID : str) -> dict:
    try:
        mongoDB = getMongoDBConnection()
        result  = await mongoDB["Schedules"].find_one({"scheduleID" : scheduleID})
        if result is not None:
            return result
        raise DatabaseReadException("Failed to get schedule")
    except DatabaseReadException:
        logging.exception("Failed to get schedule")
        raise
    except Exception as e:
        logging.exception("Failed to get schedule")
        raise DatabaseReadException("Error in getting schedule")

async def getScheduleList(filters: Optional[ScheduleFilter] = None) -> list[dict]:
    try:
        mongoDB = getMongoDBConnection()
        query = {}
        if filters:
            if filters.sessionStatus:
                query["sessionStatus"] = filters.sessionStatus
            if filters.transactionType:
                query["transactionType"] = filters.transactionType
            if filters.dueDateFrom is not None or filters.dueDateTo is not None:
                query["dueDate"] = {}
                if filters.dueDateFrom is not None:
                    query["dueDate"]["$gte"] = filters.dueDateFrom
                if filters.dueDateTo is not None:
                    query["dueDate"]["$lte"] = filters.dueDateTo
            if filters.loanID:
                query["loanID"] = filters.loanID
            if filters.billID:
                query["billID"] = filters.billID
            if filters.incomeID:
                query["incomeID"] = filters.incomeID
            if filters.minAmount is not None or filters.maxAmount is not None:
                query["amount"] = {}
                if filters.minAmount is not None:
                    query["amount"]["$gte"] = filters.minAmount
                if filters.maxAmount is not None:
                    query["amount"]["$lte"] = filters.maxAmount

        result  = await mongoDB["Schedules"].find(query).to_list(length=None)
        if result is not None:
            return result
        raise DatabaseReadException("Failed to get schedule list")
    except DatabaseReadException:
        logging.exception("Failed to get schedule list")
        raise
    except Exception as e:
        logging.exception("Failed to get schedule list")
        raise DatabaseReadException("Error in getting schedule list")

async def updateSchedule(scheduleID : str, updateSchedule : UpdateSchedule) -> dict:
    try:
        mongoDB = getMongoDBConnection()
        result = await mongoDB["Schedules"].find_one_and_update(
            {"scheduleID" : scheduleID},
            {
                "$set" : updateSchedule.model_dump(exclude_unset=True)
            },
            return_document=ReturnDocument.AFTER
        )
        if result is not None:
            return result
        raise DatabaseUpdateException("Failed to update schedule")
    except DatabaseUpdateException:
        logging.exception("Failed to update schedule")
        raise
    except Exception as e:
        logging.exception("Failed to update schedule")
        raise DatabaseUpdateException("Error in updating schedule")

async def deleteSchedule(scheduleID : str) -> bool:
    try:
        mongoDB = getMongoDBConnection()
        result = await mongoDB["Schedules"].find_one_and_delete(
            {"scheduleID" : scheduleID}
        )
        if result is not None:
            return True
        raise DatabaseDeleteException("Failed to delete schedule")
    except DatabaseDeleteException:
        logging.exception("Failed to delete schedule")
        raise
    except Exception as e:
        logging.exception("Failed to delete schedule")
        raise DatabaseDeleteException("Error in deleting schedule")

async def createMultipleSchedules(schedules : list[SchedulesSchema]) -> bool:
    try:
        mongoDB = getMongoDBConnection()
        
        result = await mongoDB["Schedules"].insert_many(
            [schedule.model_dump(mode="json") for schedule in schedules]
        )

        if result.acknowledged:
            return True
        else:
            raise DatabaseWriteException(message="Failed to add multiple schedules")
    except DatabaseWriteException:
        logging.exception("Failed to add multiple schedules")
        raise
    except BulkWriteError as e:
        for error in e.details["writeErrors"]:
            if error["code"] == 11000:
                raise DuplicateScheduleException(
                    schedule = Schedule(**error["op"])

                )
        
    except Exception as e:
        logging.exception("Failed to add multiple schedules")
        raise DatabaseWriteException(message="Error while adding multiple schedules")

async def updateScheduleStatus(schedueID : str , scheduleStatus : StatusEnum) -> dict:
    mongoDB = getMongoDBConnection()
    try:
        session = mongoDB.client.start_session()

        result = await mongoDB["Schedules"].find_one_and_update(
            {"scheduleID" : schedueID},
            {
                "$set" : {"sessionStatus" : scheduleStatus}
            },
            return_document=ReturnDocument.AFTER,
            session=session
        )
        if result is not None:
            if scheduleStatus == StatusEnum.COMPLETED or str(scheduleStatus).lower() == "completed":
                # Idempotency check: check if transaction already created for this schedule
                existing_tx = await mongoDB["Transactions"].find_one(
                    {"scheduleID": schedueID},
                    session=session
                )
                if not existing_tx:
                    category_key = result.get("categoryKey") or "GENERAL"
                    category_doc = await mongoDB["Categories"].find_one(
                        {"key": category_key.upper()},
                        session=session
                    )
                    category_name = category_doc.get("categoryName") if category_doc else category_key

                    tx_schema = TransactionSchema(
                        transactionID=generateUUID(),
                        category=category_name,
                        categoryKey=category_key.upper(),
                        categoryId=result.get("categoryId") or (category_doc.get("categoryID") if category_doc else None),
                        description=result.get("description") or result.get("name") or "Schedule Completed",
                        transactionDate=datetime.now(timezone.utc),
                        scheduleID=schedueID,
                        loanID=result.get("loanID"),
                        billID=result.get("billID"),
                        incomeID=result.get("incomeID"),
                        transactionType=result.get("transactionType", "credit"),
                        amount=result.get("amount", 0.0),
                        createdDate=datetime.now(timezone.utc)
                    )
                    await mongoDB["Transactions"].insert_one(
                        tx_schema.model_dump(),
                        session=session
                    )
            return result
        raise DatabaseUpdateException("Failed to update schedule status")
    except DatabaseUpdateException:
        logging.exception("Failed to update schedule status")
        raise
    except Exception as e:
        logging.exception("Failed to update schedule status")
        raise DatabaseUpdateException("Error in updating schedule status")

    finally:
        await session.end_session()