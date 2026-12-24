from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.route_segment_time_slice import RouteSegmentTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteSegmentTimeSlicePropertyType:
    route_segment_time_slice: RouteSegmentTimeSlice = field(
        metadata={
            "name": "RouteSegmentTimeSlice",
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
