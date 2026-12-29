from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_recharging_bay_ref_structure_type import (
    NameOfClassRechargingBayRefStructureType,
)
from .parking_bay_ref_structure import ParkingBayRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RechargingBayRefStructure(ParkingBayRefStructure):
    """
    Type for reference to a RECHARGING BAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            RechargingBayRefStructure
    """

    name_of_ref_class: NameOfClassRechargingBayRefStructureType = field(
        default=NameOfClassRechargingBayRefStructureType.RECHARGING_BAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
