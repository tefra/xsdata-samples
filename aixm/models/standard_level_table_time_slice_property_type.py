from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.standard_level_table_time_slice import (
    StandardLevelTableTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelTableTimeSlicePropertyType:
    standard_level_table_time_slice: StandardLevelTableTimeSlice = field(
        metadata={
            "name": "StandardLevelTableTimeSlice",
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
