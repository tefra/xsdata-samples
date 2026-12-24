from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.glidepath_time_slice import GlidepathTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GlidepathTimeSlicePropertyType:
    glidepath_time_slice: GlidepathTimeSlice = field(
        metadata={
            "name": "GlidepathTimeSlice",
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
