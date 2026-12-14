from abc import ABC
from http import HTTPStatus

from exceptions.Base import Base_Application_Exception, ErrorType


class Ollama_Qwen_Exception(Base_Application_Exception, ABC):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.OLLAMA_QWEN_PROCESSING_ERROR

class Ollama_Connection_Exception(Ollama_Qwen_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.SERVICE_UNAVAILABLE

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.OLLAMA_SERVICE_NOT_AVAILABLE_ERROR

class Ollama_Response_Exception(Ollama_Qwen_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.BAD_REQUEST

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.OLLAMA_RESPONSE_ERROR