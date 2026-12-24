from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.deicing_area_marking_time_slice import (
    DeicingAreaMarkingTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DeicingAreaMarkingTimeSlicePropertyType:
    deicing_area_marking_time_slice: DeicingAreaMarkingTimeSlice = field(
        metadata={
            "name": "DeicingAreaMarkingTimeSlice",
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
