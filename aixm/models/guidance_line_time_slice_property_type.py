from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.guidance_line_time_slice import GuidanceLineTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLineTimeSlicePropertyType:
    guidance_line_time_slice: GuidanceLineTimeSlice = field(
        metadata={
            "name": "GuidanceLineTimeSlice",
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
