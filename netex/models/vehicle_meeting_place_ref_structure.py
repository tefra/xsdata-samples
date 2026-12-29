from __future__ import annotations

from dataclasses import dataclass, field

from .addressable_place_ref_structure import AddressablePlaceRefStructure
from .name_of_class_vehicle_meeting_place_ref_structure_type import (
    NameOfClassVehicleMeetingPlaceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleMeetingPlaceRefStructure(AddressablePlaceRefStructure):
    """
    Type for a reference to a VEHICLE MEETING PLACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleMeetingPlaceRefStructure
    """

    name_of_ref_class: NameOfClassVehicleMeetingPlaceRefStructureType = field(
        default=NameOfClassVehicleMeetingPlaceRefStructureType.VEHICLE_MEETING_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
