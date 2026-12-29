from __future__ import annotations

from dataclasses import dataclass, field

from .entrance_ref_structure import EntranceRefStructure
from .name_of_class_vehicle_entrance_ref_structure_type import (
    NameOfClassVehicleEntranceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleEntranceRefStructure(EntranceRefStructure):
    """
    Type for a reference to identifier of an VEHICLE ENTRANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            VehicleEntranceRefStructure
    """

    name_of_ref_class: NameOfClassVehicleEntranceRefStructureType | None = (
        field(
            default=None,
            metadata={
                "name": "nameOfRefClass",
                "type": "Attribute",
            },
        )
    )
