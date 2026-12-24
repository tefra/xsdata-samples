from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.road_time_slice import RoadTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RoadTimeSlicePropertyType:
    road_time_slice: RoadTimeSlice = field(
        metadata={
            "name": "RoadTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
