from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_stopping_place_ref_structure_type import (
    NameOfClassVehicleStoppingPlaceRefStructureType,
)
from .stop_place_space_ref_structure import StopPlaceSpaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleStoppingPlaceRefStructure(StopPlaceSpaceRefStructure):
    """
    Type for reference to a VEHICLE STOPPING PLACE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleStoppingPlaceRefStructure
    """

    name_of_ref_class: NameOfClassVehicleStoppingPlaceRefStructureType = field(
        default=NameOfClassVehicleStoppingPlaceRefStructureType.VEHICLE_STOPPING_PLACE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
