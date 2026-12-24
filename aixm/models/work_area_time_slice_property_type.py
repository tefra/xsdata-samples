from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.work_area_time_slice import WorkAreaTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class WorkAreaTimeSlicePropertyType:
    work_area_time_slice: WorkAreaTimeSlice = field(
        metadata={
            "name": "WorkAreaTimeSlice",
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
