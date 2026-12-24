from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_navaid_equipment_type import (
    AbstractNavaidEquipmentType,
)
from aixm.models.marker_beacon_time_slice_property_type import (
    MarkerBeaconTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class MarkerBeaconType(AbstractNavaidEquipmentType):
    time_slice: list[MarkerBeaconTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
