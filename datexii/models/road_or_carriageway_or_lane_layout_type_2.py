from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.road_or_carriageway_or_lane_layout_type_1 import (
    RoadOrCarriagewayOrLaneLayoutType1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class RoadOrCarriagewayOrLaneLayoutType2:
    class Meta:
        name = "_RoadOrCarriagewayOrLaneLayoutType"

    value: RoadOrCarriagewayOrLaneLayoutType1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
