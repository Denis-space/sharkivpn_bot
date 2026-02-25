import asyncio
import os
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

from bot.config import settings
from bot.handlers.start import router as start_router
from bot.handlers.buy import router as buy_router
from bot.handlers.support import router as support_router

async def main():
    bot = Bot(token=settings.bot_token, parse_mode="MarkdownV2")
    dp = Dispatcher(storage=MemoryStorage())

    dp.include_routers(start_router, buy_router, support_router)

    # Удаляем старый webhook
    await bot.delete_webhook(drop_pending_updates=True)

    # Webhook настройки
    WEBHOOK_PATH = f"/webhook/{settings.bot_token}"
    WEBHOOK_URL = f"https://{os.getenv('RENDER_EXTERNAL_HOSTNAME')}{WEBHOOK_PATH}"

    await bot.set_webhook(
        url=WEBHOOK_URL,
        drop_pending_updates=True,
        allowed_updates=dp.resolve_used_update_types()
    )

    print(f"Webhook установлен: {WEBHOOK_URL}")

    # Запускаем aiohttp сервер
    app = web.Application()
    webhook_handler = SimpleRequestHandler(dispatcher=dp, bot=bot)
    webhook_handler.register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)

    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", int(os.getenv("PORT", 10000)))
    await site.start()

    print("Сервер запущен, ждём обновлений...")
    await asyncio.Event().wait()  # держим процесс живым

if __name__ == "__main__":
    asyncio.run(main())
