from abc import ABC
from http import HTTPStatus

from exceptions.base import Base_Application_Exception, ErrorType


class Raw_Transaction_Exception(Base_Application_Exception, ABC):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.RAW_TRANSACTION_ERROR
