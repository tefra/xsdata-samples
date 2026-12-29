from __future__ import annotations

from dataclasses import dataclass, field

from .locatable_spot_ref_structure import LocatableSpotRefStructure
from .name_of_class_passenger_vehicle_spot_ref_structure_type import (
    NameOfClassPassengerVehicleSpotRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleSpotRefStructure(LocatableSpotRefStructure):
    """
    Type for a reference to a PASSENGER VEHICLE SPOT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerVehicleSpotRefStructure
    """

    name_of_ref_class: NameOfClassPassengerVehicleSpotRefStructureType = field(
        default=NameOfClassPassengerVehicleSpotRefStructureType.PASSENGER_VEHICLE_SPOT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
