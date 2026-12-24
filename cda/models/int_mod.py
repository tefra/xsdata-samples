from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.qty import Qty

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class Int(Qty):
    """
    Integer numbers (-1,0,1,2, 100, 3398129, etc.) are precise numbers that
    are results of counting and enumerating.

    Integer numbers are discrete, the set of integers is infinite but
    countable. No arbitrary limit is imposed on the range of integer
    numbers. Two NULL flavors are defined for the positive and negative
    infinity.
    """

    class Meta:
        name = "INT"

    value: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
