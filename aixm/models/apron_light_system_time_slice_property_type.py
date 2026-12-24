from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.apron_light_system_time_slice import ApronLightSystemTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApronLightSystemTimeSlicePropertyType:
    apron_light_system_time_slice: ApronLightSystemTimeSlice = field(
        metadata={
            "name": "ApronLightSystemTimeSlice",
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
