from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.sdftime_slice import SdftimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SdftimeSlicePropertyType:
    class Meta:
        name = "SDFTimeSlicePropertyType"

    sdftime_slice: SdftimeSlice = field(
        metadata={
            "name": "SDFTimeSlice",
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
