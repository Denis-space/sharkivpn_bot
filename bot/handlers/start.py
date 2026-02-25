from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message

from bot.keyboards.reply import get_main_menu
from bot.utils.format import escape

router = Router(name="start")


@router.message(CommandStart())
async def cmd_start(message: Message):
    name = escape(message.from_user.first_name or "друг")
    text = (
        f"Привет, {name}! 👋

"
        "Это Sharkivpn — свежие сервера для Happ
"
        "Выбирай тариф и получай доступ 🔥"
    )
    await message.answer(text, reply_markup=get_main_menu(), parse_mode="MarkdownV2")
