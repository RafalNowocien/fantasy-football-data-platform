from sqlalchemy.orm import DeclarativeBase
import sqlite3
from src.fantasy_football.config import DATABASE_PATH, SCHEMA_FILE

class Base(DeclarativeBase):
    pass


def initialize_database():
    connection = sqlite3.connect(DATABASE_PATH)

    try:
        connection.execute("PRAGMA foreign_keys = ON")

        schema = SCHEMA_FILE.read_text(encoding="utf-8")

        connection.executescript(schema)

        connection.commit()

    finally:
        connection.close()
