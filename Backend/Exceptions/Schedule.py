from Exceptions.Base import ExpenseTrackerException
from Models.Schedules import Schedule
class DuplicateScheduleException(ExpenseTrackerException):
    status_code = 409
    schedule :Schedule
    def __init__(self,schedule : Schedule):
        self.schedule = schedule
        self.message = f"Schedule already exists : {self.schedule.scheduleID}"
        super().__init__(self.message)
    