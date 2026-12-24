from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.altimeter_source_time_slice import AltimeterSourceTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AltimeterSourceTimeSlicePropertyType:
    altimeter_source_time_slice: AltimeterSourceTimeSlice = field(
        metadata={
            "name": "AltimeterSourceTimeSlice",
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
