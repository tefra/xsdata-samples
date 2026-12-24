from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.aerial_refuelling_time_slice import AerialRefuellingTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingTimeSlicePropertyType:
    aerial_refuelling_time_slice: AerialRefuellingTimeSlice = field(
        metadata={
            "name": "AerialRefuellingTimeSlice",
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
