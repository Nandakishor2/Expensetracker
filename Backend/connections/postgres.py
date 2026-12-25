import asyncio
from collections.abc import AsyncGenerator, Coroutine
from contextlib import asynccontextmanager
import logging
import os
import ssl
import threading
import time
from typing import Any, TypeVar

import certifi

# Ensure aiohttp/Cloud SQL Connector can locate CA certificates on macOS Python installs
# where Install Certificates.command has not been run.
if not os.environ.get("SSL_CERT_FILE") and not ssl.create_default_context().get_ca_certs():
    os.environ["SSL_CERT_FILE"] = certifi.where()

from google.cloud.sql.connector import Connector, IPTypes, create_async_connector

from sqlalchemy import text
from sqlalchemy.exc import (
    DBAPIError,
    DataError,
    DisconnectionError,
    IntegrityError,
    InterfaceError,
    InternalError,
    InvalidatePoolError,
    OperationalError,
    ProgrammingError,
    SQLAlchemyError,
    TimeoutError as SQLAlchemyTimeoutError,
)
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from core.settings import settings
from exceptions.base import Base_Application_Exception
from exceptions.database import (
    DBAPI_Exception,
    Data_Exception,
    Database_Exception,
    Disconnection_Exception,
    Integrity_Exception,
    Interface_Exception,
    Internal_Exception,
    InvalidatePool_Exception,
    Operational_Exception,
    Programming_Exception,
    Timeout_Exception,
)


logger = logging.getLogger(__name__)


# ---------------------------------------------------------
# Cloud SQL Connector
# ---------------------------------------------------------

_connector: Connector | None = None


async def get_connector() -> Connector:
    """
    Get or create a Cloud SQL Connector instance bound to the running event loop.
    Prevents ConnectorLoopError when uvicorn reloads or switches event loops.
    """
    global _connector
    current_loop = asyncio.get_running_loop()
    if _connector is None or getattr(_connector, "_loop", None) != current_loop:
        if _connector is not None:
            try:
                await _connector.close_async()
            except Exception:
                pass
        _connector = await create_async_connector(
            refresh_strategy="LAZY",
        )
    return _connector


async def get_cloud_sql_connection():
    """
    Create a PostgreSQL connection through Cloud SQL Connector.
    SQLAlchemy will manage the connection pool.
    """
    connector = await get_connector()
    return await connector.connect_async(
        settings.CLOUD_SQL_INSTANCE_CONNECTION_NAME,
        "asyncpg",
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        db=settings.DB_NAME,
        ip_type=IPTypes.PUBLIC,
    )


# ---------------------------------------------------------
# SQLAlchemy Engine
# ---------------------------------------------------------

def _resolve_database_url() -> str | None:
    """Normalize DATABASE_URL for asyncpg when provided."""
    if not settings.DATABASE_URL:
        return None
    url = settings.DATABASE_URL.strip()
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+asyncpg://", 1)
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+asyncpg://", 1)
    return url


def _build_engine():
    """Create the SQLAlchemy AsyncEngine using DATABASE_URL or Cloud SQL Connector."""
    db_url = _resolve_database_url()
    common_kwargs = {
        "echo": bool(settings.DB_LOGS),
        "pool_pre_ping": True,
        "pool_size": settings.DB_POOL_SIZE,
        "max_overflow": settings.DB_MAX_OVERFLOW,
        "pool_timeout": settings.DB_POOL_TIMEOUT,
        "pool_recycle": settings.DB_POOL_RECYCLE,
    }
    if db_url:
        return create_async_engine(db_url, **common_kwargs)
    return create_async_engine(
        "postgresql+asyncpg://",
        async_creator=get_cloud_sql_connection,
        **common_kwargs,
    )


engine = _build_engine()


# ---------------------------------------------------------
# Session Factory
# ---------------------------------------------------------

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False,
)


# ---------------------------------------------------------
# Exception Details
# ---------------------------------------------------------

def _extract_db_details(exc: SQLAlchemyError) -> dict[str, Any]:
    """Extract safe diagnostic information from a SQLAlchemy exception."""

    details = {
        "exception_type": type(exc).__name__,
    }

    if getattr(exc, "statement", None):
        details["statement"] = str(exc.statement)

    if getattr(exc, "params", None):
        details["params"] = str(exc.params)

    if getattr(exc, "orig", None):
        details["original_error"] = str(exc.orig)

    if hasattr(exc, "connection_invalidated"):
        details["connection_invalidated"] = bool(
            exc.connection_invalidated
        )

    return details


# ---------------------------------------------------------
# Exception Translation
# ---------------------------------------------------------

def translate_db_exception(
    exc: SQLAlchemyError,
) -> Database_Exception:
    """Translate a SQLAlchemy exception into an application exception."""

    if isinstance(exc, OperationalError):
        return Operational_Exception(
            details=_extract_db_details(exc),
            fe_message="Database service is temporarily unavailable.",
            be_message=str(exc),
        )

    if isinstance(exc, InterfaceError):
        return Interface_Exception(
            details=_extract_db_details(exc),
            fe_message="Unable to communicate with the database.",
            be_message=str(exc),
        )

    if isinstance(exc, DisconnectionError):
        return Disconnection_Exception(
            details=_extract_db_details(exc),
            fe_message="Database connection was lost.",
            be_message=str(exc),
        )

    if isinstance(exc, InvalidatePoolError):
        return InvalidatePool_Exception(
            details=_extract_db_details(exc),
            fe_message="Database connection pool was invalidated.",
            be_message=str(exc),
        )

    if isinstance(exc, SQLAlchemyTimeoutError):
        return Timeout_Exception(
            details=_extract_db_details(exc),
            fe_message="Database operation timed out.",
            be_message=str(exc),
        )

    if isinstance(exc, IntegrityError):
        return Integrity_Exception(
            details=_extract_db_details(exc),
            fe_message="A database integrity constraint was violated.",
            be_message=str(exc),
        )

    if isinstance(exc, DataError):
        return Data_Exception(
            details=_extract_db_details(exc),
            fe_message="Invalid data supplied for database operation.",
            be_message=str(exc),
        )

    if isinstance(exc, ProgrammingError):
        return Programming_Exception(
            details=_extract_db_details(exc),
            fe_message="A database programming error occurred.",
            be_message=str(exc),
        )

    if isinstance(exc, InternalError):
        if getattr(exc, "connection_invalidated", False):
            return DBAPI_Exception(
                details=_extract_db_details(exc),
                fe_message="Database connection was lost.",
                be_message=str(exc),
            )

        return Internal_Exception(
            details=_extract_db_details(exc),
            fe_message="An internal database error occurred.",
            be_message=str(exc),
        )

    if isinstance(exc, DBAPIError):
        if exc.connection_invalidated:
            return DBAPI_Exception(
                details=_extract_db_details(exc),
                fe_message="Database connection was lost.",
                be_message=str(exc),
            )

    return Database_Exception(
        details=_extract_db_details(exc),
        fe_message="A database error occurred.",
        be_message=str(exc),
    )


# ---------------------------------------------------------
# FastAPI DB Dependency
# ---------------------------------------------------------

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Provide a request-scoped database session."""

    async with AsyncSessionLocal() as session:
        try:
            yield session

        except SQLAlchemyError as exc:
            await session.rollback()
            raise translate_db_exception(exc) from exc

        except Base_Application_Exception:
            await session.rollback()
            raise

        except Exception:
            await session.rollback()
            raise

        finally:
            await session.close()


# ---------------------------------------------------------
# Database Health Check
# ---------------------------------------------------------

async def ping_database() -> None:
    """Verifies connectivity to the database and logs status clearly."""
    target_db = settings.DB_NAME or "PostgreSQL"
    via = "DATABASE_URL" if settings.DATABASE_URL else "Cloud SQL Connector"
    logger.info("🔍 Pinging database '%s' via %s...", target_db, via)
    start_time = time.perf_counter()

    try:
        async with engine.connect() as connection:
            result = await connection.execute(text("SELECT 1"))
            result.scalar()

        duration_ms = (time.perf_counter() - start_time) * 1000
        logger.info(
            "✅ [DB Health Check] Successfully connected to '%s' via %s (Response time: %.2f ms)",
            target_db,
            via,
            duration_ms,
        )

    except SQLAlchemyError as exc:
        logger.error("❌ [DB Health Check] Database ping failed: %s", exc)
        raise RuntimeError("Failed to start the database") from exc

    except Exception as exc:
        logger.error("❌ [DB Health Check] Unexpected error during database ping: %s", exc)
        raise RuntimeError("Failed to start the database") from exc


async def close_database() -> None:
    """Closes the database engine and the Cloud SQL connector."""
    global _connector
    try:
        await engine.dispose()
    except Exception:
        pass

    if _connector is not None:
        try:
            await _connector.close_async()
        except Exception:
            pass
        _connector = None


# ---------------------------------------------------------
# Non-FastAPI DB Context
# ---------------------------------------------------------

@asynccontextmanager
async def get_db_context() -> AsyncGenerator[AsyncSession, None]:
    """Provide a database session for non-FastAPI contexts."""

    async with AsyncSessionLocal() as session:
        try:
            yield session

        except SQLAlchemyError as exc:
            await session.rollback()
            raise translate_db_exception(exc) from exc

        except Base_Application_Exception:
            await session.rollback()
            raise

        except Exception:
            await session.rollback()
            raise

        finally:
            await session.close()

StandaloneAsyncSessionLocal = get_db_context


# ---------------------------------------------------------
# Background Worker DB Loop (Pub/Sub & Celery, asyncpg only)
# ---------------------------------------------------------

_T = TypeVar("_T")
_worker_lock = threading.Lock()
_worker_loop: asyncio.AbstractEventLoop | None = None
_worker_thread: threading.Thread | None = None
_worker_connector: Connector | None = None
_worker_engine = None
_WorkerSessionLocal: async_sessionmaker[AsyncSession] | None = None


def _ensure_worker_loop() -> asyncio.AbstractEventLoop:
    """Lazily start a dedicated daemon asyncio event loop for worker threads."""
    global _worker_loop, _worker_thread
    with _worker_lock:
        if _worker_loop is None or _worker_loop.is_closed():
            loop = asyncio.new_event_loop()
            ready = threading.Event()

            def _run() -> None:
                asyncio.set_event_loop(loop)
                ready.set()
                loop.run_forever()

            thread = threading.Thread(
                target=_run, name="cloudsql-worker-loop", daemon=True
            )
            thread.start()
            ready.wait()
            _worker_loop = loop
            _worker_thread = thread
        return _worker_loop


async def _get_worker_cloud_sql_connection():
    """Create a Cloud SQL asyncpg connection bound to the dedicated worker loop."""
    global _worker_connector
    if _worker_connector is None:
        _worker_connector = await create_async_connector(refresh_strategy="LAZY")
    return await _worker_connector.connect_async(
        settings.CLOUD_SQL_INSTANCE_CONNECTION_NAME,
        "asyncpg",
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        db=settings.DB_NAME,
        ip_type=IPTypes.PUBLIC,
    )


def _get_worker_session_factory() -> async_sessionmaker[AsyncSession]:
    """Lazily create the worker AsyncEngine and session factory."""
    global _worker_engine, _WorkerSessionLocal
    if _WorkerSessionLocal is None:
        _worker_engine = create_async_engine(
            "postgresql+asyncpg://",
            echo=bool(settings.DB_LOGS),
            async_creator=_get_worker_cloud_sql_connection,
            pool_pre_ping=True,
            pool_size=settings.DB_POOL_SIZE,
            max_overflow=settings.DB_MAX_OVERFLOW,
            pool_timeout=settings.DB_POOL_TIMEOUT,
            pool_recycle=settings.DB_POOL_RECYCLE,
        )
        _WorkerSessionLocal = async_sessionmaker(
            bind=_worker_engine,
            class_=AsyncSession,
            autoflush=False,
            expire_on_commit=False,
        )
    return _WorkerSessionLocal


@asynccontextmanager
async def get_worker_db_context() -> AsyncGenerator[AsyncSession, None]:
    """Provide a database session bound to the dedicated worker event loop."""
    session_factory = _get_worker_session_factory()
    async with session_factory() as session:
        try:
            yield session
        except SQLAlchemyError as exc:
            await session.rollback()
            raise translate_db_exception(exc) from exc
        except Base_Application_Exception:
            await session.rollback()
            raise
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()


def run_in_worker_loop(coro: Coroutine[Any, Any, _T]) -> _T:
    """Execute an async DB coroutine on the dedicated worker loop from any sync thread."""
    loop = _ensure_worker_loop()
    future = asyncio.run_coroutine_threadsafe(coro, loop)
    return future.result()


async def _shutdown_worker_resources() -> None:
    global _worker_connector, _worker_engine, _WorkerSessionLocal
    if _worker_engine is not None:
        try:
            await _worker_engine.dispose()
        except Exception:
            pass
        _worker_engine = None
        _WorkerSessionLocal = None

    if _worker_connector is not None:
        try:
            await _worker_connector.close_async()
        except Exception:
            pass
        _worker_connector = None


def close_worker_database() -> None:
    """Cleanly dispose worker DB engine, Cloud SQL connector, and worker loop."""
    global _worker_loop, _worker_thread
    with _worker_lock:
        loop = _worker_loop
        thread = _worker_thread
        if loop is not None and not loop.is_closed():
            try:
                future = asyncio.run_coroutine_threadsafe(
                    _shutdown_worker_resources(), loop
                )
                future.result(timeout=5)
            except Exception:
                pass
            loop.call_soon_threadsafe(loop.stop)
            if thread is not None and thread.is_alive():
                thread.join(timeout=5)
            try:
                loop.close()
            except Exception:
                pass
        _worker_loop = None
        _worker_thread = None