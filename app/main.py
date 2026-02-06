import asyncio
from aiogram import Bot, Dispatcher

from app.bot import router
from app.config import settings


async def main():

    print("Бот запускается...")

    bot = Bot(token=settings.bot_token)

    dp = Dispatcher()
    dp.include_router(router)

    print("Бот запущен!")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

