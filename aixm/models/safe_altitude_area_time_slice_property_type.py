from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.safe_altitude_area_time_slice import SafeAltitudeAreaTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SafeAltitudeAreaTimeSlicePropertyType:
    safe_altitude_area_time_slice: SafeAltitudeAreaTimeSlice = field(
        metadata={
            "name": "SafeAltitudeAreaTimeSlice",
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
