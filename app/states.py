from aiogram.fsm.state import State, StatesGroup


class ApplicationForm(StatesGroup):
    name = State()
    occupation = State()
    costume = State()
    cocktails = State()
    playlist = State()
    socials = State()
