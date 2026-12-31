from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class OriginDestinationInformationTpaExtensionsGroupDateFlexibility:
    """
    Attributes:
        nbr_of_days: Number of alternate dates before and after
            requested travel date.
        plus: Number of alternate dates before requested travel date.
        minus: Number of alternate dates after requested travel date.
        validate_value: Flag telling if dates within the specified range
            should be processed in the validate path.
    """

    class Meta:
        global_type = False

    nbr_of_days: int | None = field(
        default=None,
        metadata={
            "name": "NbrOfDays",
            "type": "Attribute",
        },
    )
    plus: int | None = field(
        default=None,
        metadata={
            "name": "Plus",
            "type": "Attribute",
        },
    )
    minus: int | None = field(
        default=None,
        metadata={
            "name": "Minus",
            "type": "Attribute",
        },
    )
    validate_value: bool | None = field(
        default=None,
        metadata={
            "name": "Validate",
            "type": "Attribute",
        },
    )
