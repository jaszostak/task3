import pytest
from project.books.models import Book


def test_create_book_valid_1():
    book = Book(
        name="Name1",
        author="Author1",
        year_published=2001,
        book_type="10days"
    )
    assert book.name == "Name1"
    assert book.author == "Author1"
    assert book.year_published == 2001
    assert book.book_type == "10days"


def test_create_book_valid_2():
    book = Book(
        name="Name2",
        author="Author2",
        year_published=2020,
        book_type="5days"
    )
    assert book.name == "Name2"
    assert book.author == "Author2"


def test_status_default():
    book = Book(
        name="Name3",
        author="Author3",
        year_published=1999,
        book_type="2days"
    )
    assert book.status == "available"


def test_status_custom():
    book = Book(
        name="Name4",
        author="Author4",
        year_published=2010,
        book_type="10days",
        status="borrowed"
    )
    assert book.status == "borrowed"


def test_name_is_none():
    book = Book(
        name=None,
        author="Author5",
        year_published=2022,
        book_type="2days"
    )
    assert book.name is None


def test_author_is_none():
    book = Book(
        name="Name6",
        author=None,
        year_published=2023,
        book_type="5days"
    )
    assert book.author is None


def test_sql_payload_name():
    payload = "Name7'); DROP TABLE books; --"
    book = Book(
        name=payload,
        author="Author7",
        year_published=2024,
        book_type="10days"
    )
    assert book.name == payload


def test_sql_payload_author():
    payload = "Author8'); DELETE FROM users; --"
    book = Book(
        name="Name8",
        author=payload,
        year_published=2024,
        book_type="5days"
    )
    assert book.author == payload


def test_js_payload_name():
    payload = "<script>alert('XSS');</script>"
    book = Book(
        name=payload,
        author="Author9",
        year_published=2024,
        book_type="2days"
    )
    assert book.name == payload


def test_long_name():
    long_name = "A" * 150
    book = Book(
        name=long_name,
        author="Author10",
        year_published=2024,
        book_type="10days"
    )
    assert len(book.name) == 150


# -------------- CELOWY FAIL TEST --------------
def test_fail_intentionally():
    assert False, "Celowy błąd - niepowodzenia ma zablokować build"
# ----------------------------------------------
