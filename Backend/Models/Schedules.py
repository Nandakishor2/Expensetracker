from pydantic import BaseModel, Field, model_validator
from enum import Enum
from typing import Optional
from datetime import datetime

class StatusEnum(str,Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    
class TransactionTypeEnum(str,Enum):
    CREDIT = "credit"
    DEBIT = "debit"


class ScheduleBase(BaseModel):
    name:Optional[str] = Field(default=None,description="Name of the schedule ")
    description:Optional[str] = Field(default=None,description="Short explanation for the schedule")
    categoryID:str = Field(...,description="Category ID reference")
    dueDate:datetime = Field(default=...,description="Duedate when the schedule transaction")
    loanID:Optional[str] = Field(default=None,description="Loan For which emi must be paid")
    billID:Optional[str] = Field(default=None,description="Bill which must be paid")
    incomeID:Optional[str] = Field(default=None,description="Income that is about to come ")
    transactionType:TransactionTypeEnum = Field(default=TransactionTypeEnum.CREDIT,description="Credit / Debit")
    amount:float = Field(default=None,description="Amount that is to be transacted")
    sessionStatus:StatusEnum = Field(default=StatusEnum.PENDING,description="Status Enum ")

    @model_validator(mode="before")
    @classmethod
    def populate_category_id(cls, values):
        if isinstance(values, dict):
            if "categoryId" in values and "categoryID" not in values:
                values["categoryID"] = values["categoryId"]
        return values

class Schedule(ScheduleBase):
    scheduleID:str = Field(default=None,description="Unique Identifier for the Schedules")
    category:Optional[dict] = Field(default=None,description="Resolved category object if attached")

class CreateSchedule(ScheduleBase):
    pass

class UpdateSchedule(BaseModel):
    name:Optional[str] = Field(default=None,description="Name of the schedule ")
    description:Optional[str] = Field(default=None,description="Short explanation for the schedule")
    categoryID:Optional[str] = Field(default=None,description="Category ID reference")
    dueDate:Optional[str] = Field(default=None,description="Duedate when the schedule is")
    loanID:Optional[str] = Field(default=None,description="Loan For which emi must be paid")
    billID:Optional[str] = Field(default=None,description="Bill which must be paid")
    incomeID:Optional[str] = Field(default=None,description="Income that is about to come ")
    transactionType:Optional[TransactionTypeEnum] = Field(default=None,description="Credit / Debit")
    amount:Optional[float] = Field(default=None,description="Amount that is to be transacted")

    @model_validator(mode="before")
    @classmethod
    def populate_category_id(cls, values):
        if isinstance(values, dict):
            if "categoryId" in values and "categoryID" not in values:
                values["categoryID"] = values["categoryId"]
        return values

class ScheduleFilter(BaseModel):
    sessionStatus: Optional[StatusEnum] = None
    transactionType: Optional[TransactionTypeEnum] = None
    dueDateFrom: Optional[str] = None
    dueDateTo: Optional[str] = None
    loanID: Optional[str] = None
    billID: Optional[str] = None
    incomeID: Optional[str] = None
    minAmount: Optional[float] = None
    maxAmount: Optional[float] = None

class UpdateScheduleStatus(BaseModel):
    scheduleID : str = Field(...,description="Schedule ID to be updated ")
    sessionStatus:StatusEnum = Field(...,description="Status Enum ")