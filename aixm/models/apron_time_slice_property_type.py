from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.apron_time_slice import ApronTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronTimeSlicePropertyType:
    apron_time_slice: ApronTimeSlice = field(
        metadata={
            "name": "ApronTimeSlice",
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
