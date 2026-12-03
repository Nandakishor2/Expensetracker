from abc import ABC
from http import HTTPStatus

from exceptions.base import Base_Application_Exception, ErrorType


class Financial_Source_Exception(Base_Application_Exception, ABC):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.FINANCIAL_SOURCE_ERROR
