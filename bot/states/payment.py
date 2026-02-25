from aiogram.fsm.state import State, StatesGroup


class PaymentFlow(StatesGroup):
    choosing_tariff = State()
    choosing_method = State()
