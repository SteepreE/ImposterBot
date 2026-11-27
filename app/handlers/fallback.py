from aiogram import Router
from aiogram.types import Message

from app.keyboards import main_keyboard
from app.texts import FALLBACK_MESSAGE

router = Router(name="fallback")


@router.message()
async def fallback(message: Message) -> None:
    await message.answer(FALLBACK_MESSAGE, reply_markup=main_keyboard())
