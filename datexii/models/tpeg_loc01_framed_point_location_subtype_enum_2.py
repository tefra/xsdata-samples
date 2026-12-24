from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.tpeg_loc01_framed_point_location_subtype_enum_1 import (
    TpegLoc01FramedPointLocationSubtypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegLoc01FramedPointLocationSubtypeEnum2:
    class Meta:
        name = "_TpegLoc01FramedPointLocationSubtypeEnum"

    value: TpegLoc01FramedPointLocationSubtypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
