from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.arresting_gear_time_slice import ArrestingGearTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrestingGearTimeSlicePropertyType:
    arresting_gear_time_slice: ArrestingGearTimeSlice = field(
        metadata={
            "name": "ArrestingGearTimeSlice",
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
