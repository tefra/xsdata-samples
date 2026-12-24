from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_radar_equipment_type import (
    AbstractRadarEquipmentType,
)
from aixm.models.precision_approach_radar_time_slice_property_type import (
    PrecisionApproachRadarTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PrecisionApproachRadarType(AbstractRadarEquipmentType):
    time_slice: list[PrecisionApproachRadarTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
