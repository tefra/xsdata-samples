from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.vertical_structure_time_slice import (
    VerticalStructureTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructureTimeSlicePropertyType:
    vertical_structure_time_slice: VerticalStructureTimeSlice = field(
        metadata={
            "name": "VerticalStructureTimeSlice",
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
