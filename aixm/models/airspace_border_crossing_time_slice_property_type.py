from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.airspace_border_crossing_time_slice import (
    AirspaceBorderCrossingTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceBorderCrossingTimeSlicePropertyType:
    airspace_border_crossing_time_slice: AirspaceBorderCrossingTimeSlice = (
        field(
            metadata={
                "name": "AirspaceBorderCrossingTimeSlice",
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
