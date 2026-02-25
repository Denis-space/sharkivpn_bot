from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🔥 Купить подписку")],
            [KeyboardButton(text="📖 Инструкция Happ")],
            [KeyboardButton(text="🛟 Поддержка")],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выбери действие...",
    )
