from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.lane_enum_1 import LaneEnum1
from datexii.models.lane_enum_extension_type import LaneEnumExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class LaneEnum2:
    class Meta:
        name = "_LaneEnum"

    value: LaneEnum1 = field()
    extended_value: LaneEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
