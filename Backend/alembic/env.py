import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy.engine import Connection

from connections.base import Base
from connections.postgres import close_database, engine
from core.settings import settings
import modules.accounts.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.applications.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.credit_cards.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.expenditure.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.financial_sources.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.gmail_transaction.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.investments.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.loans.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.recievables.model  # noqa: F401 - ensures models are registered in Base.metadata
import modules.transactions.model  # noqa: F401 - ensures models are registered in Base.metadata

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Set database URL for offline mode if provided
if settings.DATABASE_URL:
    config.set_main_option("sqlalchemy.url", settings.DATABASE_URL.replace("%", "%%"))

# Model metadata for autogenerate support
target_metadata = Base.metadata


def include_object(object, name, type_, reflected, compare_to):
    """
    Filter to prevent Alembic from dropping existing tables (e.g. n8n tables)
    that are in the database but not defined in this application's models.
    """
    if type_ == "table" and reflected and compare_to is None:
        return False
    return True


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
        include_object=include_object,
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        compare_type=True,
        include_object=include_object,
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Run migrations in 'online' mode using the application's engine."""
    try:
        async with engine.connect() as connection:
            await connection.run_sync(do_run_migrations)
    finally:
        await close_database()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
