from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from ihe.models.qty import Qty

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Mo(Qty):
    """
    A monetary amount is a quantity expressing the amount of money in some
    currency.

    Currencies are the units in which monetary amounts are denominated in
    different economic regions. While the monetary amount is a single kind
    of quantity (money) the exchange rates between the different units are
    variable. This is the principle difference between physical quantity
    and monetary amounts, and the reason why currency units are not
    physical units.

    Parameters
    ----------
    value
        The magnitude of the monetary amount in terms of the currency unit.
    currency
        The currency unit as defined in ISO 4217.
    """

    class Meta:
        name = "MO"

    value: Decimal | float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    currency: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:[^\t\n\r ]+)$",
        },
    )
