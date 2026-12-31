from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class OriginDestinationInformationTpaExtensionsGroupAlternateTime:
    """
    Attributes:
        plus_minus: Maximum time difference between actual and desired
            time.
        plus: Maximum number of hours after desired time.
        minus: Maximum number of hours before desired time.
    """

    class Meta:
        global_type = False

    plus_minus: int | None = field(
        default=None,
        metadata={
            "name": "PlusMinus",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 9,
        },
    )
    plus: int | None = field(
        default=None,
        metadata={
            "name": "Plus",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 9,
        },
    )
    minus: int | None = field(
        default=None,
        metadata={
            "name": "Minus",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_inclusive": 72,
        },
    )
