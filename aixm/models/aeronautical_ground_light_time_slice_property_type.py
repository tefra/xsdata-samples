from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.aeronautical_ground_light_time_slice import (
    AeronauticalGroundLightTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AeronauticalGroundLightTimeSlicePropertyType:
    aeronautical_ground_light_time_slice: AeronauticalGroundLightTimeSlice = (
        field(
            metadata={
                "name": "AeronauticalGroundLightTimeSlice",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
            }
        )
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
