from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.change_over_point_time_slice import ChangeOverPointTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ChangeOverPointTimeSlicePropertyType:
    change_over_point_time_slice: ChangeOverPointTimeSlice = field(
        metadata={
            "name": "ChangeOverPointTimeSlice",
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
