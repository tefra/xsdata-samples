from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.runway_blast_pad_time_slice import RunwayBlastPadTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayBlastPadTimeSlicePropertyType:
    runway_blast_pad_time_slice: RunwayBlastPadTimeSlice = field(
        metadata={
            "name": "RunwayBlastPadTimeSlice",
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
