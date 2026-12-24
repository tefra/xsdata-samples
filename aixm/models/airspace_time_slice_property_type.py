from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.airspace_time_slice import AirspaceTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceTimeSlicePropertyType:
    airspace_time_slice: AirspaceTimeSlice = field(
        metadata={
            "name": "AirspaceTimeSlice",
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
