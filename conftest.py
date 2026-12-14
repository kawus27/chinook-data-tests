import sqlite3
import pytest

DB_PATH = "data/Chinook_Sqlite.sqlite"

@pytest.fixture
def db():
    connection = sqlite3.connect(DB_PATH)
    yield connection
    connection.close()