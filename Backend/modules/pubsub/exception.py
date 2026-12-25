from abc import ABC
from http import HTTPStatus

from exceptions.base import Base_Application_Exception, ErrorType


class Pub_Sub_Exception(Base_Application_Exception, ABC):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.PUB_SUB_PROCESSING_ERROR


class OIDC_Verification_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.UNAUTHORIZED

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.OIDC_VERIFICATION_ERROR


class Authorization_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.NOT_FOUND

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.AUTHORIZATION_ERROR

class Invalid_OIDC_Token_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.NETWORK_AUTHENTICATION_REQUIRED

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.INVALID_OIDC_TOKEN_ERROR



# ========================================================

class Start_History_ID_Expired(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.EXPECTATION_FAILED

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.HISTORY_ID_EXPIRED


class Gmail_Service_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.SERVICE_UNAVAILABLE

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.GMAIL_SERVICE_ERROR


class Load_Last_History_ID_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.NOT_FOUND

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.LOAD_LAST_HISTORY_ID_ERROR


class State_Path_Doesnot_Exists_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.NOT_FOUND

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.STATE_PATH_NOT_FOUND_ERROR


class Save_Last_History_ID_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.SAVE_LAST_HISTORY_ID_ERROR


class Gmail_History_Fetch_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.BAD_GATEWAY

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.GMAIL_HISTORY_FETCH_ERROR


class Gmail_Message_Fetch_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.BAD_GATEWAY

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.GMAIL_MESSAGE_FETCH_ERROR


class Gmail_Rate_Limit_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.TOO_MANY_REQUESTS

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.GMAIL_RATE_LIMIT_ERROR


class Gmail_Payload_Parse_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.UNPROCESSABLE_ENTITY

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.GMAIL_PAYLOAD_PARSE_ERROR


class Pub_Sub_Dispatch_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.SERVICE_UNAVAILABLE

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.PUB_SUB_DISPATCH_ERROR


class Pub_Sub_Service_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.SERVICE_UNAVAILABLE

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.PUB_SUB_SERVICE_NOT_AVAILABLE_ERROR


class Pub_Sub_Response_Exception(Pub_Sub_Exception):
    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.BAD_REQUEST

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.PUB_SUB_RESPONSE_ERROR
