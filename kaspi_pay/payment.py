"""Kaspi Pay (симуляция): комиссия, валидация және әмиян логикасы."""
from decimal import Decimal, ROUND_HALF_UP

COMMISSION_RATE = Decimal("0.02")   # 2% комиссия
MIN_AMOUNT = Decimal("100")         # ₸
MAX_AMOUNT = Decimal("5000000")     # ₸
CENT = Decimal("0.01")


class InsufficientFundsError(Exception):
    """Баланста қаражат жеткіліксіз."""


def validate_amount(amount):
    if isinstance(amount, bool) or not isinstance(amount, (int, float, Decimal)):
        raise TypeError("Сумма сан болуы керек")
    value = Decimal(str(amount)).quantize(CENT, rounding=ROUND_HALF_UP)
    if value < MIN_AMOUNT:
        raise ValueError(f"Минималды сумма: {MIN_AMOUNT} ₸")
    if value > MAX_AMOUNT:
        raise ValueError(f"Максималды сумма: {MAX_AMOUNT} ₸")
    return value


def calculate_commission(amount):
    value = validate_amount(amount)
    return (value * COMMISSION_RATE).quantize(CENT, rounding=ROUND_HALF_UP)


def total_with_commission(amount):
    value = validate_amount(amount)
    return value + calculate_commission(value)


def format_kzt(amount):
    value = Decimal(str(amount)).quantize(CENT, rounding=ROUND_HALF_UP)
    return f"{value:,.2f} ₸".replace(",", " ")


class Wallet:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = Decimal(str(balance)).quantize(CENT, rounding=ROUND_HALF_UP)

    def top_up(self, amount):
        self.balance += validate_amount(amount)
        return self.balance

    def pay(self, amount):
        total = total_with_commission(amount)
        if total > self.balance:
            raise InsufficientFundsError(
                f"Қаражат жеткіліксіз: қажет {format_kzt(total)}, "
                f"баланста {format_kzt(self.balance)}"
            )
        self.balance -= total
        return self.balance
