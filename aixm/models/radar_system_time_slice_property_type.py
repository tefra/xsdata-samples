from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.radar_system_time_slice import RadarSystemTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadarSystemTimeSlicePropertyType:
    radar_system_time_slice: RadarSystemTimeSlice = field(
        metadata={
            "name": "RadarSystemTimeSlice",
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
