from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.vortime_slice import VortimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VortimeSlicePropertyType:
    class Meta:
        name = "VORTimeSlicePropertyType"

    vortime_slice: VortimeSlice = field(
        metadata={
            "name": "VORTimeSlice",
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
