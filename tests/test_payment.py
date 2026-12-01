from decimal import Decimal

import pytest

from kaspi_pay.payment import (
    MAX_AMOUNT,
    MIN_AMOUNT,
    InsufficientFundsError,
    Wallet,
    calculate_commission,
    format_kzt,
    total_with_commission,
    validate_amount,
)


def test_validate_amount_returns_decimal():
    assert validate_amount(1000) == Decimal("1000.00")


def test_validate_amount_rejects_below_min():
    with pytest.raises(ValueError):
        validate_amount(MIN_AMOUNT - 1)


def test_validate_amount_rejects_above_max():
    with pytest.raises(ValueError):
        validate_amount(MAX_AMOUNT + 1)


def test_validate_amount_rejects_string():
    with pytest.raises(TypeError):
        validate_amount("1000")


def test_validate_amount_rejects_bool():
    with pytest.raises(TypeError):
        validate_amount(True)


@pytest.mark.parametrize(
    "amount, expected",
    [
        (1000, Decimal("20.00")),
        (100, Decimal("2.00")),
        (1234.5, Decimal("24.69")),
        (125.25, Decimal("2.51")),  # ROUND_HALF_UP
    ],
)
def test_calculate_commission(amount, expected):
    assert calculate_commission(amount) == expected


def test_total_with_commission():
    # Әдейі қате: комиссиясыз сумма. Pipeline қызыл болуын көрсету үшін.
    assert total_with_commission(1000) == Decimal("1000.00")


def test_format_kzt():
    assert format_kzt(1234567.5) == "1 234 567.50 ₸"


def test_wallet_top_up():
    wallet = Wallet("Айжан")
    assert wallet.top_up(5000) == Decimal("5000.00")


def test_wallet_pay_success():
    wallet = Wallet("Айжан", balance=1020)
    assert wallet.pay(1000) == Decimal("0.00")


def test_wallet_pay_insufficient_funds():
    wallet = Wallet("Айжан", balance=1000)
    with pytest.raises(InsufficientFundsError):
        wallet.pay(1000)
