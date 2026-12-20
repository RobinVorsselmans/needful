import pytest

from needful.calc.advice import Alternative, best, decide
from needful.calc.cost import Cost

# De voorbeeldalternatieven uit de pitch
LIBRARY = Alternative("Gereedschapsbib", "lenen", 1.2, Cost())
NEIGHBOUR = Alternative("Buren", "lenen", 0.6, Cost())
RENTAL = Alternative("Verhuur", "huren", 2.1, Cost(per_use=25))
SECOND_HAND = Alternative("Tweedehands", "tweedehands", 10, Cost(once=60))
PITCH = [LIBRARY, NEIGHBOUR, RENTAL, SECOND_HAND]

NEW = Cost(once=149)
# 12 keer = 3 keer per jaar, 4 jaar
TWELVE = {"uses_per_year": 3, "years": 4}


def advise(need, alternatives, buy=NEW, uses_per_year=3, years=4, score=62):
    return decide(
        need,
        buy=buy,
        uses_per_year=uses_per_year,
        years=years,
        alternatives=alternatives,
        score=score,
    )


def test_pitch_example_says_lend_from_the_neighbour():
    advice = advise("handig", PITCH)
    assert advice.outcome == "lenen"
    assert advice.headline == "Lenen is de slimste keuze."
    assert "Buren" in advice.reason
    assert advice.savings == 149


def test_impulse_buy_means_leave_it_even_if_lending_is_free():
    advice = advise("impuls", PITCH)
    assert advice.outcome == "laten"
    assert advice.headline == "Laat het even liggen."
    assert [c.rule for c in advice.checks] == ["impuls"]


def test_lending_exactly_at_the_limit_still_counts():
    lend = Alternative("Gereedschapsbib", "lenen", 2.0, Cost())
    assert advise("handig", [lend]).outcome == "lenen"


def test_lending_just_past_the_limit_does_not_count():
    lend = Alternative("Gereedschapsbib", "lenen", 2.1, Cost())
    assert advise("handig", [lend]).outcome != "lenen"


def test_lending_that_costs_something_is_not_free():
    lend = Alternative("Uitleendienst", "lenen", 1.0, Cost(per_year=10))
    assert advise("handig", [lend]).outcome != "lenen"


def test_using_it_often_means_lending_is_not_advised():
    # 5 keer per jaar, 5 jaar = 25 keer
    assert advise("handig", [NEIGHBOUR], uses_per_year=5, years=5).outcome != "lenen"


def test_rent_when_renting_is_cheaper_than_buying():
    advice = advise("concreet", [RENTAL, SECOND_HAND], uses_per_year=1, years=3)
    assert advice.outcome == "huren"
    assert advice.savings == 74


def test_buy_second_hand_when_renting_is_too_expensive():
    advice = advise("concreet", [RENTAL, SECOND_HAND])
    assert advice.outcome == "kopen & doorverkopen"
    assert advice.savings == 89


def test_nothing_fits_means_buy_consciously():
    advice = advise("kapot", [], uses_per_year=10, years=4)
    assert advice.outcome == "bewust kopen"
    assert "62/100" in advice.reason
    assert [c.rule for c in advice.checks] == [
        "impuls",
        "lenen",
        "huren",
        "tweedehands",
        "bewust kopen",
    ]


def test_reasons_read_as_proper_sentences():
    # De reden staat letterlijk op het adviesscherm: geen aan elkaar geplakte woorden
    impulse = advise("impuls", PITCH).reason
    second_hand = advise("concreet", [RENTAL, SECOND_HAND]).reason
    assert "nodig. Wacht" in impulse
    assert "€60 en je kunt" in second_hand
    assert "  " not in impulse + second_hand


# Wat kopen écht kost: de aankoop plus de extra kosten. Het advies rekent daarmee, net als de
# vergelijking eronder. Wasmachine €600 + €0,79 per keer + €15 per jaar, wassalon €7 per keer.
WASHING_MACHINE = Cost(once=600, per_use=0.79, per_year=15)
LAUNDROMAT = Alternative("Wassalon", "huren", 1.0, Cost(per_use=7))


@pytest.mark.parametrize("uses_per_year", [22, 23, 24, 25, 26])
def test_rent_when_buying_with_its_extra_costs_is_dearer(uses_per_year):
    # vroeger vergeleek het advies met de kale €600 en zei het hier "bewust kopen"
    advice = advise("concreet", [LAUNDROMAT], buy=WASHING_MACHINE, uses_per_year=uses_per_year)
    assert advice.outcome == "huren"


def test_buy_from_the_point_where_buying_with_extra_costs_is_cheaper():
    advice = advise("concreet", [LAUNDROMAT], buy=WASHING_MACHINE, uses_per_year=27)
    assert advice.outcome == "bewust kopen"


def test_rent_reason_and_savings_use_the_total_cost_of_buying():
    # 25 keer per jaar, 4 jaar: kopen €739, wassalon €700
    advice = advise("concreet", [LAUNDROMAT], buy=WASHING_MACHINE, uses_per_year=25)
    assert advice.savings == 39
    assert "€700" in advice.reason
    assert "€739" in advice.reason


def test_subscription_is_not_rounded_per_use():
    subscription = Alternative("Abonnement", "huren", 1.0, Cost(per_year=50))
    advice = advise("concreet", [subscription], buy=Cost(once=300), uses_per_year=7)
    assert "€200,04" not in advice.reason
    assert "€200" in advice.reason


def test_savings_include_the_extra_costs_you_avoid():
    # Pitch: €149 + €2,20 per keer + €8 per jaar → niet kopen spaart €207,40, niet €149
    pitch = Cost(once=149, per_use=2.20, per_year=8)
    assert advise("handig", PITCH, buy=pitch).savings == 207.40
    assert advise("impuls", PITCH, buy=pitch).savings == 207.40


def test_second_hand_is_compared_with_the_total_cost_of_buying():
    # tweedehands heeft dezelfde extra kosten: €100 + €58,40 = €158,40 tegenover €207,40 nieuw
    pitch = Cost(once=149, per_use=2.20, per_year=8)
    second = Alternative(
        "Tweedehands", "tweedehands", 1.0, Cost(once=100, per_use=2.20, per_year=8)
    )
    advice = advise("concreet", [second], buy=pitch)
    assert advice.outcome == "kopen & doorverkopen"
    assert advice.savings == 49


def test_best_picks_cheapest():
    assert best(PITCH, "lenen", **TWELVE) == NEIGHBOUR


def test_best_return_none_when_nothing_of_that_kind_exists():
    assert best([RENTAL], "lenen", **TWELVE) is None
