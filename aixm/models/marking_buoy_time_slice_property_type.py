from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.marking_buoy_time_slice import MarkingBuoyTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkingBuoyTimeSlicePropertyType:
    marking_buoy_time_slice: MarkingBuoyTimeSlice = field(
        metadata={
            "name": "MarkingBuoyTimeSlice",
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
