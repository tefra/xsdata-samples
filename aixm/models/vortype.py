from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_navaid_equipment_type import (
    AbstractNavaidEquipmentType,
)
from aixm.models.vortime_slice_property_type import VortimeSlicePropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class Vortype(AbstractNavaidEquipmentType):
    class Meta:
        name = "VORType"

    time_slice: list[VortimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
