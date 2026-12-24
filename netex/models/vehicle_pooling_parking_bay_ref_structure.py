from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_vehicle_pooling_parking_bay_ref_structure_type import (
    NameOfClassVehiclePoolingParkingBayRefStructureType,
)
from .parking_bay_ref_structure import ParkingBayRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolingParkingBayRefStructure(ParkingBayRefStructure):
    name_of_ref_class: NameOfClassVehiclePoolingParkingBayRefStructureType = field(
        default=NameOfClassVehiclePoolingParkingBayRefStructureType.VEHICLE_POOLING_PARKING_BAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
