from aiogram import Router

from app.handlers import application, commands, fallback


def build_router() -> Router:
    """Build the root router.

    Order matters: commands and the apply button are checked first, then the
    FSM steps, and the catch-all fallback must remain last.
    """
    router = Router(name="root")
    router.include_router(commands.router)
    router.include_router(application.router)
    router.include_router(fallback.router)
    return router
