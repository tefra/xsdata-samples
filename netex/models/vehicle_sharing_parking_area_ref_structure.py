from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_sharing_parking_area_ref_structure_type import (
    NameOfClassVehicleSharingParkingAreaRefStructureType,
)
from .parking_area_ref_structure import ParkingAreaRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleSharingParkingAreaRefStructure(ParkingAreaRefStructure):
    """
    Type for a reference to a VEHICLE SHARING PARKING AREA.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleSharingParkingAreaRefStructure
    """

    name_of_ref_class: NameOfClassVehicleSharingParkingAreaRefStructureType = field(
        default=NameOfClassVehicleSharingParkingAreaRefStructureType.VEHICLE_SHARING_PARKING_AREA,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
