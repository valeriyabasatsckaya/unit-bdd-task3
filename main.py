def _validate_price(price: float) -> None:
    if price < 0:
        raise ValueError("price must be >= 0")


def _validate_percent(percent: float) -> None:
    if percent < 0 or percent > 100:
        raise ValueError("percent must be in [0, 100]")


def _validate_amount(amount: float) -> None:
    if amount < 0:
        raise ValueError("amount must be >= 0")


def apply_percent(price: float, percent: float) -> float:
    _validate_price(price)
    _validate_percent(percent)
    return price * (1.0 - percent / 100.0)


def apply_fixed(price: float, amount: float) -> float:
    _validate_price(price)
    _validate_amount(amount)
    return max(0.0, price - amount)


def best_discount(price: float, percent: float, amount: float) -> float:
    """Вернуть минимальную итоговую цену из двух способов; цена не ниже 0."""
    return min(apply_percent(price, percent), apply_fixed(price, amount))
