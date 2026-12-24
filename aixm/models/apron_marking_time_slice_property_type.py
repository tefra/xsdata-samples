from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.apron_marking_time_slice import ApronMarkingTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronMarkingTimeSlicePropertyType:
    apron_marking_time_slice: ApronMarkingTimeSlice = field(
        metadata={
            "name": "ApronMarkingTimeSlice",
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
