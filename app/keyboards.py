from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

from app.texts import APPLY_BUTTON


def main_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=APPLY_BUTTON)]],
        resize_keyboard=True,
        input_field_placeholder="Нажмите кнопку ниже",
    )
