from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.config import Settings
from app.keyboards import main_keyboard
from app.models import Application
from app.services.applications import submit_application
from app.states import ApplicationForm
from app.texts import (
    COCKTAILS_ERROR,
    COCKTAILS_QUESTION,
    COSTUME_ERROR,
    COSTUME_QUESTION,
    NAME_ERROR,
    OCCUPATION_ERROR,
    OCCUPATION_QUESTION,
    PLAYLIST_ERROR,
    PLAYLIST_QUESTION,
    SOCIALS_ERROR,
    SOCIALS_QUESTION,
    THANKS_MESSAGE,
)

router = Router(name="application")


@router.message(ApplicationForm.name)
async def process_name(message: Message, state: FSMContext) -> None:
    name = (message.text or "").strip()
    if not name:
        await message.answer(NAME_ERROR)
        return

    await state.update_data(name=name)
    await state.set_state(ApplicationForm.occupation)
    await message.answer(OCCUPATION_QUESTION)


@router.message(ApplicationForm.occupation)
async def process_occupation(message: Message, state: FSMContext) -> None:
    occupation = (message.text or "").strip()
    if not occupation:
        await message.answer(OCCUPATION_ERROR)
        return

    await state.update_data(occupation=occupation)
    await state.set_state(ApplicationForm.costume)
    await message.answer(COSTUME_QUESTION)


@router.message(ApplicationForm.costume)
async def process_costume(message: Message, state: FSMContext) -> None:
    costume = (message.text or "").strip()
    if not costume:
        await message.answer(COSTUME_ERROR)
        return

    await state.update_data(costume=costume)
    await state.set_state(ApplicationForm.cocktails)
    await message.answer(COCKTAILS_QUESTION)


@router.message(ApplicationForm.cocktails)
async def process_cocktails(message: Message, state: FSMContext) -> None:
    cocktails = (message.text or "").strip()
    if not cocktails:
        await message.answer(COCKTAILS_ERROR)
        return

    await state.update_data(cocktails=cocktails)
    await state.set_state(ApplicationForm.playlist)
    await message.answer(PLAYLIST_QUESTION)


@router.message(ApplicationForm.playlist)
async def process_playlist(message: Message, state: FSMContext) -> None:
    playlist = (message.text or "").strip()
    if not playlist:
        await message.answer(PLAYLIST_ERROR)
        return

    await state.update_data(playlist=playlist)
    await state.set_state(ApplicationForm.socials)
    await message.answer(SOCIALS_QUESTION)


@router.message(ApplicationForm.socials)
async def process_socials(
    message: Message,
    state: FSMContext,
    settings: Settings,
) -> None:
    socials = (message.text or "").strip()
    if not socials:
        await message.answer(SOCIALS_ERROR)
        return

    data = await state.get_data()
    await state.clear()

    user = message.from_user
    application = Application(
        name=data["name"],
        occupation=data["occupation"],
        costume=data["costume"],
        cocktails=data["cocktails"],
        playlist=data["playlist"],
        socials=socials,
        telegram_id=user.id if user else None,
        username=user.username if user else None,
    )

    await message.answer(THANKS_MESSAGE, reply_markup=main_keyboard())
    await submit_application(message.bot, settings.admin_chat_id, application)
