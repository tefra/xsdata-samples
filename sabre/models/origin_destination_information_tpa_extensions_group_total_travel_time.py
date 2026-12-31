from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class OriginDestinationInformationTpaExtensionsGroupTotalTravelTime:
    class Meta:
        global_type = False

    min: int | None = field(
        default=None,
        metadata={
            "name": "Min",
            "type": "Attribute",
        },
    )
    max: int | None = field(
        default=None,
        metadata={
            "name": "Max",
            "type": "Attribute",
        },
    )
