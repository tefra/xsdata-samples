from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_stopping_position_ref_structure_type import (
    NameOfClassVehicleStoppingPositionRefStructureType,
)
from .stop_place_space_ref_structure import StopPlaceSpaceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleStoppingPositionRefStructure(StopPlaceSpaceRefStructure):
    """
    Type for reference to a VEHICLE STOPPING POSITION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleStoppingPositionRefStructure
    """

    name_of_ref_class: NameOfClassVehicleStoppingPositionRefStructureType = field(
        default=NameOfClassVehicleStoppingPositionRefStructureType.VEHICLE_STOPPING_POSITION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
