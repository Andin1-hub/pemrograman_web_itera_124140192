
"""Pyramid bootstrap environment."""

from alembic import context
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from library_api.models import get_database_url
from library_api.models.meta import Base
from library_api.models.category import Category
from library_api.models.book import Book

config = context.config

setup_logging(config.config_file_name)

settings = get_appsettings(config.config_file_name)

# Menggunakan koneksi PostgreSQL dari file .env
settings["sqlalchemy.url"] = get_database_url()

# Metadata model untuk Alembic
target_metadata = Base.metadata


def run_migrations_offline():
    """Run migrations in offline mode."""
    context.configure(
        url=settings["sqlalchemy.url"],
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in online mode."""
    engine = engine_from_config(
        settings,
        prefix="sqlalchemy.",
        poolclass=None,
    )

    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
