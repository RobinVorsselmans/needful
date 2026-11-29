import pytest

from needful.calc.cost import BreakEven, Cost, break_even, cost_per_use, total_uses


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


# Vanaf hoeveel keer per jaar wint kopen of het alternatief? Vier gevallen, elk met een eigen zin.
WASHING_MACHINE = Cost(once=600, per_use=0.79, per_year=15)
LAUNDROMAT = Cost(per_use=7)


def test_laundromat_versus_washing_machine():
    # de wassalon is goedkoper bij weinig wassen, vanaf 27 keer per jaar wint de wasmachine
    result = break_even(buy=WASHING_MACHINE, alternative=LAUNDROMAT, years=4)
    assert result == BreakEven(cheapest_at_first="alternatief", switch_from=27)


def test_at_the_break_even_point_buying_really_is_cheaper():
    assert WASHING_MACHINE.total(27, 4) < LAUNDROMAT.total(27, 4)
    assert WASHING_MACHINE.total(26, 4) > LAUNDROMAT.total(26, 4)


def test_alternative_that_costs_nothing_per_use_always_stays_cheaper():
    # pitch: hogedrukreiniger tegenover een tuinslang van €25
    result = break_even(buy=Cost(149, 2.20, 8), alternative=Cost(once=25), years=4)
    assert result == BreakEven(cheapest_at_first="alternatief", switch_from=None)


def test_alternative_dearer_upfront_and_per_use_means_buying_is_always_cheaper():
    result = break_even(buy=Cost(once=100), alternative=Cost(once=200, per_use=5), years=4)
    assert result == BreakEven(cheapest_at_first="kopen", switch_from=None)


def test_alternative_dearer_upfront_but_cheaper_per_use():
    # het geval dat ontbrak: vroeger "het alternatief blijft goedkoper", terwijl kopen eerst
    # €545 goedkoper is. Kopen wint tot 275 keer per jaar, vanaf 276 keer het alternatief.
    buy, alternative = Cost(once=149, per_use=0.9), Cost(once=700, per_use=0.4)
    result = break_even(buy=buy, alternative=alternative, years=4)
    assert result == BreakEven(cheapest_at_first="kopen", switch_from=276)
    assert buy.total(275, 4) < alternative.total(275, 4)
    assert alternative.total(276, 4) < buy.total(276, 4)


def test_switch_at_the_first_use_means_cheapest_from_the_start():
    # kopen is maar €1 duurder vooraf en €1 goedkoper per keer: al vanaf 1 keer per jaar
    result = break_even(buy=Cost(once=101), alternative=Cost(once=100, per_use=1), years=4)
    assert result == BreakEven(cheapest_at_first="kopen", switch_from=None)


@pytest.mark.parametrize(
    ("buy", "alternative"),
    [
        (WASHING_MACHINE, LAUNDROMAT),
        (Cost(once=149, per_use=0.9), Cost(once=700, per_use=0.4)),
        (Cost(149, 2.20, 8), Cost(once=25)),
        (Cost(once=100), Cost(once=200, per_use=5)),
        (Cost(once=300, per_year=10), Cost(per_use=3, per_year=40)),
    ],
)
def test_break_even_agrees_with_the_totals(buy, alternative):
    # wat break_even zegt, klopt voor elk aantal keer per jaar met de totalen zelf
    result = break_even(buy=buy, alternative=alternative, years=4)
    for uses_per_year in range(1, 400):
        before = result.switch_from is None or uses_per_year < result.switch_from
        expected = result.cheapest_at_first if before else other(result.cheapest_at_first)
        buy_total, alt_total = buy.total(uses_per_year, 4), alternative.total(uses_per_year, 4)
        if buy_total != alt_total:
            assert expected == ("kopen" if buy_total < alt_total else "alternatief")


def other(side):
    return "alternatief" if side == "kopen" else "kopen"


def test_break_even_needs_at_least_one_year():
    with pytest.raises(ValueError):
        break_even(buy=WASHING_MACHINE, alternative=LAUNDROMAT, years=0)


def test_break_even_arguments_must_be_named():
    # buy en alternative zijn allebei een Cost: omwisselen mag niet ongemerkt kunnen
    with pytest.raises(TypeError):
        break_even(WASHING_MACHINE, LAUNDROMAT, 4)
