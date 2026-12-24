from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_pooling_meeting_place_ref_structure_type import (
    NameOfClassVehiclePoolingMeetingPlaceRefStructureType,
)
from .vehicle_meeting_place_ref_structure import (
    VehicleMeetingPlaceRefStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingMeetingPlaceRefStructure(VehicleMeetingPlaceRefStructure):
    name_of_ref_class: NameOfClassVehiclePoolingMeetingPlaceRefStructureType = field(
        default=NameOfClassVehiclePoolingMeetingPlaceRefStructureType.VEHICLE_POOLING_MEETING_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
