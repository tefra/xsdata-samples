from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_ref_structure import EntranceRefStructure
from .name_of_class_point_of_interest_vehicle_entrance_ref_structure_type import (
    NameOfClassPointOfInterestVehicleEntranceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestVehicleEntranceRefStructure(EntranceRefStructure):
    """
    Type for reference to a POINT OF INTEREST VEHICLE ENTRANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            PointOfInterestVehicleEntranceRefStructure
    """

    name_of_ref_class: NameOfClassPointOfInterestVehicleEntranceRefStructureType = field(
        default=NameOfClassPointOfInterestVehicleEntranceRefStructureType.POINT_OF_INTEREST_VEHICLE_ENTRANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
