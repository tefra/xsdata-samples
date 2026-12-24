from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.geo_border_time_slice import GeoBorderTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GeoBorderTimeSlicePropertyType:
    geo_border_time_slice: GeoBorderTimeSlice = field(
        metadata={
            "name": "GeoBorderTimeSlice",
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
