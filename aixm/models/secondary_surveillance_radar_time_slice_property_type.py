from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.secondary_surveillance_radar_time_slice import (
    SecondarySurveillanceRadarTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SecondarySurveillanceRadarTimeSlicePropertyType:
    secondary_surveillance_radar_time_slice: SecondarySurveillanceRadarTimeSlice = field(
        metadata={
            "name": "SecondarySurveillanceRadarTimeSlice",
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
