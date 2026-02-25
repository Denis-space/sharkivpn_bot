from aiogram import Bot

from bot.config import settings
from bot.utils.format import bold, section


async def notify_new_payment(
    bot: Bot,
    user_id: int,
    username: str | None,
    tariff_name: str,
    price: int,
    duration: str,
):
    mention = f"@{username}" if username else f"ID {user_id}"
    text = (
        f"🔔 {section('Новая заявка')}"
        f"Пользователь: {bold(mention)}
"
        f"Тариф:       {bold(tariff_name)}
"
        f"Цена:        {bold(str(price))} ₽
"
        f"Период:      {bold(duration)}

"
        f"Проверьте и выдайте доступ"
    )
    try:
        await bot.send_message(
            settings.admin_id,
            text,
            parse_mode="MarkdownV2",
            disable_notification=False
        )
    except Exception as e:
        print(f"Ошибка отправки админу: {e}")
