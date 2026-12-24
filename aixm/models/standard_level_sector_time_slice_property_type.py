from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.standard_level_sector_time_slice import (
    StandardLevelSectorTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelSectorTimeSlicePropertyType:
    standard_level_sector_time_slice: StandardLevelSectorTimeSlice = field(
        metadata={
            "name": "StandardLevelSectorTimeSlice",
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
