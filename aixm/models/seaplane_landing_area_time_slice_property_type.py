from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.seaplane_landing_area_time_slice import (
    SeaplaneLandingAreaTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SeaplaneLandingAreaTimeSlicePropertyType:
    seaplane_landing_area_time_slice: SeaplaneLandingAreaTimeSlice = field(
        metadata={
            "name": "SeaplaneLandingAreaTimeSlice",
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
