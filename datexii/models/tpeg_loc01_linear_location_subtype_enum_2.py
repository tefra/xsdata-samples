from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.tpeg_loc01_linear_location_subtype_enum_1 import (
    TpegLoc01LinearLocationSubtypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegLoc01LinearLocationSubtypeEnum2:
    class Meta:
        name = "_TpegLoc01LinearLocationSubtypeEnum"

    value: TpegLoc01LinearLocationSubtypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
