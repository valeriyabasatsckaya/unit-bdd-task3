import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from main import best_discount

pytestmark = pytest.mark.bdd

scenarios("../features/discount.feature")


@given(parsers.parse("цена товара {price:g} рублей"), target_fixture="price")
def given_price(price):
    return price


@given(parsers.parse("процент скидки {percent:g}"), target_fixture="percent")
def given_percent(percent):
    return percent


@given(parsers.parse("фиксированная скидка {amount:g} рублей"), target_fixture="amount")
def given_amount(amount):
    return amount


@when("я выбираю лучшую скидку", target_fixture="outcome")
def choose_best(price, percent, amount):
    try:
        return "ok", best_discount(price, percent, amount)
    except ValueError as exc:
        return "error", str(exc)


@then(parsers.parse("итоговая цена равна {expected:g} рублей"))
def check_price(outcome, expected):
    assert outcome[0] == "ok", f"ожидали цену, получили ошибку: {outcome[1]}"
    assert outcome[1] == pytest.approx(expected)


@then(parsers.parse("возникает ошибка {message}"))
def check_error(outcome, message):
    assert outcome[0] == "error", f"ожидали ошибку, получили цену: {outcome[1]}"
    assert outcome[1] == message
