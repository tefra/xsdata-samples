from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.tpeg_loc01_simple_point_location_subtype_enum_1 import (
    TpegLoc01SimplePointLocationSubtypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegLoc01SimplePointLocationSubtypeEnum2:
    class Meta:
        name = "_TpegLoc01SimplePointLocationSubtypeEnum"

    value: TpegLoc01SimplePointLocationSubtypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
