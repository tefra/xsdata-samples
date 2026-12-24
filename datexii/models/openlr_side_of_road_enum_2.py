from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.openlr_side_of_road_enum_1 import OpenlrSideOfRoadEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrSideOfRoadEnum2:
    class Meta:
        name = "_OpenlrSideOfRoadEnum"

    value: OpenlrSideOfRoadEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
