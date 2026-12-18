from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
main_buttons = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='/menu')]
    ],
    resize_keyboard=True
)
menu_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text='О нас', callback_data='about'),]
            ]
)