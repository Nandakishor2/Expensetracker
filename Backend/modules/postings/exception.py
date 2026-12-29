from abc import ABC
from http import HTTPStatus

from exceptions.base import Base_Application_Exception, ErrorType


class Posting_Exception(Base_Application_Exception, ABC):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.POSTING_ERROR

class Netsum_Not_Zero(Posting_Exception):

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.BAD_REQUEST
    
    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.POSTING_ERROR