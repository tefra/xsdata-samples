from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.approach_lighting_system_time_slice import (
    ApproachLightingSystemTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachLightingSystemTimeSlicePropertyType:
    approach_lighting_system_time_slice: ApproachLightingSystemTimeSlice = (
        field(
            metadata={
                "name": "ApproachLightingSystemTimeSlice",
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
