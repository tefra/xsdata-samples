from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.standard_level_column_time_slice import (
    StandardLevelColumnTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelColumnTimeSlicePropertyType:
    standard_level_column_time_slice: StandardLevelColumnTimeSlice = field(
        metadata={
            "name": "StandardLevelColumnTimeSlice",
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
