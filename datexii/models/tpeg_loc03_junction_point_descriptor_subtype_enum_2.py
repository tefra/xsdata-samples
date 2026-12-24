from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.tpeg_loc03_junction_point_descriptor_subtype_enum_1 import (
    TpegLoc03JunctionPointDescriptorSubtypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegLoc03JunctionPointDescriptorSubtypeEnum2:
    class Meta:
        name = "_TpegLoc03JunctionPointDescriptorSubtypeEnum"

    value: TpegLoc03JunctionPointDescriptorSubtypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
