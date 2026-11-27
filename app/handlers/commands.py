from aiogram import F, Router
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, ReplyKeyboardRemove

from app.keyboards import main_keyboard
from app.states import ApplicationForm
from app.texts import APPLY_BUTTON, NAME_QUESTION, START_MESSAGE

router = Router(name="commands")


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(START_MESSAGE, reply_markup=main_keyboard())


@router.message(F.text == APPLY_BUTTON)
async def start_application(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(ApplicationForm.name)
    await message.answer(NAME_QUESTION, reply_markup=ReplyKeyboardRemove())
