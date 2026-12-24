from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_navaid_equipment_type import (
    AbstractNavaidEquipmentType,
)
from aixm.models.direction_finder_time_slice_property_type import (
    DirectionFinderTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DirectionFinderType(AbstractNavaidEquipmentType):
    time_slice: list[DirectionFinderTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
