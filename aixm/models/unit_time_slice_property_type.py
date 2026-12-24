from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.unit_time_slice import UnitTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnitTimeSlicePropertyType:
    unit_time_slice: UnitTimeSlice = field(
        metadata={
            "name": "UnitTimeSlice",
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
