import asyncio
import logging
from handlers import command, echo, fsm_add_book
from config import bot, dp
from database import db
from aiogram.types import BotCommand

async def on_startup():
    await db.init_db()
    await bot.send_message(chat_id=6913908235, text='Бот включен!')
dp.include_router(router=command.router_commands)
dp.include_router(router=fsm_add_book.router_fsm)


dp.include_router(router=echo.router_echo)

dp.startup.register(on_startup)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    asyncio.run(dp.start_polling(bot))