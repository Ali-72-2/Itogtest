import aiosqlite
from database import queries

path_db = "database/book.db"

async def init_db():
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(queries.table_book)
        await conn.execute(queries.table_book_details)
        await conn.commit()

        cursor = await conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
        tables = await cursor.fetchall()
        print("Таблицы в базе:", tables)
    print('База данных подключена!')


async def add_product_db(name, autor, genre, book_id):
    async with aiosqlite.connect(path_db) as conn:
        await conn.execute(
            queries.insert_book,
            (name, autor, book_id)
        )
        await conn.execute(
            queries.insert_details,
            (genre, book_id)
        )
        await conn.commit()


async def get_books_db():
    async with aiosqlite.connect(path_db) as conn:
        cursor = await conn.execute(queries.get_books)
        books = await cursor.fetchall()

    return books