
import os
from dotenv import load_dotenv
from sqlalchemy import engine_from_config
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker
import zope.sqlalchemy
from .category import Category
from .book import Book

load_dotenv()

def get_database_url():
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", ""),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME", "library_api_db"),
    )
    return url.render_as_string(hide_password=False)


def get_engine(settings, prefix="sqlalchemy."):
    return engine_from_config(settings, prefix)


def get_session_factory(engine):
    factory = sessionmaker()
    factory.configure(bind=engine)
    return factory


def get_tm_session(session_factory, transaction_manager):
    dbsession = session_factory()
    zope.sqlalchemy.register(
        dbsession,
        transaction_manager=transaction_manager
    )
    return dbsession


def includeme(config):
    settings = config.get_settings()
    settings["sqlalchemy.url"] = get_database_url()

    settings["tm.manager_hook"] = "pyramid_tm.explicit_manager"

    config.include("pyramid_tm")
    config.include("pyramid_retry")

    engine = get_engine(settings)
    session_factory = get_session_factory(engine)

    config.registry["dbsession_factory"] = session_factory

    config.add_request_method(
        lambda request: get_tm_session(
            session_factory,
            request.tm
        ),
        "dbsession",
        reify=True,
    )
