import logging

from aiogram import Bot

from app.models import Application
from app.texts import ADMIN_APPLICATION_TEMPLATE

logger = logging.getLogger(__name__)


def format_application(application: Application) -> str:
    return ADMIN_APPLICATION_TEMPLATE.format(
        name=application.name,
        occupation=application.occupation,
        costume=application.costume,
        cocktails=application.cocktails,
        playlist=application.playlist,
        socials=application.socials,
        telegram=application.telegram_contact,
    )


async def submit_application(
    bot: Bot,
    admin_chat_id: int | str | None,
    application: Application,
) -> None:
    """Log the application and optionally forward it to the admin chat."""
    logger.info(
        "Новая заявка: имя=%s, о себе=%s, костюм=%s, коктейли/настойки=%s, "
        "плейлист=%s, соцсети=%s, telegram_id=%s, username=%s",
        application.name,
        application.occupation,
        application.costume,
        application.cocktails,
        application.playlist,
        application.socials,
        application.telegram_id,
        application.username,
    )

    if admin_chat_id is None:
        return

    try:
        await bot.send_message(
            chat_id=admin_chat_id,
            text=format_application(application),
        )
    except Exception:
        logger.exception("Не удалось отправить заявку администратору")
