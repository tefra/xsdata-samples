from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.pilot_controlled_lighting_time_slice import (
    PilotControlledLightingTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PilotControlledLightingTimeSlicePropertyType:
    pilot_controlled_lighting_time_slice: PilotControlledLightingTimeSlice = (
        field(
            metadata={
                "name": "PilotControlledLightingTimeSlice",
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
