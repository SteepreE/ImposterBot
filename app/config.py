import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"


@dataclass(frozen=True)
class Settings:
    bot_token: str = field(repr=False)
    admin_chat_id: int | str | None = None


def _parse_admin_chat_id(raw: str) -> int | str | None:
    raw = raw.strip()
    if not raw:
        return None
    try:
        return int(raw)
    except ValueError:
        return raw


def load_settings() -> Settings:
    """Load settings from the project .env file and the process environment."""
    load_dotenv(ENV_FILE)

    bot_token = os.getenv("BOT_TOKEN", "").strip()
    if not bot_token:
        raise RuntimeError(
            "BOT_TOKEN не задан. Скопируйте .env.example в .env "
            "и укажите токен от @BotFather."
        )

    return Settings(
        bot_token=bot_token,
        admin_chat_id=_parse_admin_chat_id(os.getenv("ADMIN_CHAT_ID", "")),
    )
