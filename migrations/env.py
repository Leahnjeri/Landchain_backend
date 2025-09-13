from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from sqlalchemy.ext.asyncio import AsyncEngine
from alembic import context
import asyncio
from configparser import ConfigParser, ExtendedInterpolation
from app.db.session import Base
from app.models.user import User
from app.models.land import Land
from app.models.transfer import TransferRequest

# Import your Base (all models are registered here)
from app.db.session import Base

# Alembic Config object
config = context.config
config._interpolation = None

# Interpret config file for Python logging.
fileConfig(config.config_file_name)

# Set target metadata for autogenerate
target_metadata = Base.metadata


# --- Run migrations offline (SQL string mode) ---
def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


# --- Run migrations online (Async mode) ---
def do_run_migrations(connection):
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()


async def run_migrations_online():
    connectable = AsyncEngine(
        engine_from_config(
            config.get_section(config.config_ini_section),
            prefix="sqlalchemy.",
            poolclass=pool.NullPool,
            future=True,
        )
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


if context.is_offline_mode():
    run_migrations_offline()
else:
    asyncio.run(run_migrations_online())
