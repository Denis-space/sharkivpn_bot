from aiogram import Router, F
from aiogram.types import Message

from bot.config import settings

router = Router(name="support")


@router.message(F.text.lower().contains("поддержка"))
@router.message(F.text.lower().contains("инструкция happ"))
async def help_and_instruction(message: Message):
    if "инструкция" in message.text.lower():
        text = (
            "📖 Как добавить подписку в Happ:

"
            "1. Открой Happ → Настройки → Подписки
"
            "2. Нажми «Добавить подписку»
"
            "3. Вставь ссылку, которую тебе пришлют
"
            "4. Дай название группе
"
            "5. Обнови — сервера появятся"
        )
    else:
        text = (
            "🛟 Поддержка: @sh_stil
"
            f"Канал: {settings.channel_link}"
        )
    await message.answer(text, parse_mode="MarkdownV2")
