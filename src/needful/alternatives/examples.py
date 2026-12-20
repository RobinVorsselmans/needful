"""vaste voorbeeldalternatieven voor vraag 3, tot het echte opzoeken (sprint 3) e r is"""

from needful.calc.advice import Alternative
from needful.calc.cost import Cost

EXAMPLE_ALTERNATIVES: list[Alternative] = [
    Alternative("Gereedschapsbib", "lenen", 1.2, Cost()),
    Alternative("Buren", "lenen", 0.6, Cost()),
    Alternative("Brico Hub", "huren", 2.1, Cost(per_use=25)),
    Alternative("Tweedehands", "tweedehands", 10.0, Cost(once=60)),
]
