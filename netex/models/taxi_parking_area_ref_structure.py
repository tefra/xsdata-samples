from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_taxi_parking_area_ref_structure_type import (
    NameOfClassTaxiParkingAreaRefStructureType,
)
from .parking_area_ref_structure import ParkingAreaRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiParkingAreaRefStructure(ParkingAreaRefStructure):
    name_of_ref_class: NameOfClassTaxiParkingAreaRefStructureType = field(
        default=NameOfClassTaxiParkingAreaRefStructureType.TAXI_PARKING_AREA,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
