from aiogram.types import InlineKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder


def tariff_menu() -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="LITE   •  50 ₽  •  1 неделя", callback_data="lite")
    builder.button(text="STAR   • 200 ₽  •  1 месяц",  callback_data="star")
    builder.button(text="Sexual • 500 ₽  •  3 месяца", callback_data="sexual")
    builder.button(text="NZ     •1000 ₽  •  навсегда", callback_data="nz")
    builder.adjust(1)
    return builder.as_markup()


def payment_menu(tariff_key: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="💳 Картой",    callback_data=f"pay:card:{tariff_key}")
    builder.button(text="📱 СБП",       callback_data=f"pay:sbp:{tariff_key}")
    builder.button(text="₿ Крипта",     callback_data=f"pay:crypto:{tariff_key}")
    builder.button(text="✅ Я оплатил",  callback_data=f"paid:{tariff_key}")
    builder.button(text="← Назад",      callback_data="back_to_tariffs")
    builder.adjust(1)
    return builder.as_markup()
