table_book = """
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    autor TEXT,
    book_id INTEGER NOT NULL
)
"""

table_book_details = """
CREATE TABLE IF NOT EXISTS book_details (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    genre TEXT,
    book_id INTEGER NOT NULL
)
"""

insert_book = """
INSERT INTO books (name, autor, book_id)
VALUES (?, ?, ?)
"""

insert_details = """
INSERT INTO book_details (genre, book_id)
VALUES (?, ?)
"""

get_books = """
SELECT books.name, books.autor, book_details.genre, books.book_id
FROM books
INNER JOIN book_details ON books.book_id = book_details.book_id
"""