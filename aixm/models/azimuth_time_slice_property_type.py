from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.azimuth_time_slice import AzimuthTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AzimuthTimeSlicePropertyType:
    azimuth_time_slice: AzimuthTimeSlice = field(
        metadata={
            "name": "AzimuthTimeSlice",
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
