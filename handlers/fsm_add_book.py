from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from database import db

router_fsm = Router()

class AddBook(StatesGroup):
    name = State()
    autor = State()
    description = State()
    genre = State()
    book_id = State()


@router_fsm.message(Command("add_book"))
async def start_fsm(message: Message, state: FSMContext):
    await message.answer("Введите название товара:")
    await state.set_state(AddBook.name)


@router_fsm.message(AddBook.name)
async def add_name(message: Message, state: FSMContext):
    await state.update_data(name=message.text)
    await message.answer("Введите автора произведения:")
    await state.set_state(AddBook.autor)


@router_fsm.message(AddBook.autor)
async def add_description(message: Message, state: FSMContext):
    await state.update_data(autor=message.text)
    await message.answer("Отправьте жанр товара")
    await state.set_state(AddBook.genre)


@router_fsm.message(AddBook.genre)
async def add_product_id(message: Message, state: FSMContext):
    await state.update_data(genre=message.text)
    await message.answer("Отправьте ID книги")
    await state.set_state(AddBook.book_id)


@router_fsm.message(AddBook.book_id)
async def add_product_id(message: Message, state: FSMContext):
    if not message.text or not message.text.isdigit():
        await message.answer("Введите только цифры! Попробуйте ещё раз:")
        return

    await state.update_data(book_id=int(message.text))
    data = await state.get_data()

    await message.answer(
    f"Название — {data['name']}\n"
    f"Автор — {data['autor']}\n"
    f"Категория — {data['genre']}\n"
    f"ID книги — {data['book_id']}"
)

    await db.add_product_db(name=data['name'], autor=data['autor'], genre=data['genre'], book_id=data['book_id'])

    await state.clear()