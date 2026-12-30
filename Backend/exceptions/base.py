from abc import ABC, abstractmethod
from enum import Enum
from http import HTTPStatus
from typing import Any


class ErrorType(Enum):
    DATABASE_ERROR = "DATABASE_ERROR"
    BUSINESS_ERROR = "BUSINESS_ERROR"
    APPLICATION_ERROR = "APPLICATION_ERROR"

    # Database Connection Error
    DB_CONNECTION_ERROR = "DB_CONNECTION_ERROR"

    DB_OPERATIONAL_ERROR = "DB_OPERATIONAL_ERROR"
    DB_INTERFACE_ERROR = "DB_INTERFACE_ERROR"
    DB_DISCONNECTION_ERROR = "DB_DISCONNECTION_ERROR"
    DB_INVALIDATE_POOL_ERROR = "DB_INVALIDATE_POOL_ERROR"
    DB_TIMEOUT_ERROR = "DB_TIMEOUT_ERROR"
    DB_API_ERROR = "DB_DBAPI_ERROR"
    DB_INTERNAL_ERROR = "DB_INTERNAL_ERROR"
    DB_PROGRAMMING_ERROR = "DB_PROGRAMMING_ERROR"
    DB_INTEGRITY_ERROR = "DB_INTEGRITY_ERROR"
    DB_DATA_ERROR = "DB_DATA_ERROR"

    DATA_NOT_FOUND_ERROR = "DATA_NOT_FOUND_ERROR"
    ACCOUNT_ERROR = "ACCOUNT_ERROR"
    CREDIT_CARD_ERROR = "CREDIT_CARD_ERROR"
    LOAN_ERROR = "LOAN_ERROR"
    INVESTMENT_ERROR = "INVESTMENT_ERROR"
    LEDGER_ACCOUNT_ERROR = "LEDGER_ACCOUNT_ERROR"
    COUNTER_PARTY_ERROR = "COUNTER_PARTY_ERROR"
    JOURNAL_ENTRY_ERROR = "JOURNAL_ENTRY_ERROR"
    POSTING_ERROR = "POSTING_ERROR"
    GMAIL_TRANSACTION_ERROR = "GMAIL_TRANSACTION_ERROR"
    RAW_TRANSACTION_ERROR = "RAW_TRANSACTION_ERROR"


    #=============================
    # Qwen Processing error
    #=============================
    OLLAMA_QWEN_PROCESSING_ERROR = "OLLAMA_QWEN_PROCESSING_ERROR"
    OLLAMA_SERVICE_NOT_AVAILABLE_ERROR = "OLLAMA_SERVICE_NOT_AVAILABLE_ERROR"
    OLLAMA_RESPONSE_ERROR = "OLLAMA_RESPONSE_ERROR"
    
    #=============================
    # Pub/Sub Processing Error
    #=============================
    PUB_SUB_PROCESSING_ERROR = "PUB_SUB_PROCESSING_ERROR"
    PUB_SUB_SERVICE_NOT_AVAILABLE_ERROR = "PUB_SUB_SERVICE_NOT_AVAILABLE_ERROR"
    PUB_SUB_RESPONSE_ERROR = "PUB_SUB_RESPONSE_ERROR"
    HISTORY_ID_EXPIRED = "HISTORY_ID_EXPIRED"
    GMAIL_SERVICE_ERROR = "GMAIL_SERVICE_ERROR"
    LOAD_LAST_HISTORY_ID_ERROR = "LOAD_LAST_HISTORY_ID_ERROR"
    STATE_PATH_NOT_FOUND_ERROR = "STATE_PATH_NOT_FOUND_ERROR"
    SAVE_LAST_HISTORY_ID_ERROR = "SAVE_LAST_HISTORY_ID_ERROR"
    GMAIL_HISTORY_FETCH_ERROR = "GMAIL_HISTORY_FETCH_ERROR"
    GMAIL_MESSAGE_FETCH_ERROR = "GMAIL_MESSAGE_FETCH_ERROR"
    GMAIL_RATE_LIMIT_ERROR = "GMAIL_RATE_LIMIT_ERROR"
    GMAIL_PAYLOAD_PARSE_ERROR = "GMAIL_PAYLOAD_PARSE_ERROR"
    PUB_SUB_DISPATCH_ERROR = "PUB_SUB_DISPATCH_ERROR"
    OIDC_VERIFICATION_ERROR = "OIDC_VERIFICATION_ERROR"
    AUTHORIZATION_ERROR = "AUTHORIZATION_ERROR"
    INVALID_OIDC_TOKEN_ERROR = "INVALID_OIDC_TOKEN_ERROR"


    #=============================
    # Posting Error
    #=============================
    NETSUM_NOT_ZERO = "NETSUM_NOT_ZERO"
    

class Base_Application_Exception(Exception, ABC):
    def __init__(self, *, details: dict[str, Any], fe_message: str, be_message: str = ""):
        super().__init__(fe_message)
        self.details = details
        self.fe_message = fe_message
        self.be_message = be_message
        self.status_code = self.get_status_code()
        self.error_type = self.get_error_type()

    @classmethod
    @abstractmethod
    def get_status_code(cls) -> HTTPStatus:
        pass

    @classmethod
    @abstractmethod
    def get_error_type(cls) -> "ErrorType":
        pass
