from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.guidance_line_light_system_time_slice import (
    GuidanceLineLightSystemTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLineLightSystemTimeSlicePropertyType:
    guidance_line_light_system_time_slice: GuidanceLineLightSystemTimeSlice = (
        field(
            metadata={
                "name": "GuidanceLineLightSystemTimeSlice",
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
