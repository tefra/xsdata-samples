from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.precision_approach_radar_time_slice import (
    PrecisionApproachRadarTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PrecisionApproachRadarTimeSlicePropertyType:
    precision_approach_radar_time_slice: PrecisionApproachRadarTimeSlice = (
        field(
            metadata={
                "name": "PrecisionApproachRadarTimeSlice",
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
