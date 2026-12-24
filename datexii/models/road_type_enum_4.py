from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.road_type_enum_2 import RoadTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class RoadTypeEnum4:
    class Meta:
        name = "_RoadTypeEnum"

    value: RoadTypeEnum2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
