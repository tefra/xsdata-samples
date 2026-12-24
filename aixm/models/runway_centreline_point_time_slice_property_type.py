from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_centreline_point_time_slice import (
    RunwayCentrelinePointTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayCentrelinePointTimeSlicePropertyType:
    runway_centreline_point_time_slice: RunwayCentrelinePointTimeSlice = field(
        metadata={
            "name": "RunwayCentrelinePointTimeSlice",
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
