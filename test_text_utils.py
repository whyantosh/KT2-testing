import sqlite3

import pytest

from text_utils import save_text, string_length


@pytest.fixture
def db():
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("CREATE TABLE notes (text TEXT NOT NULL)")
        yield connection
    finally:
        connection.close()


def test_empty_string():
    assert string_length("") == 0


def test_multiline_string():
    assert string_length("аб\nвг") == 5


def test_spaces_only():
    assert string_length("   ") == 3


def test_save_text(tmp_path):
    filename = tmp_path / "note.txt"
    text = "Привет\nВторая строка"
    save_text(text, filename)
    assert filename.read_text(encoding="utf-8") == text


def test_insert_note(db):
    db.execute("INSERT INTO notes VALUES (?)", ("Привет",))
    db.commit()

    assert db.execute("SELECT text FROM notes").fetchall() == [("Привет",)]


def test_database_starts_empty(db):
    assert db.execute("SELECT COUNT(*) FROM notes").fetchone()[0] == 0