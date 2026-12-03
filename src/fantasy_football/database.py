from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy import create_engine, event
import sqlite3
from src.fantasy_football.config import DATABASE_PATH, SCHEMA_FILE

# Database engine configuration
DATABASE_URL = f"sqlite:///{DATABASE_PATH.as_posix()}"

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}
)

# Enable SQLite foreign key enforcement
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    dbapi_connection.execute("PRAGMA foreign_keys = ON")

# Session factory configuration
SessionLocal = sessionmaker(
    autoflush=False, 
    autocommit=False,
    bind=engine
)

class Base(DeclarativeBase):
    # Base class for SQLAlchemy ORM models

    pass

def initialize_database():
    # Database schema initialization

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        connection.execute("PRAGMA foreign_keys = ON")

        schema = SCHEMA_FILE.read_text(encoding="utf-8")

        connection.executescript(schema)

        connection.commit()

    finally:
        connection.close()
