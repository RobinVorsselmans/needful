import pytest

from needful.calc.cost import Cost, cost_per_use, total_uses


def test_pitch_example():
    assert cost_per_use(149, 3, 4) == 12.42


def test_single_use():
    assert cost_per_use(60, 1, 1) == 60.0


def test_invalid_price():
    with pytest.raises(ValueError):
        cost_per_use(0, 3, 4)


def test_invalid_uses():
    with pytest.raises(ValueError):
        cost_per_use(149, 0, 4)


def test_total_uses_pitch_example():
    assert total_uses(3, 4) == 12


PITCH = Cost(once=149, per_use=2.20, per_year=8)


def test_total_pitch_example():
    assert PITCH.total(3, 4) == 207.40


def test_extra_pitch_example():
    assert PITCH.extra(3, 4) == 58.40


def test_total_of_a_one_time_purchase_is_the_price():
    assert Cost(once=149).total(3, 4) == 149


def test_nothing_costs_nothing():
    assert Cost().total(3, 4) == 0


def test_subscription_is_not_rounded_per_use():
    # €50 per jaar over 4 jaar is €200, ook als je het per keer zou afronden (€200,04)
    assert Cost(per_year=50).total(7, 4) == 200
