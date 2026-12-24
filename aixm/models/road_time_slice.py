from __future__ import annotations

from dataclasses import dataclass

from aixm.models.road_time_slice_type import RoadTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RoadTimeSlice(RoadTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
