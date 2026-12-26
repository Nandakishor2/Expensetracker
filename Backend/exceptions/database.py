from abc import ABC
from http import HTTPStatus

from exceptions.base import Base_Application_Exception, ErrorType


# ============================================================
# Base Database Exception
# ============================================================


class Database_Exception(Base_Application_Exception, ABC):
    """
    Base exception for all database-related failures.

    Child exceptions define specific database error types and status codes.
    """

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DATABASE_ERROR


# ============================================================
# Database Connection Exceptions
# ============================================================


class Connection_Exception(Database_Exception, ABC):
    """
    Base exception for database connection-related failures.
    """

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.SERVICE_UNAVAILABLE

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_CONNECTION_ERROR


class Operational_Exception(Connection_Exception):
    """Represents an operational database failure (sqlalchemy.exc.OperationalError)."""

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_OPERATIONAL_ERROR


class Interface_Exception(Connection_Exception):
    """Represents a database driver interface failure (sqlalchemy.exc.InterfaceError)."""

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_INTERFACE_ERROR


class Disconnection_Exception(Connection_Exception):
    """Represents a disconnected database connection (sqlalchemy.exc.DisconnectionError)."""

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_DISCONNECTION_ERROR


class InvalidatePool_Exception(Connection_Exception):
    """Represents a severe database failure requiring pool invalidation (sqlalchemy.exc.InvalidatePoolError)."""

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_INVALIDATE_POOL_ERROR


class Timeout_Exception(Connection_Exception):
    """Represents a database connection pool timeout (sqlalchemy.exc.TimeoutError)."""

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_TIMEOUT_ERROR


class DBAPI_Exception(Connection_Exception):
    """Represents a connection-related DBAPI error (sqlalchemy.exc.DBAPIError)."""

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_API_ERROR


# ============================================================
# Other Database Exceptions
# ============================================================


class Internal_Exception(Database_Exception):
    """Represents an internal database or driver failure (sqlalchemy.exc.InternalError)."""

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_INTERNAL_ERROR


class Programming_Exception(Database_Exception):
    """Represents a database programming or query error (sqlalchemy.exc.ProgrammingError)."""

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.INTERNAL_SERVER_ERROR

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_PROGRAMMING_ERROR


class Integrity_Exception(Database_Exception):
    """Represents a database integrity constraint violation (sqlalchemy.exc.IntegrityError)."""

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.CONFLICT

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_INTEGRITY_ERROR


class Data_Exception(Database_Exception):
    """Represents invalid or inappropriate data supplied to a DB operation (sqlalchemy.exc.DataError)."""

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.BAD_REQUEST

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DB_DATA_ERROR


class NOT_FOUND_EXCEPTION(Data_Exception):
    """Represents data not found database exception."""

    @classmethod
    def get_status_code(cls) -> HTTPStatus:
        return HTTPStatus.NOT_FOUND

    @classmethod
    def get_error_type(cls) -> ErrorType:
        return ErrorType.DATA_NOT_FOUND_ERROR
