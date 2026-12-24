from __future__ import annotations

from dataclasses import dataclass

from aixm.models.radar_system_time_slice_type import RadarSystemTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadarSystemTimeSlice(RadarSystemTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
