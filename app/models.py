from dataclasses import dataclass


@dataclass(frozen=True)
class Application:
    name: str
    occupation: str
    costume: str
    cocktails: str
    playlist: str
    socials: str
    telegram_id: int | None = None
    username: str | None = None

    @property
    def telegram_contact(self) -> str:
        if self.username:
            return f"@{self.username}"
        if self.telegram_id is not None:
            return str(self.telegram_id)
        return "неизвестно"
