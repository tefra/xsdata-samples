from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.tacantime_slice import TacantimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TacantimeSlicePropertyType:
    class Meta:
        name = "TACANTimeSlicePropertyType"

    tacantime_slice: TacantimeSlice = field(
        metadata={
            "name": "TACANTimeSlice",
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
