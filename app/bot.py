from aiogram import Router, F
from aiogram.types import Message

from app.parser import parse_query
from app.services.analytics import execute_query

router = Router()


@router.message(F.text)
async def handler(message: Message):

    try:
        query = parse_query(message.text)

        result = await execute_query(query)

        await message.answer(str(result))

    except Exception as e:
        print("Ошибка:", e)
        await message.answer("Ошибка обработки запроса")

