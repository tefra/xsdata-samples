from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.qty import Qty

__NAMESPACE__ = "urn:hl7-org:sdtc"


@dataclass(kw_only=True)
class IntPos(Qty):
    """
    Positive integer numbers.
    """

    class Meta:
        name = "INT_POS"

    value: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 1,
        },
    )
