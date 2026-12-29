from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_sharing_parking_bay_ref_structure_type import (
    NameOfClassVehicleSharingParkingBayRefStructureType,
)
from .parking_bay_ref_structure import ParkingBayRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingParkingBayRefStructure(ParkingBayRefStructure):
    """
    Type for a reference to a VEHICLE SHARING PARKING BAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleSharingParkingBayRefStructure
    """

    name_of_ref_class: NameOfClassVehicleSharingParkingBayRefStructureType = field(
        default=NameOfClassVehicleSharingParkingBayRefStructureType.VEHICLE_SHARING_PARKING_BAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
