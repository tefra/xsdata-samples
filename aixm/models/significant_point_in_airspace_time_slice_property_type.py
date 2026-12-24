from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.significant_point_in_airspace_time_slice import (
    SignificantPointInAirspaceTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SignificantPointInAirspaceTimeSlicePropertyType:
    significant_point_in_airspace_time_slice: SignificantPointInAirspaceTimeSlice = field(
        metadata={
            "name": "SignificantPointInAirspaceTimeSlice",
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
