import pytest

from main import apply_fixed, apply_percent, best_discount

pytestmark = pytest.mark.unit


# ---------- apply_percent ----------

def test_apply_percent_typical_discount():
    assert apply_percent(1000.0, 20.0) == pytest.approx(800.0)


def test_apply_percent_zero_percent_keeps_price():
    assert apply_percent(700.0, 0.0) == pytest.approx(700.0)


def test_apply_percent_hundred_percent_is_free():
    assert apply_percent(700.0, 100.0) == pytest.approx(0.0)


def test_apply_percent_fractional_price_and_percent():
    assert apply_percent(99.99, 12.5) == pytest.approx(87.49125)


@pytest.mark.parametrize("bad_percent", [-1.0, 100.1, 150.0])
def test_apply_percent_rejects_percent_outside_range(bad_percent):
    with pytest.raises(ValueError, match="percent must be in"):
        apply_percent(100.0, bad_percent)


@pytest.mark.parametrize("bad_price", [-0.01, -100.0])
def test_apply_percent_rejects_negative_price(bad_price):
    with pytest.raises(ValueError, match="price must be >= 0"):
        apply_percent(bad_price, 10.0)


# ---------- apply_fixed ----------

def test_apply_fixed_typical_discount():
    assert apply_fixed(500.0, 100.0) == pytest.approx(400.0)


def test_apply_fixed_zero_amount_keeps_price():
    assert apply_fixed(500.0, 0.0) == pytest.approx(500.0)


def test_apply_fixed_clamps_to_zero_when_amount_exceeds_price():
    assert apply_fixed(100.0, 300.0) == pytest.approx(0.0)


def test_apply_fixed_accepts_zero_price():
    assert apply_fixed(0.0, 50.0) == pytest.approx(0.0)


@pytest.mark.parametrize("bad_amount", [-0.01, -5.0])
def test_apply_fixed_rejects_negative_amount(bad_amount):
    with pytest.raises(ValueError, match="amount must be >= 0"):
        apply_fixed(100.0, bad_amount)


def test_apply_fixed_rejects_negative_price():
    with pytest.raises(ValueError, match="price must be >= 0"):
        apply_fixed(-10.0, 5.0)


# ---------- best_discount ----------

def test_best_discount_chooses_percent_when_it_is_cheaper():
    # 20% от 1000 = 800, fixed = 100 → 900
    assert best_discount(1000.0, 20.0, 100.0) == pytest.approx(800.0)


def test_best_discount_chooses_fixed_when_it_is_cheaper():
    # 10% от 500 = 450, fixed = 100 → 400
    assert best_discount(500.0, 10.0, 100.0) == pytest.approx(400.0)


def test_best_discount_when_both_are_equal():
    assert best_discount(200.0, 50.0, 100.0) == pytest.approx(100.0)


def test_best_discount_never_returns_negative_price():
    # percent 0 → 100, fixed 300 → 0
    assert best_discount(100.0, 0.0, 300.0) == pytest.approx(0.0)


def test_best_discount_propagates_invalid_percent():
    with pytest.raises(ValueError, match="percent must be in"):
        best_discount(100.0, 150.0, 10.0)


def test_best_discount_propagates_negative_amount():
    with pytest.raises(ValueError, match="amount must be >= 0"):
        best_discount(100.0, 10.0, -5.0)
