from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext

from bot.config import settings
from bot.keyboards.inline import tariff_menu, payment_menu
from bot.states.payment import PaymentFlow
from bot.utils.format import bold, code, section
from bot.services.notify_admin import notify_new_payment

router = Router(name="buy")


@router.message(F.text.lower().contains("купить"))
async def show_tariffs(message: Message):
    await message.answer(
        f"{section('Выбери тариф')}",
        reply_markup=tariff_menu(),
        parse_mode="MarkdownV2"
    )


@router.callback_query(F.data.in_({"lite", "star", "sexual", "nz"}))
async def show_tariff_details(callback: CallbackQuery, state: FSMContext):
    key = callback.data
    tariffs = {
        "lite":   ("LITE",   50,  "1 неделя"),
        "star":   ("STAR",   200, "1 месяц"),
        "sexual": ("Sexual", 500, "3 месяца"),
        "nz":     ("NZ",     1000,"навсегда"),
    }
    name, price, dur = tariffs[key]

    text = (
        f"{section('Тариф')}"
        f"• {bold(name)}
"
        f"• {bold(str(price))} ₽
"
        f"• {bold(dur)}

"
        "Выбери способ оплаты ↓"
    )

    await callback.message.edit_text(
        text,
        reply_markup=payment_menu(key),
        parse_mode="MarkdownV2"
    )
    await state.update_data(tariff_key=key, tariff_name=name, price=price, duration=dur)
    await callback.answer()


@router.callback_query(F.data.startswith("pay:"))
async def show_payment_info(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    _, method, tariff_key = callback.data.split(":", 2)

    name = data.get("tariff_name", "?")
    price = data.get("price", 0)

    if method == "card":
        req = code(settings.card_number)
        title = "Оплата картой"
    elif method == "sbp":
        req = code(settings.phone_sbp)
        title = "Оплата по СБП"
    else:
        req = code(settings.crypto_wallet)
        title = "Оплата криптой"

    text = (
        f"{section(title)}
"
        f"Реквизиты: {req}
"
        f"Сумма:     {bold(str(price))} ₽

"
        "После перевода нажми «Я оплатил»"
    )

    await callback.message.edit_text(
        text,
        reply_markup=payment_menu(tariff_key),
        parse_mode="MarkdownV2"
    )
    await callback.answer()


@router.callback_query(F.data.startswith("paid:"))
async def handle_paid(callback: CallbackQuery, state: FSMContext, bot: Bot):
    _, tariff_key = callback.data.split(":", 1)
    data = await state.get_data()

    await notify_new_payment(
        bot=bot,
        user_id=callback.from_user.id,
        username=callback.from_user.username,
        tariff_name=data.get("tariff_name", tariff_key),
        price=data.get("price", 0),
        duration=data.get("duration", "?"),
    )

    await callback.message.edit_text(
        "✅ Заявка принята!

"
        "Ожидай ссылку в личке от @sh_stil (обычно 5–15 минут)",
        parse_mode="MarkdownV2"
    )
    await callback.answer("Спасибо!", show_alert=True)
    await state.clear()


@router.callback_query(F.data == "back_to_tariffs")
async def back(callback: CallbackQuery, state: FSMContext):
    await callback.message.edit_text(
        f"{section('Выбери тариф')}",
        reply_markup=tariff_menu(),
        parse_mode="MarkdownV2"
    )
    await state.clear()
    await callback.answer()
