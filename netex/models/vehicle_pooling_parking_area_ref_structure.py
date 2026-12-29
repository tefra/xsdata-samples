from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_pooling_parking_area_ref_structure_type import (
    NameOfClassVehiclePoolingParkingAreaRefStructureType,
)
from .parking_area_ref_structure import ParkingAreaRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingParkingAreaRefStructure(ParkingAreaRefStructure):
    """
    Type for a reference to a VEHICLE POOLING PARKING AREA.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehiclePoolingParkingAreaRefStructure
    """

    name_of_ref_class: NameOfClassVehiclePoolingParkingAreaRefStructureType = field(
        default=NameOfClassVehiclePoolingParkingAreaRefStructureType.VEHICLE_POOLING_PARKING_AREA,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
