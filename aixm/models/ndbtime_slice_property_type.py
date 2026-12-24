from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.ndbtime_slice import NdbtimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NdbtimeSlicePropertyType:
    class Meta:
        name = "NDBTimeSlicePropertyType"

    ndbtime_slice: NdbtimeSlice = field(
        metadata={
            "name": "NDBTimeSlice",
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
