from abc import ABC
from http import HTTPStatus

from exceptions.base import Base_Application_Exception, ErrorType


class Ledger_Account_Exception(Base_Application_Exception, ABC):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.LEDGER_ACCOUNT_ERROR
