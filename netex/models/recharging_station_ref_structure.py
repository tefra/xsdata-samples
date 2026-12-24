from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_recharging_station_ref_structure_type import (
    NameOfClassRechargingStationRefStructureType,
)
from .parking_ref_structure import ParkingRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingStationRefStructure(ParkingRefStructure):
    name_of_ref_class: NameOfClassRechargingStationRefStructureType = field(
        default=NameOfClassRechargingStationRefStructureType.RECHARGING_STATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
