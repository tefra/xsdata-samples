from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class UvpTs(Ts):
    """
    Parameters
    ----------
    probability
        The probability assigned to the value, a decimal number between 0
        (very uncertain) and 1 (certain).
    """

    class Meta:
        name = "UVP_TS"

    probability: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "min_inclusive": 0.0,
            "max_inclusive": 1.0,
        },
    )
