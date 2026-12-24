from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.angle_indication_time_slice import AngleIndicationTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AngleIndicationTimeSlicePropertyType:
    angle_indication_time_slice: AngleIndicationTimeSlice = field(
        metadata={
            "name": "AngleIndicationTimeSlice",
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
