from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.elevation_time_slice import ElevationTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ElevationTimeSlicePropertyType:
    elevation_time_slice: ElevationTimeSlice = field(
        metadata={
            "name": "ElevationTimeSlice",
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
