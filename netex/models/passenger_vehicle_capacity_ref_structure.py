from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_passenger_vehicle_capacity_ref_structure_type import (
    NameOfClassPassengerVehicleCapacityRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerVehicleCapacityRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a PASSENGER VEHICLE CAPACITY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PassengerVehicleCapacityRefStructure
    """

    name_of_ref_class: NameOfClassPassengerVehicleCapacityRefStructureType = field(
        default=NameOfClassPassengerVehicleCapacityRefStructureType.PASSENGER_VEHICLE_CAPACITY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
