import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from bot.config import settings
from bot.handlers.start import router as start_router
from bot.handlers.buy import router as buy_router
from bot.handlers.support import router as support_router


async def main():
    bot = Bot(token=settings.bot_token, parse_mode="MarkdownV2")
    dp = Dispatcher(storage=MemoryStorage())

    dp.include_routers(
        start_router,
        buy_router,
        support_router,
    )

    print("Бот запущен...")
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())


if __name__ == "__main__":
    asyncio.run(main())
