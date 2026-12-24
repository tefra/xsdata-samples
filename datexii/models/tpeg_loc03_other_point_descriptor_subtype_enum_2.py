from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.tpeg_loc03_other_point_descriptor_subtype_enum_1 import (
    TpegLoc03OtherPointDescriptorSubtypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class TpegLoc03OtherPointDescriptorSubtypeEnum2:
    class Meta:
        name = "_TpegLoc03OtherPointDescriptorSubtypeEnum"

    value: TpegLoc03OtherPointDescriptorSubtypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
