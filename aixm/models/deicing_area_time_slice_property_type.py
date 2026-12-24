from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.deicing_area_time_slice import DeicingAreaTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DeicingAreaTimeSlicePropertyType:
    deicing_area_time_slice: DeicingAreaTimeSlice = field(
        metadata={
            "name": "DeicingAreaTimeSlice",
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
