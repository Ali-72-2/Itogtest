from aiogram import Router, F
from aiogram.types import Message, FSInputFile, CallbackQuery
from aiogram.filters import Command
from config import bot
from handlers import buttons
from database import db 

router_commands = Router()

@router_commands.message(Command('start'))
async def start_handler(message: Message):
    await message.answer('Привет. Что хотел ?', reply_markup=buttons.main_buttons)


@router_commands.message(F.text == 'привет')
async def hello_handler(message: Message):
    await message.answer(f'Привет. Твой телеграм ID - {message.from_user.id}')


@router_commands.message(Command('mem'))
async def mem_handler(message: Message):
    photo = FSInputFile('media/image.png')
    await message.answer_photo(photo=photo, caption='описание')

    await bot.send_message(chat_id=995712956, text='Кто-то нажал на /mem')

@router_commands.message(Command('books'))
async def get_books(message: Message):
    books = await db.get_books_db()

    if not books:
        await message.answer("Каталог книг пока пуст!")
        return

    for name, autor, genre, book_id in books:
        await message.answer(
            f"Название — {name}\n"
            f"Автор — {autor}\n"
            f"Жанр — {genre}\n"
            f"ID книги — {book_id}"
        )